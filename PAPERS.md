# System-S Curated Paper Index (217 Deep-Analysis Studies)

This index lists all **217 full-text deep-analysis studies** (202 methodology papers and 15 safety benchmarks) reviewed in:

> **System-S: A Systematic Review of Independent Behavioral Safety Assurance for Embodied AI**

Every bibliography number **`[N]`** matches the reference numbering in the paper text, Tables 6--9, and **Figure 6** (`corpus_map`). A `+` suffix (e.g., **`[35]+`**) marks studies that span secondary cross-layer roles, matching the bold `+` pills in Figure 6. For copyright compliance, we link directly to each paper's official publisher DOI, arXiv preprint, or OpenAlex record rather than redistributing publisher PDFs.

- Machine-readable table with `[N]` mappings: [`data/deep_corpus_217.csv`](data/deep_corpus_217.csv)
- Full 2,773-record Stage-1 screening log: [`data/stage1_screening_log_2773.csv`](data/stage1_screening_log_2773.csv)
- Full 493-study coded dataset (including 276 EC9 control variants): [`data/corpus_493.json`](data/corpus_493.json) and [`data/ec9_corpus_276.csv`](data/ec9_corpus_276.csv)
- Complete 276-entry BibTeX file matching the paper: [`data/references.bib`](data/references.bib)

## Contents

- **System-S0 (SS0): Reactive Behavioral Safety** (79)
  - [SS0-A: Failure Detection](#ss0-a-failure-detection) (29)
  - [SS0-B: Action Filtering](#ss0-b-action-filtering) (27)
  - [SS0-C: Rule Gating](#ss0-c-rule-gating) (23)
- **System-S1 (SS1): Predictive Behavioral Safety** (68)
  - [SS1-A: Risk Forecasting](#ss1-a-risk-forecasting) (12)
  - [SS1-B: Trajectory Shaping](#ss1-b-trajectory-shaping) (24)
  - [SS1-C: Backup Switching](#ss1-c-backup-switching) (32)
- **System-S2 (SS2): Proactive Behavioral Safety** (55)
  - [SS2-A: Active Sensing](#ss2-a-active-sensing) (8)
  - [SS2-B: Physical Recovery](#ss2-b-physical-recovery) (27)
  - [SS2-C: Replanning & Handover](#ss2-c-replanning--handover) (20)
- **Safety Benchmarks and Physical Red-Teaming** (15)
  - [B-A: Safe RL, Physical Damage, and Recovery](#b-a-safe-rl-physical-damage-and-recovery) (3)
  - [B-B: Task and Instruction Safety](#b-b-task-and-instruction-safety) (7)
  - [B-C: Execution and Red-Teaming Safety](#b-c-execution-and-red-teaming-safety) (5)

## System-S0 (SS0): Reactive Behavioral Safety (79)

### SS0-A: Failure Detection

| Ref | Paper | Venue | Cross-Layer | Authority | Live HW |
| :--- | :--- | :--- | :--- | :--- | :---: |
| [33] | [SAFE: Multitask Failure Detection for Vision-Language-Action Models](https://doi.org/10.52202/085713-1337) | NeurIPS (2025) | -- | Observe/Alert | Yes |
| [93] | [SMARLA: A Safety Monitoring Approach for Deep Reinforcement Learning Agents](https://doi.org/10.1109/tse.2024.3491496) | IEEE TSE (2024) | -- | Observe/Alert | No |
| [94] | **TaskAware-Percept**: [Task-Aware Risk Estimation of Perception Failures for Autonomous Vehicles](https://doi.org/10.15607/rss.2023.xix.100) | RSS (2023) | -- | Observe/Alert | No |
| **[98]+** | [TAIL-Safe: Task-Agnostic Safety Monitoring for Imitation Learning Policies](https://openalex.org/W7160296391) | RSS (2026) | SS1, SS2 | Modify/Filter | Yes |
| [107] | [I-FailSense: Towards General Robotic Failure Detection with Vision-Language Models](https://doi.org/10.1109/icra57385.2026.11695934) | ICRA (2026) | -- | Observe/Alert | No |
| [108] | [Fail-RAG: A Retrieval Augmented Generation Informed Framework for Robot Failure Identification](https://doi.org/10.1109/iros61738.2026.11776157) | IROS (2026) | -- | Observe/Alert | Yes |
| [109] | **ARMOR**: [Self-Refining Vision Language Model for Robotic Failure Detection and Reasoning](https://doi.org/10.48550/arxiv.2602.12405) | ICLR (2026) | -- | Observe/Alert | Yes |
| **[110]+** | [RoboFailRing: Retrieval-Augmented and Language Grounding Failure Detection for VLM-enabled Robotic Manipulation](https://doi.org/10.18653/v1/2026.acl-long.602) | ACL (2026) | SS2 | Observe/Alert | Yes |
| [111] | **ActiveCritic-ECCV**: [From Passive Observer to Active Critic: Reinforcement Learning Elicits Process Reasoning for Robotic Manipulation](https://doi.org/10.1007/978-3-032-37383-0_33) | ECCV (2026) | -- | Observe/Alert | Yes |
| [124] | [Unpacking Failure Modes of Generative Policies: Runtime Monitoring of Consistency and Progress (Sentinel)](https://openalex.org/W4403964156) | CoRL (2024) | -- | Observe/Alert | Yes |
| [125] | [Can We Detect Failures Without Failure Data? Uncertainty-Aware Runtime Failure Detection for Imitation Learning Policies (FAIL-Detect)](https://doi.org/10.15607/rss.2025.xxi.073) | RSS (2025) | -- | Observe/Alert | Yes |
| **[126]+** | [RC-NF: Robot-Conditioned Normalizing Flow for Real-Time Anomaly Detection in Robotic Manipulation](https://openalex.org/W7135210848) | CVPR (2026) | SS2 | Switch/Fallback | Yes |
| **[127]+** | **FoMo-FD**: [Failure Detection for Surgical Robot Imitation Policies Via Flow-Matching World Modeling](https://doi.org/10.1109/lra.2026.3761270) | IEEE RA-L (2026) | SS1 | Observe/Alert | Yes |
| [128] | **FIDeL**: [Failure Identification in Imitation Learning via Statistical and Semantic Filtering](https://doi.org/10.1109/icra57385.2026.11696900) | ICRA (2026) | -- | Observe/Alert | Yes |
| **[129]+** | [Hide-and-Seek in Trajectories: Discovering Failure Signals for VLA Runtime Monitoring](https://doi.org/10.48550/arxiv.2605.30834) | arXiv (2026) | SS1 | Observe/Alert | Yes |
| [130] | **Farid et al. (QAD)**: [Task-Relevant Failure Detection for Trajectory Predictors in Autonomous Vehicles](https://openalex.org/W4288055043) | CoRL (2023) | -- | Observe/Alert | No |
| [131] | **Wellhausen et al.**: [Safe Robot Navigation Via Multi-Modal Anomaly Detection](https://doi.org/10.1109/lra.2020.2967706) | IEEE RA-L (2020) | -- | Observe/Alert | No |
| [132] | [FINO-Net: A Deep Multimodal Sensor Fusion Framework for Manipulation Failure Detection](https://doi.org/10.1109/iros51168.2021.9636455) | IROS (2021) | -- | Observe/Alert | No |
| [133] | [VERF: Runtime Monitoring of Pose Estimation With Neural Radiance Fields](https://doi.org/10.1109/lra.2023.3341765) | IEEE RA-L (2024) | -- | Observe/Alert | No |
| [134] | **Willibald et al.**: [Multimodal Anomaly Detection with a Mixture-of-Experts](https://doi.org/10.1109/iros60139.2025.11245878) | IROS (2025) | -- | Observe/Alert | Yes |
| [135] | **Grambow et al.**: [Anomaly Detection for Generic Failure Monitoring in Robotic Assembly, Screwing and Manipulation](https://doi.org/10.1109/lra.2026.3664647) | IEEE RA-L (2026) | -- | Veto/Gate | Yes |
| **[136]+** | **Ho et al.**: [World Model Failure Classification and Anomaly Detection for Autonomous Inspection](https://doi.org/10.1109/icra57385.2026.11695901) | ICRA (2026) | SS2 | Switch/Fallback | Yes |
| **[137]+** | **Uncert-MotionFail**: [Failure Detection for Motion Prediction of Autonomous Driving: An Uncertainty Perspective](https://doi.org/10.1109/icra48891.2023.10160596) | ICRA (2023) | SS1 | Observe/Alert | No |
| **[138]+** | **UAV-MLRM-EL**: [Evaluation of Runtime Monitoring for UAV Emergency Landing](https://doi.org/10.1109/icra46639.2022.9811924) | ICRA (2022) | SS2 | Switch/Fallback | No |
| [139] | [PerceMon: Online Monitoring for Perception Systems](https://doi.org/10.1007/978-3-030-88494-9_18) | RV (2021) | -- | Observe/Alert | No |
| [140] | **CertPose-CAV**: [Perception with Guarantees: Certified Pose Estimation via Reachability Analysis](https://doi.org/10.1007/978-3-032-32537-2_23) | CAV (2026) | -- | Observe/Alert | No |
| [141] | **Choi et al. (CI)**: [Detecting Attacks Against Robotic Vehicles: A Control Invariant Approach](https://openalex.org/W2891240227) | ACM CCS (2018) | -- | Observe/Alert | Yes |
| [142] | [SAVIOR: Securing Autonomous Vehicles with Robust Physical Invariants](https://openalex.org/W3048912858) | USENIX Security (2020) | -- | Observe/Alert | Yes |
| **[143]+** | **NeuralFDI-SafeCtrl**: [Model-Free Neural Fault Detection and Isolation for Safe Control](https://doi.org/10.1109/lcsys.2023.3302768) | IEEE L-CSS (2023) | SS2 | Switch/Fallback | No |

### SS0-B: Action Filtering

| Ref | Paper | Venue | Cross-Layer | Authority | Live HW |
| :--- | :--- | :--- | :--- | :--- | :---: |
| [31] | [Safe-Night VLA: Seeing the Unseen via Thermal-Perceptive Vision-Language-Action Models for Safety-Critical Manipulation](https://arxiv.org/abs/2603.05754v3) | IROS (2026) | -- | Modify/Filter | Yes |
| [34] | **OSCBF**: [Safe, Task-Consistent Manipulation with Operational Space Control Barrier Functions](https://doi.org/10.1109/iros60139.2025.11246389) | IROS (2025) | -- | Modify/Filter | Yes |
| [57] | **Califano et al.**: [Limiting Kinetic Energy Through Control Barrier Functions: Analysis and Experimental Validation](https://doi.org/10.1109/lra.2025.3578847) | IEEE RA-L (2025) | -- | Modify/Filter | Yes |
| [105] | **AEGIS (VLSA)**: [VLSA: Vision-Language-Action Models with Plug-and-Play Safety Constraint Layer](https://openalex.org/W4417446096) | IROS (2026) | -- | Modify/Filter | Yes |
| [106] | [Your Model Already Knows: Attention-Guided Safety Filter for Vision-Language-Action Models](https://doi.org/10.48550/arxiv.2606.09749) | arXiv (2026) | -- | Modify/Filter | No |
| [118] | **Grasp-CBF**: [Control Barrier Functions for Mechanical Systems: Theory and Application to Robotic Grasping](https://doi.org/10.1109/tcst.2019.2952317) | IEEE TCST (2019) | -- | Modify/Filter | Yes |
| [144] | **Lucci et al.**: [Combining Speed and Separation Monitoring With Power and Force Limiting for Safe Collaborative Robotics Applications](https://openalex.org/W3043377354) | IEEE RA-L (2020) | -- | Modify/Filter | Yes |
| [145] | **Dickson et al.**: [Safe Autonomous Environmental Contact for Soft Robots Using Control Barrier Functions](https://doi.org/10.1109/lra.2025.3609669) | IEEE RA-L (2025) | -- | Modify/Filter | Yes |
| [146] | **Pagliocca et al.**: [Encoding Material Safety Using Control Barrier Functions for Soft Actuator Control](https://doi.org/10.1109/lra.2026.3681103) | IEEE RA-L (2026) | -- | Modify/Filter | No |
| [147] | **Salt Ducaju et al.**: [Null-Space Compliance Variation for Safe Human-Robot Collaboration in Redundant Manipulators using Safety Control Barrier Functions](https://doi.org/10.1109/iros55552.2023.10342181) | IROS (2023) | -- | Modify/Filter | Yes |
| [148] | **Passivity-CBF-HRI**: [Control Barrier Functions for Singularity Avoidance in Passivity-Based Manipulator Control](https://doi.org/10.1109/cdc45484.2021.9683597) | IEEE CDC (2021) | -- | Modify/Filter | No |
| [149] | **Muchacho et al.**: [Unifying Complementarity Constraints and Control Barrier Functions for Safe Whole-Body Robot Control](https://doi.org/10.1109/tac.2026.3716907) | IEEE TAC (2026) | -- | Modify/Filter | No |
| [150] | **Bahati et al. (PSF)**: [Dynamic Safety in Complex Environments: Synthesizing Safety Filters with Poisson's Equation](https://doi.org/10.15607/rss.2025.xxi.137) | RSS (2025) | -- | Modify/Filter | Yes |
| [151] | **Wilkinson et al. (3D PSF)**: [Full-Body Dynamic Safety for Robot Manipulators: 3D Poisson Safety Functions for CBF-Based Safety Filters](https://doi.org/10.1109/iros61738.2026.11776760) | IROS (2026) | -- | Modify/Filter | Yes |
| [152] | **SAFER-Splat**: [A Control Barrier Function for Safe Navigation with Online Gaussian Splatting Maps](https://doi.org/10.1109/icra55743.2025.11128723) | ICRA (2025) | -- | Modify/Filter | Yes |
| [153] | **Tong et al. (NeRF-CBF)**: [Enforcing Safety for Vision-Based Controllers via Control Barrier Functions and Neural Radiance Fields](https://doi.org/10.1109/icra48891.2023.10161482) | ICRA (2023) | -- | Modify/Filter | No |
| [154] | **Humanoid-WBC-CBF**: [Safe Whole-Body Task Space Control for Humanoid Robots](https://doi.org/10.23919/acc60939.2024.10644227) | ACC (2024) | -- | Modify/Filter | Yes |
| **[155]+** | [ConBaT: Control Barrier Transformer for Safe Robot Learning from Demonstrations](https://doi.org/10.1109/icra57147.2024.10611109) | ICRA (2024) | SS2 | Modify/Filter | No |
| **[156]+** | [GCBF+: A Neural Graph Control Barrier Function Framework for Distributed Safe Multiagent Control](https://doi.org/10.1109/tro.2025.3530348) | IEEE T-RO (2025) | SS2 | Modify/Filter | Yes |
| [157] | **FT-NCBF**: [Fault Tolerant Neural Control Barrier Functions for Robotic Systems under Sensor Faults and Attacks](https://doi.org/10.1109/icra57147.2024.10610491) | ICRA (2024) | -- | Modify/Filter | No |
| **[158]+** | **Choi et al. (GP-CF-SOCP)**: [Constraint-Guided Online Data Selection for Scalable Data-Driven Safety Filters in Uncertain Robotic Systems](https://doi.org/10.1109/tro.2025.3577022) | IEEE T-RO (2025) | SS2 | Modify/Filter | Yes |
| [159] | **Daş & Burdick (UE-CBF)**: [Robust Control Barrier Functions Using Uncertainty Estimation With Application to Mobile Robots](https://doi.org/10.1109/tac.2025.3538742) | IEEE TAC (2025) | -- | Modify/Filter | Yes |
| [160] | **Brunke et al. (Multi-CBF)**: [Preventing Inactive CBF Safety Filters Caused by Incorrect Relative Degree Assumptions](https://doi.org/10.1109/tac.2025.3608258) | IEEE TAC (2026) | -- | Modify/Filter | Yes |
| [161] | **BCBF**: [Belief Control Barrier Functions for Risk-Aware Control](https://doi.org/10.1109/lra.2023.3330662) | IEEE RA-L (2023) | -- | Modify/Filter | Yes |
| [162] | [T-CBF: Traversability-based Control Barrier Function to Navigate Vertically Challenging Terrain](https://doi.org/10.1109/iros60139.2025.11247669) | IROS (2025) | -- | Modify/Filter | Yes |
| **[163]+** | [Towards Safe Reinforcement Learning with a Safety Editor Policy (SEditor)](https://openalex.org/W7133184370) | NeurIPS (2022) | SS2 | Modify/Filter | No |
| [164] | **Conformal-NCBF**: [Probabilistic Safety for Hard-to-Formalize Constraints via Conformal Neural CBFs](https://doi.org/10.1109/cdc57313.2025.11312782) | IEEE CDC (2025) | -- | Modify/Filter | No |

### SS0-C: Rule Gating

| Ref | Paper | Venue | Cross-Layer | Authority | Live HW |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **[32]+** | [Plug in the Safety Chip: Enforcing Constraints for LLM-driven Robot Agents](https://doi.org/10.1109/icra57147.2024.10611447) | ICRA (2024) | SS2 | Veto/Gate | Yes |
| **[64]+** | [RoboSafe: Safeguarding Embodied Agents via Executable Safety Logic](https://arxiv.org/abs/2512.21220) | ICLR (2026) | SS2 | Adapt/Repair | Yes |
| **[65]+** | [Safety Guardrails for LLM-Enabled Robots (RoboGuard)](https://doi.org/10.1109/LRA.2026.3667488) | IEEE RA-L (2026) | SS2 | Veto/Gate | Yes |
| [92] | **RTLola-UAV**: [RTLola Cleared for Take-Off: Monitoring Autonomous Aircraft](https://doi.org/10.1007/978-3-030-53291-8_3) | CAV (2020) | -- | Observe/Alert | Yes |
| [119] | **SceneFlow**: [Scene Flow Specifications: Encoding and Monitoring Rich Temporal Safety Properties of Autonomous Systems](https://doi.org/10.1145/3729382) | FSE (2025) | -- | Observe/Alert | No |
| [120] | **Colledanchise et al.**: [Formalizing the Execution Context of Behavior Trees for Runtime Verification of Deliberative Policies](https://doi.org/10.1109/iros51168.2021.9636129) | IROS (2021) | -- | Observe/Alert | Yes |
| [121] | **UAV-AssumeRV**: [Assumption Monitoring Using Runtime Verification for UAV Temporal Task Plan Executions](https://doi.org/10.1109/icra48506.2021.9561671) | ICRA (2021) | -- | Observe/Alert | Yes |
| [122] | **CORE**: [Contextual Safety Reasoning and Grounding for Open-World Robots](https://arxiv.org/abs/2602.19983v2) | arXiv (2026) | -- | Modify/Filter | Yes |
| [123] | **RTLola-ROS**: [A ROS Adapter for RTLola](https://doi.org/10.1007/978-3-032-05435-7_6) | RV (2025) | -- | Observe/Alert | Yes |
| **[165]+** | [SELP: Generating Safe and Efficient Task Plans for Robot Agents with Large Language Models](https://arxiv.org/abs/2409.19471 / ICRA 2025) | ICRA (2025) | SS2 | Veto/Gate | Yes |
| **[166]+** | **Srinivasan & Coogan**: [Control of Mobile Robots Using Barrier Functions Under Temporal Logic Specifications](https://doi.org/10.1109/tro.2020.3031254) | IEEE T-RO (2021) | SS1 | Modify/Filter | Yes |
| [167] | **STL-CBF**: [Control Barrier Functions for Signal Temporal Logic Tasks](https://doi.org/10.1109/lcsys.2018.2853182) | IEEE L-CSS (2018) | -- | Modify/Filter | No |
| **[168]+** | [REDriver: Runtime Enforcement for Autonomous Vehicles](https://doi.org/10.1145/3597503.3639151) | ICSE (2024) | SS1 | Modify/Filter | No |
| **[169]+** | **STL-RE-HSCC**: [Runtime Enforcement of CPS against Signal Temporal Logic](https://doi.org/10.1145/3716863.3718052) | HSCC (2025) | SS1 | Modify/Filter | No |
| [170] | **SymbEnforce-RV**: [Combining Symbolic Runtime Enforcers for Cyber-Physical Systems](https://doi.org/10.1007/978-3-319-67531-2_5) | RV (2017) | -- | Modify/Filter | Yes |
| [171] | **SafeRob-MCRV**: [Combining Model Checking and Runtime Verification for Safe Robotics](https://doi.org/10.1007/978-3-319-67531-2_11) | RV (2017) | -- | Observe/Alert | No |
| [172] | [AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents](https://doi.org/10.1145/3744916.3764546) | ICSE (2026) | -- | Veto/Gate | No |
| [173] | **UAS-StreamRV**: [Stream Runtime Monitoring on UAS](https://doi.org/10.1007/978-3-319-67531-2_3) | RV (2017) | -- | Observe/Alert | Yes |
| [174] | **CARLA-RV**: [Runtime Verification of Autonomous Driving Systems in CARLA](https://doi.org/10.1007/978-3-030-60508-7_9) | RV (2020) | -- | Observe/Alert | No |
| **[175]+** | **Code-as-Monitor (CaM)**: [Code-as-Monitor: Constraint-aware Visual Programming for Reactive and Proactive Robotic Failure Detection](https://doi.org/10.1109/CVPR52734.2025.00649) | CVPR (2025) | SS1 | Adapt/Repair | Yes |
| **[176]+** | [VASO: Formally Verifiable Self-Evolving Skills for Physical AI Agents](https://arxiv.org/abs/2606.05395v1) | arXiv (2026) | SS2 | Adapt/Repair | Yes |
| [177] | **GrammarSafe-SEAMS**: [Grammar-Constrained Refinement of Safety Operational Rules Using Language in the Loop: What Could Go Wrong](https://doi.org/10.1145/3788550.3794884) | SEAMS (2026) | -- | Veto/Gate | No |
| [178] | [Rule-VLN: Bridging Perception and Compliance via Semantic Reasoning and Geometric Rectification](https://doi.org/10.1007/978-3-032-37252-9_26) | ECCV (2026) | -- | Veto/Gate | No |

## System-S1 (SS1): Predictive Behavioral Safety (68)

### SS1-A: Risk Forecasting

| Ref | Paper | Venue | Cross-Layer | Authority | Live HW |
| :--- | :--- | :--- | :--- | :--- | :---: |
| [183] | **Conformal STL RV**: [Conformal Prediction for STL Runtime Verification](https://openalex.org/W4368362708) | ACM/IEEE ICCPS (2023) | -- | Observe/Alert | No |
| **[185]+** | **S-ATLAS**: [Probabilistically Correct Language-Based Multi-Robot Planning Using Conformal Prediction](https://doi.org/10.1109/lra.2024.3504233) | IEEE RA-L (2024) | SS2 | Escalate | No |
| [186] | [pacSTL: PAC-Bounded Signal Temporal Logic From Data-Driven Reachability Analysis](https://doi.org/10.1109/lcsys.2026.3715556) | IEEE L-CSS (2026) | -- | Observe/Alert | No |
| [188] | [Failure Prediction at Runtime for Generative Robot Policies (FIPER)](https://doi.org/10.52202/085713-0260) | NeurIPS (2025) | -- | Observe/Alert | Yes |
| [189] | **Robust Conformal STL RV**: [Robust Conformal Prediction for STL Runtime Verification under Distribution Shift](https://doi.org/10.1109/ICCPS61052.2024.00022) | ACM/IEEE ICCPS (2024) | -- | Observe/Alert | No |
| [190] | [Conformal Prediction for Uncertainty-Aware Planning with Diffusion Dynamics Model (PlanCP)](https://doi.org/10.52202/075280-3521) | NeurIPS (2023) | -- | Observe/Alert | No |
| [191] | **Bayesian Intent RV**: [Predictive Runtime Monitoring for Mobile Robots using Logic-Based Bayesian Intent Inference](https://doi.org/10.1109/icra48506.2021.9561193) | ICRA (2021) | -- | Observe/Alert | No |
| **[192]+** | **Multimodal-CamFault**: [Multimodal Failure Prediction for Vision-based Manipulation Tasks with Camera Faults](https://doi.org/10.1109/iros58592.2024.10802274) | IROS (2024) | SS0 | Observe/Alert | No |
| **[193]+** | **Petri-PredRV**: [Predictive Runtime Verification of Skill-based Robotic Systems using Petri Nets](https://doi.org/10.1109/icra48891.2023.10160434) | ICRA (2023) | SS0 | Observe/Alert | Yes |
| **[194]+** | **Model-Based IIL Monitor**: [Model-Based Runtime Monitoring with Interactive Imitation Learning](https://doi.org/10.1109/icra57147.2024.10611038) | ICRA (2024) | SS2 | Escalate | Yes |
| **[195]+** | **BCVA (Asking for Help)**: [Asking for Help: Failure Prediction in Behavioral Cloning through Value Approximation](https://doi.org/10.1109/icra48891.2023.10161004) | ICRA (2023) | SS2 | Escalate | Yes |
| **[196]+** | [Safe Planning in Unknown Environments Using Conformalized Semantic Maps](https://arxiv.org/abs/2509.25124v2) | IEEE RA-L (2026) | SS2 | Adapt/Repair | Yes |

### SS1-B: Trajectory Shaping

| Ref | Paper | Venue | Cross-Layer | Authority | Live HW |
| :--- | :--- | :--- | :--- | :--- | :---: |
| [30] | [SafeDreamer: Safe Reinforcement Learning with World Models](https://openalex.org/W4384615688) | ICLR (2024) | -- | Modify/Filter | No |
| [66] | **Proactive Slip Control (PSC)**: [Proactive Slip Control by Learned Slip Model and Trajectory Adaptation](https://openalex.org/W4295884382) | CoRL (2023) | -- | Modify/Filter | Yes |
| [75] | **SLS2 (Pixels to Proofs)**: [Pixels to Proofs: Probabilistically-Safe Latent World Model Control via Parallel Conformal Robust MPC](https://arxiv.org/abs/2606.15594v1) | arXiv (2026) | -- | Modify/Filter | Yes |
| [180] | **Predictive Safety Filter (PSF)**: [A Predictive Safety Filter for Learning-Based Control of Constrained Nonlinear Dynamical Systems](https://doi.org/10.1016/j.automatica.2021.109597) | Automatica (2021) | -- | Modify/Filter | No |
| [184] | **CP Safe Planning**: [Safe Planning in Dynamic Environments Using Conformal Prediction](https://openalex.org/W4383112515) | IEEE RA-L (2023) | -- | Modify/Filter | No |
| [197] | [Safety-Aware Shared Autonomy via World-Model Constrained Planning (WASP)](https://openalex.org/W7213437518) | IJCAI (2026) | -- | Modify/Filter | No |
| [198] | **Conformal PSF**: [Conformal Predictive Safety Filter for RL Controllers in Dynamic Environments](https://doi.org/10.1109/lra.2023.3322644) | IEEE RA-L (2023) | -- | Modify/Filter | No |
| [199] | **CRC-SF**: [Safe Probabilistic Planning for Human-Robot Interaction using Conformal Risk Control](https://doi.org/10.1109/iros60139.2025.11247339) | IROS (2025) | -- | Modify/Filter | No |
| [200] | **PMPSC**: [Probabilistic Model Predictive Safety Certification for Learning-Based Control](https://doi.org/10.1109/tac.2021.3049335) | IEEE TAC (2022) | -- | Modify/Filter | No |
| [201] | **GPU-SLS**: [Safe Large-Scale Robust Nonlinear MPC in Milliseconds via Reachability-Constrained System Level Synthesis on the GPU](https://doi.org/10.15607/rss.2026.xxii.103) | RSS (2026) | -- | Modify/Filter | Yes |
| [202] | **NS-VIMPC**: [Safe Beyond the Horizon: Efficient Sampling-based MPC with Neural Control Barrier Functions](https://doi.org/10.15607/RSS.2025.XXI.112) | RSS (2025) | -- | Modify/Filter | Yes |
| [203] | **DR-CVaR Safety Filtering**: [Distributionally Robust CVaR-Based Safety Filtering for Motion Planning in Uncertain Environments](https://doi.org/10.1109/icra57147.2024.10611276) | ICRA (2024) | -- | Modify/Filter | No |
| **[204]+** | **ACP-SafeCtrl**: [Safety-Critical Control with Uncertainty Quantification using Adaptive Conformal Prediction](https://doi.org/10.23919/acc60939.2024.10644391) | ACC (2024) | SS0 | Modify/Filter | No |
| [205] | [NeHMO: Neural Hamilton-Jacobi Reachability Learning for Decentralized Safe Multi-Arm Motion Planning](https://doi.org/10.1109/iros61738.2026.11776987) | IROS (2026) | -- | Modify/Filter | No |
| [206] | **Safety & Liveness HJ Filtering**: [On Safety and Liveness Filtering Using Hamilton-Jacobi Reachability Analysis](https://doi.org/10.1109/tro.2024.3454470) | IEEE T-RO (2024) | -- | Modify/Filter | Yes |
| [207] | **Reachability-Infused HRI Planning**: [On Infusing Reachability-Based Safety Assurance Within Planning Frameworks for Human-Robot Vehicle Interactions](https://doi.org/10.1177/0278364920950795) | IJRR (2020) | -- | Modify/Filter | Yes |
| **[208]+** | [Deception Game: Closing the Safety-Learning Loop in Interactive Robot Autonomy](https://openalex.org/W4386556465) | CoRL (2023) | SS2 | Modify/Filter | No |
| [209] | [SHARP: Shielding-Aware Robust Planning for Safe and Efficient Human-Robot Interaction](https://doi.org/10.1109/lra.2022.3155229) | IEEE RA-L (2022) | -- | Modify/Filter | No |
| [210] | **Safe MPD**: [Safe Model Predictive Diffusion with Shielding](https://doi.org/10.1109/icra57385.2026.11697214) | ICRA (2026) | -- | Modify/Filter | No |
| [211] | [SafeFlowMatcher: Safe and Fast Planning using Flow Matching with Control Barrier Functions](https://openalex.org/W4414968491) | ICLR (2026) | -- | Modify/Filter | No |
| [212] | **HCSF (Safety with Agency)**: [Safety with Agency: Human-Centered Safety Filter with Application to AI-Assisted Motorsports](https://doi.org/10.15607/RSS.2025.XXI.093) | RSS (2025) | -- | Modify/Filter | No |
| **[213]+** | **Safety-Shielded UAV RL**: [High-Speed Vision-Based Flight in Clutter With Safety-Shielded Reinforcement Learning](https://doi.org/10.1109/lra.2026.3703580) | IEEE RA-L (2026) | SS0 | Modify/Filter | Yes |
| [214] | **Discrete CBFs**: [Discrete Control Barrier Functions for Safety-Critical Control of Discrete Systems with Application to Bipedal Robot Navigation](https://doi.org/10.15607/rss.2017.xiii.073) | RSS (2017) | -- | Modify/Filter | No |
| **[215]+** | **MR-CBF**: [Measurement-Robust Control Barrier Functions: Certainty in Safety with Uncertainty in State](https://doi.org/10.1109/iros51168.2021.9636584) | IROS (2021) | SS0 | Modify/Filter | Yes |

### SS1-C: Backup Switching

| Ref | Paper | Venue | Cross-Layer | Authority | Live HW |
| :--- | :--- | :--- | :--- | :--- | :---: |
| [5] | [Generalizing Safety Beyond Collision-Avoidance via Latent-Space Reachability Analysis (LatentSafe)](https://doi.org/10.15607/rss.2025.xxi.113) | RSS (2025) | -- | Switch/Fallback | Yes |
| **[35]+** | [A General Safety Framework for Autonomous Manipulation in Human Environments (SARA-Shield)](https://doi.org/10.1109/tro.2026.3706550) | IEEE T-RO (2026) | SS0 | Switch/Fallback | Yes |
| **[56]+** | **PACS**: [From Demonstrations to Safe Deployment: Path-Consistent Safety Filtering for Diffusion Policies](https://doi.org/10.1109/icra57385.2026.11695773) | ICRA (2026) | SS0 | Switch/Fallback | Yes |
| **[78]+** | [SOTER: A Runtime Assurance Framework for Programming Safe Robotics Systems](https://doi.org/10.1109/dsn.2019.00027) | IEEE/IFIP DSN (2019) | SS0 | Switch/Fallback | Yes |
| **[88]+** | **ShieldRL**: [Safe Reinforcement Learning via Shielding](https://doi.org/10.1609/aaai.v32i1.11797) | AAAI (2018) | SS0 | Switch/Fallback | No |
| [89] | [DRONA: a framework for safe distributed mobile robotics](https://doi.org/10.1145/3055004.3055022) | ACM/IEEE ICCPS (2017) | -- | Switch/Fallback | No |
| **[90]+** | **SOTER-ROS**: [SOTER on ROS: A Run-Time Assurance Framework on the Robot Operating System](https://doi.org/10.1007/978-3-030-60508-7_10) | RV (2020) | SS0 | Switch/Fallback | No |
| [91] | **FormalSafetyNet**: [A Formal Safety Net for Waypoint-Following in Ground Robots](https://doi.org/10.1109/lra.2019.2923099) | IEEE RA-L (2019) | -- | Switch/Fallback | No |
| **[95]+** | **PerceptQRV**: [Perception-based Quantitative Runtime Verification for Learning-enabled Cyber-Physical Systems](https://doi.org/10.1145/3716550.3722031) | ACM/IEEE ICCPS (2025) | SS0 | Switch/Fallback | Yes |
| [179] | [Bridging the Gap Between Safety and Real-Time Performance in Receding-Horizon Trajectory Design for Mobile Robots (RTD)](https://doi.org/10.1177/0278364920943266) | IJRR (2020) | -- | Switch/Fallback | Yes |
| [181] | [Uncertainty-aware Latent Safety Filters for Avoiding Out-of-Distribution Failures (UNISafe)](https://openalex.org/W4414768962) | CoRL (2025) | -- | Switch/Fallback | Yes |
| [182] | **PAC-Bayes Failure Prediction**: [Failure Prediction with Statistical Guarantees for Vision-Based Robot Control](https://doi.org/10.15607/rss.2022.xviii.042) | RSS (2022) | -- | Switch/Fallback | Yes |
| **[187]+** | **Soteria-HSCC**: [Soteria: A Formal Digital-Twin-Enabled Framework for Safety-Assurance of Latency-Aware Cyber-Physical Systems](https://doi.org/10.1145/3716863.3718028) | HSCC (2025) | SS0 | Switch/Fallback | Yes |
| [216] | [AnySafe: Adapting Latent Safety Filters at Runtime via Safety Constraint Parameterization in the Latent Space](https://doi.org/10.1109/icra57385.2026.11696562) | ICRA (2026) | -- | Switch/Fallback | Yes |
| [217] | **PVR-LSF**: [Designing Latent Safety Filters using Pre-Trained Vision Models](https://doi.org/10.1109/icra57385.2026.11695923) | ICRA (2026) | -- | Switch/Fallback | No |
| [218] | [Gameplay Filters: Robust Zero-Shot Safety through Adversarial Imagination](https://openalex.org/W4396653718) | CoRL (2025) | -- | Switch/Fallback | Yes |
| **[219]+** | **Conformal Sparse Human Feedback**: [Learning Robot Safety From Sparse Human Feedback Using Conformal Prediction](https://arxiv.org/abs/2501.04823v2) | IEEE T-RO (2026) | SS2 | Switch/Fallback | Yes |
| [220] | **HJ-GP Safe Learning**: [A General Safety Framework for Learning-Based Control in Uncertain Robotic Systems](https://doi.org/10.1109/tac.2018.2876389) | IEEE TAC (2019) | -- | Switch/Fallback | Yes |
| [221] | [DeepReach: A Deep Learning Approach to High-Dimensional Reachability](https://openalex.org/W3095813648) | ICRA (2021) | -- | Switch/Fallback | No |
| [222] | [Reachable Sets for Safe, Real-Time Manipulator Trajectory Design (ARMTD)](https://doi.org/10.15607/rss.2020.xvi.100) | RSS (2020) | -- | Switch/Fallback | Yes |
| [223] | [Safe Planning for Articulated Robots Using Reachability-based Obstacle Avoidance With Spheres (SPARROWS)](https://doi.org/10.15607/rss.2024.xx.035) | RSS (2024) | -- | Switch/Fallback | No |
| [224] | [RAIL: Reachability-Aided Imitation Learning for Safe Policy Execution](https://doi.org/10.1109/icra55743.2025.11128656) | ICRA (2025) | -- | Switch/Fallback | Yes |
| [225] | **Fail-Safe Convex AV Verification**: [Fail-Safe Motion Planning for Online Verification of Autonomous Vehicles Using Convex Optimization](https://openalex.org/W3114470638) | IEEE T-RO (2021) | -- | Switch/Fallback | Yes |
| [226] | [Sim-to-Lab-to-Real: Safe Reinforcement Learning with Shielding and Generalization Guarantees](https://doi.org/10.1016/j.artint.2022.103811) | AIJ (2023) | -- | Switch/Fallback | Yes |
| [227] | **Model-Free Q-Safety Filter**: [Model-Free Safety Filter for Soft Robots: A Q-Learning Approach](https://doi.org/10.1109/icra55743.2025.11128125) | ICRA (2025) | -- | Switch/Fallback | Yes |
| [228] | **Safe POMDP Shielding**: [Safe POMDP Online Planning via Shielding](https://doi.org/10.1109/icra57147.2024.10610195) | ICRA (2024) | -- | Veto/Gate | No |
| **[229]+** | [Runtime Safety Assurance for Learning-enabled Control of Autonomous Driving Vehicles (Simplex-Drive)](https://doi.org/10.1109/icra46639.2022.9812177) | ICRA (2022) | SS0 | Switch/Fallback | No |
| **[230]+** | **Multi-BCBF Switching**: [A Learning-Based Framework for Safe Human-Robot Collaboration with Multiple Backup Control Barrier Functions](https://doi.org/10.1109/icra57147.2024.10611634) | ICRA (2024) | SS0 | Switch/Fallback | Yes |
| [231] | **ProbShield-CAV**: [Shields to Guarantee Probabilistic Safety in MDPs](https://doi.org/10.1007/978-3-032-32526-6_27) | CAV (2026) | -- | Switch/Fallback | No |
| [232] | **VerifiedSafetyNet-FM**: [Formally Verified Safety Net for Waypoint Navigation Neural Network Controllers](https://doi.org/10.1007/978-3-030-90870-6_7) | FM (2021) | -- | Switch/Fallback | No |
| [233] | **PredRV-Geofence**: [Predictive Runtime Monitoring for Linear Stochastic Systems and Applications to Geofence Enforcement for UAVs](https://doi.org/10.1007/978-3-030-32079-9_20) | RV (2019) | -- | Switch/Fallback | Yes |
| [234] | [PRESTO: predicting system-level disruptions through parametric model checking](https://doi.org/10.1145/3524844.3528059) | SEAMS (2022) | -- | Switch/Fallback | No |

## System-S2 (SS2): Proactive Behavioral Safety (55)

### SS2-A: Active Sensing

| Ref | Paper | Venue | Cross-Layer | Authority | Live HW |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **[79]+** | [Safety-Aware Perception for Autonomous Collision Avoidance in Dynamic Environments](https://doi.org/10.1109/lra.2023.3322345) | IEEE RA-L (2023) | SS1 | Modify/Filter | Yes |
| **[99]+** | **OccFree-VisualServo**: [Hierarchical Control for Occlusion-Free Visual Servoing of Robotic Manipulators](https://doi.org/10.1109/tcst.2026.3676819) | IEEE TCST (2026) | SS0, SS1 | Modify/Filter | Yes |
| **[237]+** | **Occlusion-Aware Game AP**: [Safe Occlusion-Aware Autonomous Driving via Game-Theoretic Active Perception](https://doi.org/10.15607/rss.2021.xvii.066) | RSS (2021) | SS1 | Modify/Filter | No |
| **[238]+** | [Visibility-Aware RRT* for Safety-Critical Navigation of Perception-Limited Robots in Unknown Environments](https://doi.org/10.1109/LRA.2025.3552295) | IEEE RA-L (2025) | SS1 | Modify/Filter | Yes |
| **[239]+** | [OA-MPC: Occlusion-Aware MPC for Guaranteed Safe Robot Navigation With Unseen Dynamic Obstacles](https://doi.org/10.1109/tcst.2024.3520462) | IEEE TCST (2024) | SS1 | Modify/Filter | Yes |
| **[240]+** | [ActSafe: Active Exploration with Safety Constraints for Reinforcement Learning](https://openalex.org/W4403565958) | ICLR (2025) | SS1 | Veto/Gate | No |
| **[241]+** | **Feature-Tracking Safety Filter**: [Enhancing Feature Tracking Reliability for Visual Navigation Using Real-Time Safety Filter](https://doi.org/10.1109/icra55743.2025.11128371) | ICRA (2025) | SS1 | Modify/Filter | Yes |
| **[242]+** | [Certifiably-Correct Mapping for Safe Navigation Despite Odometry Drift](https://openalex.org/W4414050724) | RSS (2025) | SS1 | Veto/Gate | Yes |

### SS2-B: Physical Recovery

| Ref | Paper | Venue | Cross-Layer | Authority | Live HW |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **[36]+** | [Real-Time Anomaly Detection and Reactive Planning with Large Language Models (AESOP)](https://doi.org/10.15607/rss.2024.xx.114) | RSS (2024) | SS0, SS1 | Switch/Fallback | Yes |
| **[76]+** | [Recovery RL: Safe Reinforcement Learning With Learned Recovery Zones](https://doi.org/10.1109/lra.2021.3070252) | IEEE RA-L (2021) | SS1 | Switch/Fallback | Yes |
| **[77]+** | [Rewind-IL: Online Failure Detection and State Respawning for Imitation Learning](https://arxiv.org/abs/2604.16683v2) | IEEE RA-L (2026) | SS0 | Switch/Fallback | Yes |
| **[80]+** | **Quadrotor FT-NMPC**: [Nonlinear MPC for Quadrotor Fault-Tolerant Control](https://openalex.org/W3204354220) | IEEE RA-L (2022) | SS1 | Switch/Fallback | Yes |
| [85] | **iRonCub FTC**: [Failure Detection and Fault Tolerant Control of a Jet-Powered Flying Humanoid Robot](https://doi.org/10.1109/icra48891.2023.10160615) | ICRA (2023) | -- | Switch/Fallback | No |
| **[86]+** | **Quad4Fault-MHE**: [Quadcopter Trajectory Tracking in the Presence of 4 Faulty Actuators: A Nonlinear MHE and MPC Approach](https://doi.org/10.1109/lcsys.2021.3137099) | IEEE L-CSS (2021) | SS1 | Adapt/Repair | No |
| **[87]+** | **SoftMuscle-FDR**: [Fault Detection and Response for Safe Control of Artificial Muscles in Soft Robots](https://doi.org/10.1109/lcsys.2025.3610637) | IEEE L-CSS (2025) | SS0 | Switch/Fallback | Yes |
| **[96]+** | [FLARE: A Failure-Aware Framework for Autonomous Correction and Recovery in Visual-Language Robotic Manipulation](https://doi.org/10.48550/arxiv.2608.26645) | CVPR (2026) | SS0 | Adapt/Repair | Yes |
| [112] | [CycleVLA: Proactive Self-Correcting Vision-Language-Action Models via Subtask Backtracking and Minimum Bayes Risk Decoding](https://arxiv.org/abs/2601.02295v2) | arXiv (2026) | -- | Adapt/Repair | Yes |
| **[113]+** | [ProbeAct: Probe-Guided Training-Free Failure Recovery in Vision-Language-Action Models](https://doi.org/10.48550/arxiv.2606.09740) | arXiv (2026) | SS0 | Modify/Filter | No |
| **[114]+** | [World-In-Loop: Online Correction via Event-Triggered World Models for Robust VLA Policies](https://doi.org/10.1007/978-3-032-37083-9_37) | ECCV (2026) | SS1 | Adapt/Repair | Yes |
| **[117]+** | **Handover-Recovery**: [Failure Recovery in Robot–Human Object Handover](https://doi.org/10.1109/tro.2018.2819198) | IEEE T-RO (2018) | SS0 | Adapt/Repair | Yes |
| **[243]+** | [Real-Time Out-of-Distribution Failure Prevention via Multi-Modal Reasoning (FORTRESS)](https://openalex.org/W4415201057) | CoRL (2025) | SS1 | Switch/Fallback | Yes |
| [244] | [PROOF: Perceptive Robustness via Out-of-Distribution Fallback for Legged Locomotion](https://arxiv.org/abs/2611.18305 / CoRL 2026) | CoRL (2026) | -- | Switch/Fallback | Yes |
| **[245]+** | [MROS: A framework for robot self-adaptation](https://doi.org/10.1109/icse-companion58688.2023.00044) | ICSE (2023) | SS0 | Adapt/Repair | No |
| **[246]+** | **GracefulDegrad-SEAMS**: [Integrating Graceful Degradation and Recovery through Requirement-driven Adaptation](https://doi.org/10.1145/3643915.3644090) | SEAMS (2024) | SS0 | Adapt/Repair | No |
| **[247]+** | [DEPLOY-RL: Active Boundary Discovery and Conservative Certification for Deployable Reinforcement Learning in Safety-Critical Continuous Processes](https://doi.org/10.24963/ijcai.2026/718) | IJCAI (2026) | SS0 | Veto/Gate | No |
| **[248]+** | [SafeMimic: Towards Safe and Autonomous Human-to-Robot Imitation for Mobile Manipulation](https://openalex.org/W4414050935) | RSS (2025) | SS1 | Switch/Fallback | Yes |
| **[249]+** | [Failure-Aware RL: Reliable Offline-to-Online Reinforcement Learning with Self-Recovery for Real-World Manipulation (FARL)](https://arxiv.org/abs/2601.07821v1（2026.01 首发）) | ICRA (2026) | SS1 | Switch/Fallback | Yes |
| [250] | [RecoveryChaining: Learning Local Recovery Policies for Robust Manipulation](https://doi.org/10.1109/iros60139.2025.11245856) | IROS (2025) | -- | Switch/Fallback | Yes |
| [251] | **Introspective VMC**: [Introspective Visuomotor Control: Exploiting Uncertainty in Deep Visuomotor Control for Failure Recovery](https://doi.org/10.1109/icra48506.2021.9561749) | ICRA (2021) | -- | Adapt/Repair | No |
| **[252]+** | **B2FF**: [Back to the Familiar Future: Failure Recovery for VLA Policies via Pre-Imagined Milestone Selection](https://doi.org/10.48550/arxiv.2606.09258) | arXiv (2026) | SS1 | Adapt/Repair | No |
| [253] | [RACER: Rich Language-Guided Failure Recovery Policies for Imitation Learning](https://doi.org/10.1109/icra55743.2025.11127799) | ICRA (2025) | -- | Adapt/Repair | Yes |
| **[254]+** | **Compliance-Enabled Recovery**: [Robust and Resilient Soft Robotic Object Insertion with Compliance-Enabled Contact Formation and Failure Recovery](https://doi.org/10.1109/icra57385.2026.11697325) | ICRA (2026) | SS1 | Adapt/Repair | Yes |
| [255] | **Dream2Fix**: [Learning Actionable Manipulation Recovery via Counterfactual Failure Synthesis](https://arxiv.org/abs/2603.13528v1) | arXiv (2026) | -- | Adapt/Repair | Yes |
| **[256]+** | **FDEC**: [Failure Detection With Zero-Shot Error Correction in Robotic Manipulation](https://doi.org/10.1109/lra.2026.3678124) | IEEE RA-L (2026) | SS1 | Adapt/Repair | Yes |
| **[257]+** | [ReCoVLA: VLM-Guided Reward Compilation for Failure Recovery in Vision-Language-Action Policies](https://doi.org/10.48550/arxiv.2606.09630) | arXiv (2026) | SS0 | Adapt/Repair | Yes |

### SS2-C: Replanning & Handover

| Ref | Paper | Venue | Cross-Layer | Authority | Live HW |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **[37]+** | [From Reaction to Anticipation: Proactive Failure Recovery through Agentic Task Graph for Robotic Manipulation (AgentChord)](https://doi.org/10.15607/rss.2026.xxii.180) | RSS (2026) | SS0 | Switch/Fallback | Yes |
| [55] | [REFLECT: Summarizing Robot Experiences for Failure Explanation and Correction](https://openalex.org/W4382603221) | CoRL (2023) | -- | Adapt/Repair | Yes |
| **[74]+** | [Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners (KnowNo)](https://openalex.org/W4383472635) | CoRL (2023) | SS0 | Escalate | Yes |
| **[97]+** | **VLM-VLA-Diag**: [Can VLMs Diagnose and Recover from VLA Manipulation Faults?](https://openalex.org/W7238643292) | ICML (2026) | SS0 | Adapt/Repair | Yes |
| **[235]+** | [Recova: Agent-Guided Failure Recovery for Autonomous Robotic Manipulation](https://arxiv.org/abs/2610.01178v1（ICLR 2027 在审）) | arXiv (2026) | SS0 | Adapt/Repair | Yes |
| **[236]+** | [Recover: A Neuro-Symbolic Framework for Failure Detection and Recovery](https://doi.org/10.1109/iros58592.2024.10801853) | IROS (2024) | SS0 | Adapt/Repair | No |
| **[258]+** | [AHA: A Vision-Language-Model for Detecting and Reasoning Over Failures in Robotic Manipulation](https://openalex.org/W4403819024) | ICLR (2025) | SS0 | Observe/Alert | No |
| [259] | **HRC Failure Anticipation**: [Improved Task Planning through Failure Anticipation in Human-Robot Collaboration](https://doi.org/10.1109/icra46639.2022.9812236) | ICRA (2022) | -- | Adapt/Repair | No |
| **[260]+** | **VLM-PromptRecov**: [Robot Failure Recovery Using Vision-Language Models With Optimized Prompts](https://doi.org/10.23919/acc63710.2025.11107751) | ACC (2025) | SS0 | Adapt/Repair | Yes |
| [261] | [Recover, Discover, Plan: Learning Skills and Concepts from Robot Failures (ReSYNC)](https://arxiv.org/abs/2606.18328 / CoRL 2026) | CoRL (2026) | -- | Adapt/Repair | Yes |
| **[262]+** | [OnFly: Onboard Zero-Shot Aerial Vision-Language Navigation toward Safety and Efficiency](https://arxiv.org/abs/2603.10682v1) | IROS (2026) | SS1 | Adapt/Repair | Yes |
| **[263]+** | [FIXDRIVE: Automatically Repairing Autonomous Vehicle Driving Behaviour for $0.08 per Violation](https://doi.org/10.1109/icse55347.2025.00216) | ICSE (2025) | SS0 | Adapt/Repair | No |
| **[264]+** | [MAPER: Extending MAPE-K with LLM-Based Reasoning to Manage Unanticipated Situations in Self-Adaptive Systems](https://doi.org/10.1145/3788550.3794886) | SEAMS (2026) | SS0 | Adapt/Repair | No |
| **[265]+** | [Introspective Planning: Aligning Robots' Uncertainty with Inherent Task Ambiguity (IntroPlan)](https://doi.org/10.52202/079017-2299) | NeurIPS (2024) | SS0 | Escalate | No |
| [266] | [ThriftyDAgger: Budget-Aware Novelty and Risk Gating for Interactive Imitation Learning](https://openalex.org/W3200105264) | CoRL (2022) | -- | Escalate | Yes |
| **[267]+** | [Fleet-DAgger: Interactive Robot Fleet Learning with Scalable Human Supervision](https://openalex.org/W4283742149) | CoRL (2023) | SS1 | Escalate | Yes |
| [268] | [Robot Learning on the Job: Human-in-the-Loop Autonomy and Learning During Deployment (SIRIUS)](https://openalex.org/W4385431139) | RSS (2023) | -- | Escalate | Yes |
| [269] | [Human-in-the-Loop Task and Motion Planning for Imitation Learning (HITL-TAMP)](https://openalex.org/W4387947630) | CoRL (2023) | -- | Escalate | Yes |
| **[270]+** | [ARMADA: Autonomous Online Failure Detection and Human Shared Control Empower Scalable Real-World Deployment and Adaptation](https://doi.org/10.1109/lra.2026.3709635) | IEEE RA-L (2026) | SS0 | Escalate | Yes |
| **[271]+** | [Compliant Residual DAgger: Improving Real-World Contact-Rich Manipulation with Human Corrections (CR-DAgger)](https://openalex.org/W4415202784) | NeurIPS (2025) | SS1 | Modify/Filter | Yes |

## Safety Benchmarks and Physical Red-Teaming (15)

### B-A: Safe RL, Physical Damage, and Recovery

| Ref | Paper | Venue | Cross-Layer | Authority | Live HW |
| :--- | :--- | :--- | :--- | :--- | :---: |
| [12] | [OopsieVerse: A Safety Benchmark with Damage-Aware Simulation for Robot Manipulation](https://openalex.org/W7166864365) | RSS (2026) | -- | Observe/Alert | Yes |
| **[104]+** | [LIBERO-RECOVER: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models](https://doi.org/10.48550/arxiv.2609.05178) | arXiv (2026) | SS2 | Observe/Alert | No |
| [272] | **Safety-Gymnasium**: [Safety Gymnasium: A Unified Safe Reinforcement Learning Benchmark](https://openalex.org/W7133205794) | NeurIPS (2023) | -- | Observe/Alert | No |

### B-B: Task and Instruction Safety

| Ref | Paper | Venue | Cross-Layer | Authority | Live HW |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **[58]+** | [BadRobot: Jailbreaking Embodied LLM Agents in the Physical World](https://openalex.org/W4401202648) | ICLR (2025) | SS0 | Observe/Alert | Yes |
| **[59]+** | [AGENTSAFE: Benchmarking the Safety of Embodied Agents on Hazardous Instructions](https://openalex.org/W4415312652) | CVPR (2026) | SS0 | Observe/Alert | No |
| [63] | [IS-Bench: Evaluating Interactive Safety of VLM-Driven Embodied Agents in Daily Household Tasks](https://openalex.org/W7138977141) | AAAI (2026) | -- | Observe/Alert | No |
| **[100]+** | [Generating Robot Constitutions & Benchmarks for Semantic Safety (ASIMOV)](https://openalex.org/W4414578652) | CoRL (2025) | SS0 | Observe/Alert | No |
| [273] | [SafeAgentBench: A Benchmark for Safe Task Planning of Embodied LLM Agents](https://arxiv.org/abs/2412.13178v5（2025 年更新版，无正式顶会版）) | arXiv (2025) | -- | Observe/Alert | No |
| [274] | **SAFEL / EMBODYGUARD**: [Subtle Risks, Critical Failures: A Framework for Diagnosing Physical Safety of LLMs for Embodied Decision Making (SAFEL)](https://doi.org/10.18653/v1/2025.emnlp-main.1305) | EMNLP (2025) | -- | Observe/Alert | No |
| [275] | **DESPITE**: [Using Large Language Models for Embodied Planning Introduces Systematic Safety Risks](https://arxiv.org/abs/2604.18463v2) | arXiv (2026) | -- | Observe/Alert | No |

### B-C: Execution and Red-Teaming Safety

| Ref | Paper | Venue | Cross-Layer | Authority | Live HW |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **[13]+** | [SafeVLA-Bench: A Benchmark for the Success-Safety Gap in Vision-Language-Action Models](https://arxiv.org/abs/2606.00773v3（无正式顶会版）) | arXiv (2026) | SS0 | Observe/Alert | Yes |
| **[101]+** | [RedVLA: Physical Red Teaming for Vision-Language-Action Models](https://openalex.org/W7156368258) | NeurIPS (2026) | SS0 | Observe/Alert | Yes |
| **[102]+** | [SafeManip: A Property-Driven Benchmark for Temporal Safety Evaluation in Robotic Manipulation](https://arxiv.org/abs/2605.12386v3) | arXiv (2026) | SS0 | Observe/Alert | No |
| **[103]+** | [ForesightSafety-VLA: A Unified Diagnostic Safety Benchmark for Vision-Language-Action Models](https://doi.org/10.1109/iros61738.2026.11777623) | IROS (2026) | SS0, SS1 | Observe/Alert | No |
| [276] | [LIBERO-Safety: A Comprehensive Benchmark for Physical and Semantic Safety in Vision-Language-Action Models](https://openalex.org/W7165682249) | ECCV (2026) | -- | Observe/Alert | No |

---

## Additional 276 Qualified Studies (EC9 Homogeneous Control Variants)

In addition to the 217 deep-analysis studies indexed above, **276 full-text-verified homogeneous geometric/classical-control variants** (162 SS0, 99 SS1, 15 SS2) are retained in all global quantitative statistics (`N = 493` total qualified studies; 478 methodology studies and 15 benchmarks). Their complete bibliographic records and coding are archived in [`data/ec9_corpus_276.csv`](data/ec9_corpus_276.csv) and [`data/corpus_493.json`](data/corpus_493.json).
