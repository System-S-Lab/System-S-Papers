# Systematic Literature Review Protocol

This document records the search scope, venue whitelist, query design, screening criteria, EC9 decision rubric, and taxonomy codebook used to construct the 493-study corpus in `data/`.

- **Search window:** January 1, 2017 to December 11, 2026
- **Qualified corpus:** 493 studies (478 methodology papers + 15 safety benchmarks; 96.8% peer-reviewed)
- **Analysis partition:** 217 non-redundant deep-analysis studies (202 methodology + 15 benchmarks) + 276 full-text-verified EC9 homogeneous control variants (retained in all global statistics)

---

## 1. Venue Whitelist (44 Fixed Flagship Venues Across 6 Disciplines)

| Discipline | Count | Journals | Conferences |
|---|---:|---|---|
| Software Engineering | 7 | IEEE TSE, ACM TOSEM | ICSE, SEAMS, FSE, ASE, ISSTA |
| Formal Methods & RV | 5 | None | CAV, TACAS, FM, RV, HSCC |
| Security & CPS | 7 | ACM TCPS | IEEE S&P, ACM CCS, USENIX Security, NDSS, ACM/IEEE ICCPS, IEEE/IFIP DSN |
| AI / ML / CV / NLP | 11 | AIJ | NeurIPS (incl. D&B), ICML, ICLR, AAAI, IJCAI, CVPR, ICCV, ECCV, ACL, EMNLP |
| Robotics | 8 | IEEE T-RO, IJRR, Science Robotics, IEEE RA-L | ICRA, IROS, RSS, CoRL |
| Automatic Control | 6 | Automatica, IEEE TAC, IEEE TCST, IEEE L-CSS | IEEE CDC, ACC |
| **Frontier Preprints** | - | None | arXiv (`cs.RO`, `cs.AI`; 2025-2026 only, `>= 5` citations at cutoff) |

Springer LNCS venues (ECCV, CAV, TACAS, FM, RV) share OpenAlex source ID `S106296714` and are disambiguated by matching Crossref `container-title` against the regular expressions stored in `config/venues.json`.

---

## 2. PRISMA-2020 Screening Ledger (December 11, 2026 Snapshot)

| Stage | Operation / Rule | Excluded | Admitted | Cumulative |
|---|---|---:|---:|---:|
| Stage 1: Automated Search | Q01-Q13 across 44 venues + arXiv after EC1 deduplication | - | 2,773 unique | - |
| Stage 1: Screening | EC6 ordinary planning/SLAM (1,664), EC4 non-physical (399), EC8 task-only recovery (112), EC7 offline-only (98), EC3 surveys (25), EC2 venue/citation (16), EC5 pure cyber (12) | -2,326 | 447 qualified | 447 (171 deep + 276 EC9) |
| Stage 2: Snowballing R1 | 6,241 backward refs (4,201 unique new) + 9,234 forward cites | - | +37 | 484 (208 deep + 276 EC9) |
| Stage 2: Snowballing R2 | 1,605 backward refs (934 unique new) + 5,187 forward cites | - | +3 | 487 (211 deep + 276 EC9) |
| Stage 2: Snowballing R3 | 148 backward refs (69 unique new) + 205 forward cites | - | +0 | 487 |
| Stage 3: TOC Scan | 2025-2026 flagship proceedings TOC check (ICSE'26, RA-L'25, RSS'25, CoRL'26, IJCAI'26, IROS'26) | - | +6 | **493** (217 deep + 276 EC9) |

---

## 3. Inclusion and Exclusion Criteria

### Inclusion Criteria
- **IC1 (Embodied physical interaction):** Targets autonomous physical robots or high-fidelity embodied robotic interaction.
- **IC2 (Independent runtime safety mechanism or benchmark):** Proposes a functionally differentiated runtime behavioral safety mechanism (monitoring, gating, filtering, predictive shielding, active sensing, physical recovery, or handover) or a dedicated embodied safety/recovery benchmark.
- **IC3 (Explicit physical hazards or behavioral constraints):** Addresses concrete physical harm (collision, clamping, fall, drop, spill, contact force, thermal/electrical harm) or operational safety rules.
- **IC4 (Publication window and form):** Full-length English research paper dated January 1, 2017 to December 11, 2026.
- **IC5 (Venue or preprint gate):** Published in one of the 44 whitelisted venues, or a 2025-2026 arXiv (`cs.RO`/`cs.AI`) preprint with at least 5 citations on OpenAlex as of December 11, 2026.
- **IC6 (Deep-analysis novelty):** Provides architectural or empirical value beyond saturated single-layer geometric control or classical actuator fault-tolerant control (FTC) templates (papers meeting IC1-IC5 but not IC6 are routed to EC9 and kept in all global statistics).

### Exclusion and Routing Rules
- **EC1:** Duplicate record across queries or preprint superseded by a peer-reviewed publication.
- **EC2:** Outside the 44-venue whitelist, outside 2017-2026, or arXiv preprint below the 5-citation threshold.
- **EC3:** Secondary study (survey, taxonomy, or position paper; cited in Related Work rather than primary corpus).
- **EC4:** Purely digital software agent or abstract control theory without embodied physical dynamics.
- **EC5:** Purely cybersecurity or privacy attack/defense without physical behavioral safety assurance.
- **EC6:** Ordinary perception, localization/SLAM, grasping, or motion planning lacking an independent safety layer.
- **EC7:** Offline design-time verification, static model checking, or training-time reward shaping without runtime supervision.
- **EC8:** Task-only failure retry or replanning without physical safety constraints or hazard containment.
- **EC9 (Homogeneous control pool, retained globally):** Qualified study routed out of per-module prose to avoid repetition if and only if all three conditions hold:
  1. Belongs to a saturated geometric-control or classical actuator-FTC lineage (CBF-QP, Hamilton-Jacobi reachability, tube/robust MPC, or classical linear/adaptive actuator FTC).
  2. Operates strictly within a single control layer (SS0/SS1 geometric invariance or SS2-B parametric actuator accommodation) without foundation models, semantic perception, temporal-logic diagnosis, or cross-layer orchestration.
  3. Its broad methodological class (evaluated at the subcategory-lineage level, such as all deep SS0-B CBF filters, SS1-B/C reachability/MPC shields, or SS2-B physical fault-recovery studies rather than narrower table display rows) already has at least 10 deep-analysis exemplars selected for architectural diversity.

*Note on the 15 SS2 EC9 papers:* These 15 classical actuator-FTC papers (5 ACC, 5 IEEE CDC, 4 IEEE TCST, 1 IEEE L-CSS) actively reconfigure control allocation after rotor or joint actuator loss (satisfying the proactive SS2-B definition) while following saturated single-layer parametric FTC templates already covered by deep SS2-B exemplars.

---

## 4. Coding Protocol and Taxonomy Codebook

1. **Pilot calibration:** Two authors calibrated the codebook on boundary papers before full coding.
2. **Independent dual coding:** Both authors independently screened and coded all 493 studies in full text.
3. **Consistency and reconciliation:** Automated checks verified zero duplicates and closed PRISMA counts; any disagreement on eligibility, EC9 routing, or primary labels was resolved through joint full-text review, with a third senior author adjudicating remaining boundary cases.

### Primary Layers and Unified 3x3 Subcategories
- **SS0 (Reactive Behavioral Safety):** `SS0-A: Failure Detection`, `SS0-B: Action Filtering`, `SS0-C: Rule Gating`
- **SS1 (Predictive Behavioral Safety):** `SS1-A: Risk Forecasting`, `SS1-B: Trajectory Shaping`, `SS1-C: Backup Switching`
- **SS2 (Proactive Behavioral Safety):** `SS2-A: Active Sensing`, `SS2-B: Physical Recovery`, `SS2-C: Replanning & Handover`
- **B (Safety Benchmarks):** `B-A: Safe RL and Physical Damage`, `B-B: Task and Instruction Safety`, `B-C: Execution and Red-Teaming Safety`

### Coded Attributes (`data/corpus_493.json`)
- `primary_layer`, `secondary_layers`, `subcategory`
- `safety_tech`: Primary assurance technology family (11 categories)
- `hazard`: Primary physical hazard (`H1` Impact/Collision through `H9` Thermal/Electrical)
- `constraint`: Primary safety constraint (`C1` Spatial through `C6` Uncertainty/Confidence)
- `authority`: Dominant intervention authority (`Observe/Alert`, `Veto/Gate`, `Modify/Filter`, `Switch/Fallback`, `Adapt/Repair`, `Escalate`)
- `eval_type` & `has_hardware`: Evaluation regime (`Hardware`, `Mixed`, `Sim`, `Offline/Benchmark`, `Theory`) and live closed-loop hardware flag
