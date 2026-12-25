#!/usr/bin/env python3
"""Run one round of bidirectional citation snowballing over OpenAlex.

Given a CSV or JSON list of seed papers (with `openalex_id` fields), fetches:
  1. Backward references (`referenced_works`)
  2. Forward citations (`filter=cites:<work_id>`)

Filters discovered neighbors to the 44 whitelisted venues (config/venues.json)
within 2017-2026, removes papers already present in `--seen`, and exports new
candidates to a CSV for manual full-text screening. Repeat with each round's
newly admitted papers until a round yields zero new admissions (convergence).

Example:
    python3 scripts/snowball.py --seeds data/deep_corpus_217.csv --dry-run
    python3 scripts/snowball.py --seeds workspace/r1_seeds.csv --seen workspace/seen.csv --out workspace/r1_candidates.csv
"""

import argparse
import csv
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_VENUES = ROOT / "config" / "venues.json"
SELECT_FIELDS = "id,doi,title,publication_year,primary_location,authorships,cited_by_count"


def fetch_json(url: str, user_agent: str, delay: float, retries: int = 4) -> dict:
    time.sleep(delay)
    req = urllib.request.Request(url, headers={"User-Agent": user_agent})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt == retries - 1:
                raise RuntimeError(f"Failed fetching {url}") from exc
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Unreachable retry loop for {url}")


def load_openalex_ids(path: Path) -> list:
    if path.suffix.lower() == ".json":
        rows = json.loads(path.read_text(encoding="utf-8"))
        ids = [r.get("openalex_id") or r.get("oa_id") or "" for r in rows]
    else:
        with path.open(encoding="utf-8") as f:
            ids = [r.get("openalex_id") or r.get("oa_id") or "" for r in csv.DictReader(f)]
    return [i.strip() for i in ids if i and "openalex.org/W" in i]


def short_wid(oa_id: str) -> str:
    return oa_id.rstrip("/").split("/")[-1]


def fetch_works_batch(wids: list, user_agent: str, email: str, delay: float) -> list:
    out = []
    for i in range(0, len(wids), 50):
        chunk = "|".join(wids[i : i + 50])
        params = {"filter": f"openalex:{chunk}", "select": SELECT_FIELDS, "per-page": "50"}
        if email:
            params["mailto"] = email
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
        data = fetch_json(url, user_agent=user_agent, delay=delay)
        out.extend(data.get("results") or [])
    return out


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="Run one bidirectional citation snowballing round.")
    ap.add_argument("--seeds", type=Path, required=True, help="CSV or JSON file containing seed openalex_id values")
    ap.add_argument("--seen", type=Path, help="Optional CSV or JSON file of already-screened openalex_id values")
    ap.add_argument("--venues", type=Path, default=DEFAULT_VENUES, help="Path to venues.json")
    ap.add_argument("--out", type=Path, default=ROOT / "workspace" / "snowball_candidates.csv", help="Output CSV path")
    ap.add_argument("--email", default="", help="Contact email for OpenAlex polite pool")
    ap.add_argument("--delay", type=float, default=0.4, help="Delay between API calls in seconds")
    ap.add_argument("--max-seeds", type=int, default=0, help="Optional cap on number of seeds (0 = all)")
    ap.add_argument(
        "--max-forward-per-seed",
        type=int,
        default=200,
        help="Cap on forward citing works fetched per seed (default 200 matching the 2026-12-11 snapshot; 0 = full cursor pagination)",
    )
    ap.add_argument("--dry-run", action="store_true", help="Load seeds and print summary without calling APIs")
    return ap.parse_args()


def main() -> int:
    args = parse_args()
    venues_cfg = json.loads(args.venues.read_text(encoding="utf-8"))
    source_map = {
        v["openalex_source_id"]: (v["name"], v["discipline"])
        for v in venues_cfg["venues"]
        if "lncs_container_regex" not in v
    }
    lncs_sid = venues_cfg["openalex_lncs_source_id"]

    seeds = load_openalex_ids(args.seeds)
    if args.max_seeds > 0:
        seeds = seeds[: args.max_seeds]

    seen_wids = {short_wid(x) for x in seeds}
    if args.seen and args.seen.exists():
        seen_wids |= {short_wid(x) for x in load_openalex_ids(args.seen)}

    print(f"Seeds with OpenAlex IDs : {len(seeds)}")
    print(f"Already-seen work IDs   : {len(seen_wids)}")
    print(f"Whitelisted direct srcs : {len(source_map)} (+ LNCS source {lncs_sid})")

    if args.dry_run:
        return 0

    user_agent = f"SystemS-SLR/1.0 ({f'mailto:{args.email}' if args.email else 'research-script'})"
    discovered = {}  # wid -> {"work": ..., "links": set()}

    backward_raw = 0
    backward_new_wids = {}
    forward_raw = 0

    for idx, oa_id in enumerate(seeds, start=1):
        wid = short_wid(oa_id)
        print(f"  [{idx}/{len(seeds)}] Tracing {wid}...", flush=True)

        # 1. Backward references
        w_url = f"https://api.openalex.org/works/{wid}?select=id,referenced_works"
        if args.email:
            w_url += f"&mailto={urllib.parse.quote(args.email)}"
        w_data = fetch_json(w_url, user_agent=user_agent, delay=args.delay)
        refs = w_data.get("referenced_works") or []
        backward_raw += len(refs)
        for ref in refs:
            rwid = short_wid(ref)
            if rwid not in seen_wids:
                backward_new_wids.setdefault(rwid, set()).add(f"back:{wid}")

        # 2. Forward citations (filtered to 2017-2026; cursor-paginated up to --max-forward-per-seed, 0 = all)
        cursor = "*"
        fetched_for_seed = 0
        while cursor:
            per_page = 200
            if args.max_forward_per_seed > 0:
                remaining = args.max_forward_per_seed - fetched_for_seed
                if remaining <= 0:
                    break
                per_page = min(200, remaining)
            params = {
                "filter": f"cites:{wid},from_publication_date:2017-01-01,to_publication_date:2026-12-11",
                "select": SELECT_FIELDS,
                "per-page": str(per_page),
                "cursor": cursor,
            }
            if args.email:
                params["mailto"] = args.email
            f_url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
            f_data = fetch_json(f_url, user_agent=user_agent, delay=args.delay)
            cites = f_data.get("results") or []
            if not cites:
                break
            forward_raw += len(cites)
            fetched_for_seed += len(cites)
            for cw in cites:
                cwid = short_wid(cw.get("id", ""))
                if cwid in seen_wids:
                    continue
                slot = discovered.setdefault(cwid, {"work": cw, "links": set()})
                slot["links"].add(f"fwd:{wid}")
            if args.max_forward_per_seed > 0 and fetched_for_seed >= args.max_forward_per_seed:
                break
            cursor = (f_data.get("meta") or {}).get("next_cursor")

    # Hydrate unique new backward references in batches of 50
    new_back_list = sorted(set(backward_new_wids) - set(discovered))
    if new_back_list:
        print(f"Fetching metadata for {len(new_back_list)} unique new backward references...", flush=True)
        for bw in fetch_works_batch(new_back_list, user_agent, args.email, args.delay):
            bwid = short_wid(bw.get("id", ""))
            discovered[bwid] = {"work": bw, "links": backward_new_wids.get(bwid, set())}

    # Keep candidates inside whitelisted venues and 2017-2026 window
    candidates = []
    for wid, item in discovered.items():
        w = item["work"]
        yr = w.get("publication_year")
        if yr is None or not (2017 <= int(yr) <= 2026):
            continue
        src = (w.get("primary_location") or {}).get("source") or {}
        sid = short_wid(src.get("id") or "")
        if sid in source_map:
            venue_name, disc = source_map[sid]
        elif sid == lncs_sid:
            venue_name, disc = "LNCS (verify via Crossref)", "LNCS"
        else:
            continue

        authors = [a.get("author", {}).get("display_name", "") for a in (w.get("authorships") or [])[:8]]
        candidates.append({
            "openalex_id": w.get("id", ""),
            "doi": (w.get("doi") or "").replace("https://doi.org/", "").strip().lower(),
            "year": yr,
            "venue": venue_name,
            "discipline": disc,
            "cited_by_count": w.get("cited_by_count", 0),
            "seed_links": ";".join(sorted(item["links"])),
            "authors": "; ".join(a for a in authors if a),
            "title": (w.get("title") or "").strip(),
            "decision": "",
            "rule_code": "",
            "notes": "",
        })

    candidates.sort(key=lambda r: (-int(r["year"]), r["venue"], r["title"].lower()))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(candidates[0].keys()) if candidates else [
        "openalex_id", "doi", "year", "venue", "discipline", "cited_by_count",
        "seed_links", "authors", "title", "decision", "rule_code", "notes"
    ]
    with args.out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(candidates)

    print(f"Backward references scanned : {backward_raw} ({len(backward_new_wids)} unique new)")
    print(f"Forward citations scanned   : {forward_raw}")
    print(f"Whitelisted new candidates  : {len(candidates)} -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
