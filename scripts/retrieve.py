#!/usr/bin/env python3
"""Run Stage-1 literature retrieval across the 44 whitelisted venues and arXiv.

Reads venue definitions from config/venues.json and Boolean query families
(Q01-Q13) from config/queries.json. Uses only the Python standard library.

Examples:
    python3 scripts/retrieve.py --dry-run
    python3 scripts/retrieve.py --queries Q05 Q11 --out workspace/raw
    python3 scripts/retrieve.py --email you@institution.edu --out workspace/raw
"""

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_VENUES = ROOT / "config" / "venues.json"
DEFAULT_QUERIES = ROOT / "config" / "queries.json"

OPENALEX_SELECT = (
    "id,doi,title,publication_year,primary_location,"
    "authorships,cited_by_count,referenced_works"
)


def normalize_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (title or "").lower())


def http_get(url: str, user_agent: str, timeout: int = 30, retries: int = 4) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": user_agent})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt == retries - 1:
                raise RuntimeError(f"Request failed after {retries} attempts: {url}") from exc
            wait = 1.5 * (attempt + 1)
            print(f"  [retry {attempt + 1}/{retries}] {exc}; sleeping {wait:.1f}s", file=sys.stderr)
            time.sleep(wait)
    raise RuntimeError(f"Unreachable retry loop for {url}")


def resolve_lncs_venue(doi: str, lncs_rules: list, user_agent: str, cache: dict) -> tuple:
    """Disambiguate Springer LNCS proceedings via Crossref container-title."""
    if not doi:
        return None, None
    clean_doi = doi.replace("https://doi.org/", "").strip().lower()
    if clean_doi in cache:
        return cache[clean_doi]

    url = f"https://api.crossref.org/works/{urllib.parse.quote(clean_doi, safe='')}"
    try:
        raw = http_get(url, user_agent=user_agent, timeout=20, retries=3)
        msg = json.loads(raw.decode("utf-8")).get("message", {})
        containers = " | ".join(msg.get("container-title") or [])
    except Exception:
        cache[clean_doi] = (None, None)
        return None, None

    for v in lncs_rules:
        if re.search(v["lncs_container_regex"], containers, flags=re.IGNORECASE):
            result = (v["name"], v["discipline"])
            cache[clean_doi] = result
            return result

    cache[clean_doi] = (None, None)
    return None, None


def run_openalex_query(qdef: dict, venue_index: dict, lncs_source_id: str,
                       user_agent: str, email: str, delay: float,
                       max_records: int, check_lncs: bool, lncs_cache: dict) -> dict:
    if qdef["venues"] == "ALL":
        selected_venues = list(venue_index.values())
    else:
        selected_venues = [venue_index[name] for name in qdef["venues"]]

    direct_map = {
        v["openalex_source_id"]: (v["name"], v["discipline"])
        for v in selected_venues
        if "lncs_container_regex" not in v
    }
    lncs_rules = [v for v in selected_venues if "lncs_container_regex" in v]

    source_ids = sorted({v["openalex_source_id"] for v in selected_venues})
    src_filter = "|".join(source_ids)
    filt = (
        f"primary_location.source.id:{src_filter},"
        f"from_publication_date:{qdef['date_from']},"
        f"to_publication_date:{qdef['date_to']},"
        f"title_and_abstract.search:{qdef['query']}"
    )
    params = {
        "filter": filt,
        "select": OPENALEX_SELECT,
        "per-page": "100",
    }
    if email:
        params["mailto"] = email

    records = []
    meta_count = 0
    cursor = "*"

    while cursor and len(records) < max_records:
        params["cursor"] = cursor
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
        payload = json.loads(http_get(url, user_agent=user_agent).decode("utf-8"))
        meta_count = payload.get("meta", {}).get("count", meta_count)
        batch = payload.get("results") or []
        if not batch:
            break

        for w in batch:
            src = (w.get("primary_location") or {}).get("source") or {}
            sid = (src.get("id") or "").split("/")[-1]
            doi = (w.get("doi") or "").replace("https://doi.org/", "").strip().lower()

            if sid == lncs_source_id and lncs_rules:
                if check_lncs:
                    venue_name, disc = resolve_lncs_venue(doi, lncs_rules, user_agent, lncs_cache)
                    if not venue_name:
                        continue
                else:
                    venue_name, disc = "LNCS (unverified)", "LNCS"
            elif sid in direct_map:
                venue_name, disc = direct_map[sid]
            else:
                continue

            authors = [
                a.get("author", {}).get("display_name", "")
                for a in (w.get("authorships") or [])[:8]
            ]
            records.append({
                "openalex_id": w.get("id", ""),
                "doi": doi,
                "title": (w.get("title") or "").strip(),
                "title_norm": normalize_title(w.get("title")),
                "year": w.get("publication_year"),
                "venue": venue_name,
                "discipline": disc,
                "authors": "; ".join(a for a in authors if a),
                "cited_by_count": w.get("cited_by_count", 0),
                "referenced_works": w.get("referenced_works") or [],
                "source_backend": "openalex",
                "query_id": qdef["id"],
            })

        cursor = payload.get("meta", {}).get("next_cursor")
        time.sleep(delay)

    return {
        "query_id": qdef["id"],
        "backend": "openalex",
        "scope": qdef["scope"],
        "date_window": f"{qdef['date_from']}..{qdef['date_to']}",
        "boolean_query": qdef["query"],
        "api_total_hits": meta_count,
        "fetched_count": len(records),
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "records": records,
    }


def run_arxiv_query(qdef: dict, user_agent: str, delay: float, max_records: int) -> dict:
    ns = {
        "atom": "http://www.w3.org/2005/Atom",
        "opensearch": "http://a9.com/-/spec/opensearch/1.1/",
    }
    records = []
    start = 0
    total_results = 0

    while start < max_records:
        params = urllib.parse.urlencode({
            "search_query": qdef["query"],
            "start": start,
            "max_results": min(100, max_records - start),
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        })
        url = f"https://export.arxiv.org/api/query?{params}"
        xml_bytes = http_get(url, user_agent=user_agent)
        root = ET.fromstring(xml_bytes.decode("utf-8"))

        if start == 0:
            tr = root.find("opensearch:totalResults", ns)
            total_results = int(tr.text) if tr is not None and tr.text else 0

        entries = root.findall("atom:entry", ns)
        if not entries:
            break

        for ent in entries:
            raw_id = (ent.findtext("atom:id", "", ns) or "").strip()
            m = re.search(r"(\d{4}\.\d{4,5})", raw_id)
            arxiv_id = m.group(1) if m else raw_id
            title = re.sub(r"\s+", " ", (ent.findtext("atom:title", "", ns) or "").strip())
            published = (ent.findtext("atom:published", "", ns) or "")[:10]
            year = int(published[:4]) if published[:4].isdigit() else None
            authors = [
                (au.findtext("atom:name", "", ns) or "").strip()
                for au in ent.findall("atom:author", ns)[:8]
            ]
            records.append({
                "openalex_id": f"arXiv:{arxiv_id}",
                "doi": f"10.48550/arxiv.{arxiv_id}",
                "title": title,
                "title_norm": normalize_title(title),
                "year": year,
                "venue": "arXiv",
                "discipline": "Preprint",
                "authors": "; ".join(a for a in authors if a),
                "cited_by_count": None,
                "referenced_works": [],
                "source_backend": "arxiv",
                "query_id": qdef["id"],
            })

        start += len(entries)
        if start >= total_results:
            break
        time.sleep(max(delay, 3.0))

    return {
        "query_id": qdef["id"],
        "backend": "arxiv",
        "scope": qdef["scope"],
        "date_window": f"{qdef['date_from']}..{qdef['date_to']}",
        "boolean_query": qdef["query"],
        "api_total_hits": total_results,
        "fetched_count": len(records),
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "records": records,
    }


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="Execute Q01-Q13 Stage-1 bibliographic retrieval.")
    ap.add_argument("--venues", type=Path, default=DEFAULT_VENUES, help="Path to venues.json")
    ap.add_argument("--queries", nargs="*", help="Subset of query IDs to run (default: all Q01-Q13)")
    ap.add_argument("--queries-file", type=Path, default=DEFAULT_QUERIES, help="Path to queries.json")
    ap.add_argument("--out", type=Path, default=ROOT / "workspace" / "raw", help="Output directory")
    ap.add_argument("--email", default="", help="Contact email for OpenAlex polite pool")
    ap.add_argument("--delay", type=float, default=0.5, help="Delay between API pages in seconds")
    ap.add_argument("--max-per-query", type=int, default=1500, help="Safety cap per query")
    ap.add_argument("--skip-lncs-check", action="store_true", help="Skip Crossref LNCS disambiguation")
    ap.add_argument("--dry-run", action="store_true", help="Validate config and print query plan only")
    return ap.parse_args()


def main() -> int:
    args = parse_args()
    venues_cfg = json.loads(args.venues.read_text(encoding="utf-8"))
    queries_cfg = json.loads(args.queries_file.read_text(encoding="utf-8"))

    venue_index = {v["name"]: v for v in venues_cfg["venues"]}
    lncs_source_id = venues_cfg["openalex_lncs_source_id"]

    if args.queries:
        wanted = set(args.queries)
        selected = [q for q in queries_cfg if q["id"] in wanted]
        missing = wanted - {q["id"] for q in selected}
        if missing:
            print(f"Unknown query IDs: {sorted(missing)}", file=sys.stderr)
            return 2
    else:
        selected = queries_cfg

    print(f"Loaded {len(venue_index)} whitelisted venues and {len(selected)} query families.")
    if args.dry_run:
        for q in selected:
            n_v = len(venue_index) if q["venues"] == "ALL" else len(q["venues"])
            print(f"  {q['id']} [{q['backend']:8s}] ({q['date_from']}..{q['date_to']}, {n_v:2d} venues): {q['scope']}")
        return 0

    args.out.mkdir(parents=True, exist_ok=True)
    user_agent = f"SystemS-SLR/1.0 ({f'mailto:{args.email}' if args.email else 'research-script'})"
    lncs_cache = {}
    run_log = []

    for q in selected:
        print(f"Running {q['id']} ({q['scope']})...", flush=True)
        if q["backend"] == "openalex":
            result = run_openalex_query(
                q, venue_index, lncs_source_id, user_agent, args.email,
                args.delay, args.max_per_query, not args.skip_lncs_check, lncs_cache
            )
        elif q["backend"] == "arxiv":
            result = run_arxiv_query(q, user_agent, args.delay, args.max_per_query)
        else:
            raise ValueError(f"Unsupported backend: {q['backend']}")

        out_file = args.out / f"{q['id']}.json"
        out_file.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"  -> api_hits={result['api_total_hits']}, saved={result['fetched_count']} -> {out_file}")
        run_log.append({k: v for k, v in result.items() if k != "records"})

    log_path = args.out / "execution_log.json"
    log_path.write_text(json.dumps(run_log, indent=2), encoding="utf-8")
    print(f"Saved execution log to {log_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
