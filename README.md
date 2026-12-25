# System-S Systematic Literature Review: Replication Package

This repository contains the retrieval configuration, collection and snowballing scripts, screening protocol, and coded dataset for our systematic literature review:

> **System-S: A Systematic Review of Independent Behavioral Safety Assurance for Embodied AI**

The review covers literature published between **January 1, 2017** and **December 11, 2026** across 44 fixed flagship venues in six disciplines plus a citation-gated 2025-2026 arXiv preprint stratum. The archived dataset contains **493 qualified studies** (478 methodology papers and 15 safety benchmarks), partitioned into **217 non-redundant studies** for per-module architectural synthesis and **276 full-text-verified homogeneous control variants (EC9)** retained in all global statistics.

- **Browse all 217 reviewed papers (with exact survey citation numbers `[N]` and official links):** [PAPERS.md](PAPERS.md)
- **Inspect complete 2,773-record Stage-1 screening log:** [data/stage1_screening_log_2773.csv](data/stage1_screening_log_2773.csv)
- **Import complete BibTeX (276 entries, including PRISMA 2020):** [data/references.bib](data/references.bib)

## Repository Structure

```text
.
├── README.md                                  # Reproduction instructions (this file)
├── PAPERS.md                                  # Curated index of all 217 deep-analysis papers mapped to survey [N]
├── PROTOCOL.md                                # Full venue whitelist, queries, IC/EC rules, and codebook
├── config/
│   ├── venues.json                            # 44 flagship venues (OpenAlex source IDs + Crossref LNCS rules)
│   └── queries.json                           # 13 Boolean query families (Q01-Q13)
├── scripts/
│   ├── retrieve.py                            # Stage 1: Query OpenAlex, Crossref (LNCS), and arXiv
│   ├── deduplicate.py                         # Stage 1: EC1 deduplication and screening sheet export
│   ├── snowball.py                            # Stage 2: Bidirectional citation snowballing on OpenAlex (cursor-paginated)
│   └── verify_corpus.py                       # Offline verification of all 2,773 screening records and PRISMA counts
└── data/
    ├── stage1_screening_log_2773.csv          # Complete per-paper Stage-1 screening log (2,773 unique records)
    ├── query_execution_snapshot_2026-12-11.json # Frozen Dec 11, 2026 query log, LNCS resolution, and round ledger
    ├── corpus_493.json                        # Complete structured coding for all 493 qualified studies (with ref_num)
    ├── deep_corpus_217.csv                    # CSV index of all 217 deep-analysis studies sorted by survey [N]
    ├── ec9_corpus_276.csv                     # CSV index of the 276 EC9 geometric/classical-control variants
    ├── references.bib                         # Clean 276-entry BibTeX file matching the published manuscript
    └── prisma_summary.json                    # Frozen PRISMA-2020 and distribution counts (cutoff 2026-12-11)
```

## Requirements

All scripts use the **Python 3 standard library only** (tested on Python 3.10+; no third-party packages required).

- Offline verification (`verify_corpus.py`) runs without network access.
- Live retrieval (`retrieve.py`) and snowballing (`snowball.py`) query the public [OpenAlex](https://docs.openalex.org/), [Crossref](https://api.crossref.org/), and [arXiv](https://info.arxiv.org/help/api/index.html) APIs. Passing `--email you@institution.edu` is recommended so OpenAlex routes requests through its polite pool.

## Quick Start: Verify Archived Results Offline

To check PRISMA-2020 closure invariants and reproduce the counts reported in the paper (primary layers `SS0/SS1/SS2`, 3x3 subcategories, 7 cross-layer combinations, venue/discipline shares, hazard skew, intervention authority, and hardware validation rates):

```bash
python3 scripts/verify_corpus.py
```

## Step-by-Step Reproduction of Literature Collection and Screening

Because live bibliographic databases continuously update citation counts (which affect the `>= 5` citation gate for 2025-2026 arXiv preprints) and retroactively index recent proceedings, exact numerical reproduction relies on the frozen December 11, 2026 snapshot in `data/`. The steps below reproduce the full collection and screening pipeline from scratch.

### Step 1: Check Configuration and Run Stage-1 Retrieval (Q01-Q13)

First, inspect the 44-venue whitelist and 13 query families without making network requests:

```bash
python3 scripts/retrieve.py --dry-run
```

Then run all 13 Boolean queries across OpenAlex (with Crossref `container-title` disambiguation for Springer LNCS venues: ECCV, CAV, TACAS, FM, and RV) and arXiv (`cs.RO`, `cs.AI`):

```bash
python3 scripts/retrieve.py \
  --email you@institution.edu \
  --out workspace/raw
```

To test on a small subset of queries first (for example, Software Engineering and Formal Methods):

```bash
python3 scripts/retrieve.py \
  --queries Q05 Q11 \
  --email you@institution.edu \
  --out workspace/raw
```

Each query is saved to `workspace/raw/Q*.json`, along with `workspace/raw/execution_log.json`.

### Step 2: Automated EC1 Deduplication and Candidate Export

Merge all `Q*.json` outputs, remove duplicates by OpenAlex ID, DOI, and normalized title (keeping peer-reviewed venue records whenever an arXiv duplicate exists), and export the Stage-1 screening table:

```bash
python3 scripts/deduplicate.py \
  --raw-dir workspace/raw \
  --out workspace/stage1_candidates.csv
```

In our December 11, 2026 snapshot, this stage produced **2,773 unique Stage-1 records**.

### Step 3: Dual-Author Stage-1 Screening (IC1-IC6, EC2-EC9)

Open `workspace/stage1_candidates.csv` and screen candidates against the inclusion criteria (`IC1-IC6`), exclusion rules (`EC2-EC8`), and the three-condition `EC9` rubric documented in [PROTOCOL.md](PROTOCOL.md).

- Two authors independently fill the `decision`, `rule_code`, `primary_layer`, `subcategory`, and `notes` columns.
- Disagreements are reconciled via joint full-text inspection, with unresolved boundary cases adjudicated by a third senior author.
- Qualified studies are split into Stage-1 deep-analysis papers (`171` in our snapshot) and full-text-verified EC9 homogeneous control variants (`276` in our snapshot, retained in all global statistics).
- See `data/stage1_screening_log_2773.csv` for the complete 2,773-record Stage-1 screening ledger (`INCLUDE_DEEP`, `QUALIFIED_EC9`, and `EXCLUDE` decisions with rule codes and per-paper rationales) and `data/query_execution_snapshot_2026-12-11.json` for the frozen December 11, 2026 query execution and LNCS disambiguation snapshot.

### Step 4: Stage-2 Bidirectional Citation Snowballing (Rounds 1-3)

Export the Stage-1 admitted papers as `workspace/round1_seeds.csv` (with an `openalex_id` column) and trace both backward references and forward citations on OpenAlex:

```bash
# Dry run to verify seed counts
python3 scripts/snowball.py --seeds data/deep_corpus_217.csv --dry-run

# Round 1 (default --max-forward-per-seed 200 reproduces the 2026-12-11 snapshot; pass 0 for full cursor pagination)
python3 scripts/snowball.py \
  --seeds workspace/round1_seeds.csv \
  --seen workspace/stage1_candidates.csv \
  --email you@institution.edu \
  --out workspace/snowball_r1_candidates.csv
```

Screen `workspace/snowball_r1_candidates.csv` using the same rules (`IC1-IC6`, `EC2-EC9`). Feed only the newly admitted papers from Round 1 into Round 2, updating `--seen` to include all previously screened records, and repeat until a round admits zero new papers:

- **Round 1:** +37 admitted (6,241 backward references / 4,201 unique new; 9,234 forward citations)
- **Round 2:** +3 admitted (1,605 backward references / 934 unique new; 5,187 forward citations)
- **Round 3:** +0 admitted (148 backward references / 69 unique new; 205 forward citations; convergence reached)

### Step 5: Stage-3 Proceedings Table-of-Contents Check

To compensate for indexing delays in recently published proceedings, manually scan the official 2025-2026 tables of contents of whitelisted flagship venues (yielding +6 peer-reviewed papers in our December 11, 2026 snapshot across ICSE 2026, IEEE RA-L 2025, RSS 2025, CoRL 2026, IJCAI 2026, and IROS 2026).

### Step 6: Structured Coding and Final Audit

Code all qualified studies according to the taxonomy codebook in [PROTOCOL.md](PROTOCOL.md) (primary and secondary `SS0/SS1/SS2` layers, 3x3 subcategories, assurance technology, platform, hazard `H1-H9`, constraint `C1-C6`, intervention authority, evaluation setting, and live hardware status). Finally, run:

```bash
python3 scripts/verify_corpus.py
```

to confirm that all PRISMA counts, CSV tables, and JSON records close without discrepancy.

## Notes on Reproducibility

1. **Snapshot drift:** OpenAlex and Crossref indices change daily, and arXiv citation counts increase over time. Live re-runs after December 11, 2026 will return additional citations and newly indexed late-2026 proceedings.
2. **LNCS disambiguation:** Because OpenAlex groups multiple Springer conferences under a single LNCS source ID (`S106296714`), `scripts/retrieve.py` queries Crossref by DOI to verify exact proceedings titles for ECCV, CAV, TACAS, FM, and RV. Passing `--skip-lncs-check` disables this step for faster dry testing.
3. **Copyright:** Full-text PDFs of copyrighted publications are not redistributed in this repository. All 493 studies are indexed by title, authors, venue, year, DOI, and OpenAlex ID in `data/`.
