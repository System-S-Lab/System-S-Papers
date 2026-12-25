#!/usr/bin/env python3
"""Verify PRISMA-2020 counts and survey statistics from the archived corpus.

Uses only the Python 3 standard library. Reads data/corpus_493.json,
data/deep_corpus_217.csv, data/ec9_corpus_276.csv, and data/prisma_summary.json,
checks internal consistency invariants, and prints the aggregate counts reported
in the paper.

Example:
    python3 scripts/verify_corpus.py
"""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fmt_pct(num: int, den: int) -> str:
    return f"{num:3d}/{den} ({100.0 * num / den:5.1f}%)"


def combo_label(row: dict) -> str:
    layers = sorted({row["primary_layer"]} | set(row.get("secondary_layers") or []))
    layers = [x for x in layers if x in ("SS0", "SS1", "SS2")]
    return f"{layers[0]} only" if len(layers) == 1 else "+".join(layers)


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify frozen System-S SLR dataset statistics.")
    ap.add_argument("--data-dir", type=Path, default=ROOT / "data", help="Directory containing archived data files")
    args = ap.parse_args()

    corpus = json.loads((args.data_dir / "corpus_493.json").read_text(encoding="utf-8"))
    summary = json.loads((args.data_dir / "prisma_summary.json").read_text(encoding="utf-8"))

    with (args.data_dir / "deep_corpus_217.csv").open(encoding="utf-8") as f:
        deep_csv = list(csv.DictReader(f))
    with (args.data_dir / "ec9_corpus_276.csv").open(encoding="utf-8") as f:
        ec9_csv = list(csv.DictReader(f))
    with (args.data_dir / "stage1_screening_log_2773.csv").open(encoding="utf-8") as f:
        stage1_log = list(csv.DictReader(f))
    snapshot = json.loads((args.data_dir / "query_execution_snapshot_2026-12-11.json").read_text(encoding="utf-8"))

    deep = [r for r in corpus if r["pool"] == "deep"]
    ec9 = [r for r in corpus if r["pool"] == "ec9"]
    method = [r for r in corpus if r["primary_layer"] != "B"]
    deep_method = [r for r in deep if r["primary_layer"] != "B"]
    benchmarks = [r for r in corpus if r["primary_layer"] == "B"]

    # Check PRISMA-2020 and CSV/JSON consistency
    assert len(corpus) == summary["totals"]["qualified_total"] == 493
    assert len(deep) == len(deep_csv) == summary["totals"]["deep_analysis_total"] == 217
    assert len(ec9) == len(ec9_csv) == summary["totals"]["ec9_total"] == 276
    assert len({r["ref_num"] for r in deep if r.get("ref_num")}) == 217
    assert all(r.get("url") for r in deep)
    assert [int(r["ref_num"]) for r in deep_csv] == sorted(r["ref_num"] for r in deep)
    assert len(method) == summary["totals"]["methodology_total"] == 478
    assert len(deep_method) == summary["totals"]["deep_methodology"] == 202
    assert len(benchmarks) == summary["totals"]["benchmarks_total"] == 15

    s1 = summary["stage1"]
    s2 = summary["stage2_snowballing"]
    s3 = summary["stage3_toc_scan"]
    assert s1["unique_records_after_ec1"] - s1["excluded_ec2_to_ec8"] == s1["admitted_deep"] + s1["admitted_ec9"] == 447
    assert sum(s1["excluded_by_rule"].values()) == s1["excluded_ec2_to_ec8"] == 2326
    assert s1["admitted_deep"] + s2["total_admitted"] + s3["admitted"] == 217
    assert len(stage1_log) == s1["unique_records_after_ec1"] == snapshot["stage1_deduplicated_unique_total"] == 2773
    log_dec = Counter(r["decision"] for r in stage1_log)
    log_rules = Counter(r["rule_code"] for r in stage1_log)
    assert log_dec == Counter({"EXCLUDE": 2326, "QUALIFIED_EC9": 276, "INCLUDE_DEEP": 171})
    assert (
        log_rules["EC6"] == s1["excluded_by_rule"]["EC6_ordinary_planning_slam"]
        and log_rules["EC4"] == s1["excluded_by_rule"]["EC4_non_physical"]
        and log_rules["EC8"] == s1["excluded_by_rule"]["EC8_task_only_recovery"]
        and log_rules["EC7"] == s1["excluded_by_rule"]["EC7_offline_only"]
        and log_rules["EC3"] == s1["excluded_by_rule"]["EC3_surveys"]
        and log_rules["EC2"] == s1["excluded_by_rule"]["EC2_venue_or_citation"]
        and log_rules["EC5"] == s1["excluded_by_rule"]["EC5_pure_cyber"]
    )

    assert Counter(r["primary_layer"] for r in corpus) == Counter(summary["by_layer_full"])
    assert Counter(r["primary_layer"] for r in deep) == Counter(summary["by_layer_deep"])
    assert Counter(r["primary_layer"] for r in ec9) == Counter(summary["by_layer_ec9"])
    assert {str(k): v for k, v in Counter(r["year"] for r in corpus).items()} == summary["by_year_full"]
    assert {str(k): v for k, v in Counter(r["year"] for r in deep).items()} == summary["by_year_deep"]

    print("PRISMA-2020 closure check: OK (493 qualified = 217 deep + 276 EC9)\n")

    print("1. Primary Layer Distribution (N = 478 methodology, 15 benchmarks):")
    for layer in ("SS0", "SS1", "SS2"):
        tot = sum(1 for r in method if r["primary_layer"] == layer)
        d_n = sum(1 for r in deep_method if r["primary_layer"] == layer)
        e_n = sum(1 for r in ec9 if r["primary_layer"] == layer)
        print(f"   {layer}: {fmt_pct(tot, 478)}  [deep={d_n:2d}, EC9={e_n:3d}]")

    print("\n2. Unified 3x3 Subcategories (deep / EC9 / total):")
    subcats = [
        "SS0-A: Failure Detection", "SS0-B: Action Filtering", "SS0-C: Rule Gating",
        "SS1-A: Risk Forecasting", "SS1-B: Trajectory Shaping", "SS1-C: Backup Switching",
        "SS2-A: Active Sensing", "SS2-B: Physical Recovery", "SS2-C: Replanning & Handover",
    ]
    for sc in subcats:
        d_n = sum(1 for r in deep_method if r["subcategory"] == sc)
        e_n = sum(1 for r in ec9 if r["subcategory"] == sc)
        print(f"   {sc:30s}: deep={d_n:2d}, EC9={e_n:3d}, total={d_n + e_n:3d}")

    print("\n3. Cross-Layer Combinations (N = 478 global vs n = 202 deep):")
    combos = ["SS0 only", "SS1 only", "SS2 only", "SS0+SS1", "SS0+SS2", "SS1+SS2", "SS0+SS1+SS2"]
    g_comb = Counter(combo_label(r) for r in method)
    d_comb = Counter(combo_label(r) for r in deep_method)
    for c in combos:
        print(f"   {c:12s}: global={fmt_pct(g_comb[c], 478)} | deep={fmt_pct(d_comb[c], 202)}")
    full3 = [r["short_name"] for r in deep_method if combo_label(r) == "SS0+SS1+SS2"]
    print(f"   Full SS0+SS1+SS2 systems ({len(full3)}): {', '.join(full3)}")

    print("\n4. Peer-Reviewed Status and Disciplinary Breakdown (N = 493):")
    pr_full = sum(1 for r in corpus if r["discipline"] != "Preprint")
    pr_deep = sum(1 for r in deep if r["discipline"] != "Preprint")
    print(f"   Peer-reviewed: global={fmt_pct(pr_full, 493)} | deep={fmt_pct(pr_deep, 217)}")
    for disc, cnt in Counter(r["discipline"] for r in corpus).most_common():
        print(f"   {disc:16s}: {fmt_pct(cnt, 493)}")

    print("\n5. Primary Hazard Concentration, Authority, and Live Hardware (N = 478):")
    top3_haz = {"H1: Impact/Collision", "H7: Spatial/Rule Boundary", "H8: Uncontrolled Motion/Failure"}
    top3_n = sum(1 for r in method if r["hazard"] in top3_haz)
    bind_n = sum(1 for r in method if r["authority"] != "Observe/Alert")
    hw_full = sum(1 for r in method if r["has_hardware"])
    hw_deep = sum(1 for r in deep_method if r["has_hardware"])
    ss0a = [r for r in deep_method if r["subcategory"] == "SS0-A: Failure Detection"]
    ss0a_obs = sum(1 for r in ss0a if r["authority"] == "Observe/Alert")
    ss2_trig = sum(
        1 for r in deep_method
        if r["primary_layer"] == "SS2" and any(x in ("SS0", "SS1") for x in r.get("secondary_layers", []))
    )
    print(f"   H1+H7+H8 share       : {fmt_pct(top3_n, 478)} (other 6 harms: {fmt_pct(478 - top3_n, 478)})")
    print(f"   Binding authority    : {fmt_pct(bind_n, 478)} | Deep SS0-A observe-only: {fmt_pct(ss0a_obs, len(ss0a))}")
    print(f"   Live hardware trials : global={fmt_pct(hw_full, 478)} | deep={fmt_pct(hw_deep, 202)}")
    print(f"   Deep SS2 -> SS0/SS1  : {fmt_pct(ss2_trig, 55)}")

    print("\nAll verification checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
