#!/usr/bin/env python3
"""Deduplicate Stage-1 retrieval outputs (EC1) and prepare screening CSV.

Merges per-query JSON files written by retrieve.py using OpenAlex ID, DOI,
and normalized title matching. When both a peer-reviewed version and an arXiv
preprint exist, the peer-reviewed record is retained and matched query IDs are
merged.

Example:
    python3 scripts/deduplicate.py --raw-dir workspace/raw --out workspace/stage1_candidates.csv
"""

import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

OUTPUT_COLUMNS = [
    "candidate_id",
    "openalex_id",
    "doi",
    "year",
    "venue",
    "discipline",
    "cited_by_count",
    "matched_queries",
    "authors",
    "title",
    "decision",
    "rule_code",
    "primary_layer",
    "subcategory",
    "notes",
]


def normalize_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (title or "").lower())


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="Apply EC1 deduplication to raw retrieval outputs.")
    ap.add_argument("--raw-dir", type=Path, default=ROOT / "workspace" / "raw", help="Directory with Q*.json files")
    ap.add_argument("--out", type=Path, default=ROOT / "workspace" / "stage1_candidates.csv", help="Output CSV path")
    ap.add_argument("--year-min", type=int, default=2017, help="Minimum publication year")
    ap.add_argument("--year-max", type=int, default=2026, help="Maximum publication year")
    return ap.parse_args()


def main() -> int:
    args = parse_args()
    query_files = sorted(args.raw_dir.glob("Q*.json"))
    if not query_files:
        print(f"No Q*.json files found in {args.raw_dir}", file=sys.stderr)
        return 1

    raw_count = 0
    out_of_window = 0
    dedup = {}
    by_doi = {}
    by_title = {}

    for qf in query_files:
        payload = json.loads(qf.read_text(encoding="utf-8"))
        qid = payload.get("query_id", qf.stem)
        for rec in payload.get("records", []):
            raw_count += 1
            year = rec.get("year")
            if year is not None and not (args.year_min <= int(year) <= args.year_max):
                out_of_window += 1
                continue

            oa_id = (rec.get("openalex_id") or "").strip()
            doi = (rec.get("doi") or "").strip().lower()
            tnorm = rec.get("title_norm") or normalize_title(rec.get("title", ""))

            canon_key = None
            if oa_id and oa_id in dedup:
                canon_key = oa_id
            elif doi and doi in by_doi:
                canon_key = by_doi[doi]
            elif len(tnorm) > 15 and tnorm in by_title:
                canon_key = by_title[tnorm]

            if canon_key is not None:
                existing = dedup[canon_key]
                if qid not in existing["matched_queries"]:
                    existing["matched_queries"].append(qid)
                # Prefer peer-reviewed venue metadata over arXiv preprint duplicate
                if existing["discipline"] == "Preprint" and rec.get("discipline") != "Preprint":
                    merged_queries = existing["matched_queries"]
                    updated = dict(rec)
                    updated["matched_queries"] = merged_queries
                    dedup[canon_key] = updated
                continue

            key = oa_id or doi or tnorm
            entry = dict(rec)
            entry["matched_queries"] = [qid]
            dedup[key] = entry
            if doi:
                by_doi[doi] = key
            if len(tnorm) > 15:
                by_title[tnorm] = key

    records = sorted(
        dedup.values(),
        key=lambda r: (-(r.get("year") or 0), r.get("discipline", ""), (r.get("title") or "").lower()),
    )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        for idx, rec in enumerate(records, start=1):
            writer.writerow({
                "candidate_id": f"C-{idx:04d}",
                "openalex_id": rec.get("openalex_id", ""),
                "doi": rec.get("doi", ""),
                "year": rec.get("year", ""),
                "venue": rec.get("venue", ""),
                "discipline": rec.get("discipline", ""),
                "cited_by_count": rec.get("cited_by_count", ""),
                "matched_queries": ";".join(sorted(rec["matched_queries"])),
                "authors": rec.get("authors", ""),
                "title": rec.get("title", ""),
                "decision": "",
                "rule_code": "",
                "primary_layer": "",
                "subcategory": "",
                "notes": "",
            })

    merged = raw_count - out_of_window - len(records)
    print(f"Raw records read      : {raw_count}")
    print(f"Outside year window   : {out_of_window}")
    print(f"EC1 duplicates merged : {merged}")
    print(f"Unique candidates     : {len(records)} -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
