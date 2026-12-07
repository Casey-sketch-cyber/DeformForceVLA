# 文献检索与核验记录（Search Log）

> 检索日期：2026-12-06。本文件完整记录本次调研执行的所有数据库/API 检索式、命中数、代表性命中结果与用途说明，供 `questions.md` 与 `reviewer-analysis.md` 按 `SL-xx` 编号溯源核查。凡报告“未找到”的结论均在此留存明确检索式与命中数。

## 一、检索总览表

| 编号 | 日期 | 数据库 / 渠道 | 命中数 | 检索目标与说明 |
| --- | --- | --- | --- | --- |
| `SL-01` | 2026-12-06 | arXiv API | 14 | Q1 核心交叉检索：VLA + 力/触觉 + 可变形/弹性/柔性 |
| `SL-02` | 2026-12-06 | arXiv API | 40 | Q1 核心交叉检索：VLA + 显式形变/弱刚性构件 |
| `SL-03` | 2026-12-06 | arXiv API | 11 | Q6/脉络一：SmolVLA 接入力/触觉/接触扩展 |
| `SL-04` | 2026-12-06 | arXiv API | 0 | Q5/脉络五：SOFA 用于模仿学习/VLA 策略 |
| `SL-05` | 2026-12-06 | arXiv API | 406 | 脉络二：力/触觉 VLA 代表作精确检索 |
| `SL-06` | 2026-12-06 | arXiv API | 95 | 脉络二：2025年下半年至2026年12月所有力/触觉/接触VLA预印本全覆盖检索 |
| `SL-07` | 2026-12-06 | arXiv API | 17 | Q7/脉络二：力历史作为模仿学习/VLA输入 |
| `SL-08` | 2026-12-06 | arXiv API | 6 | 脉络二/Q8：力觉/触觉在模仿学习中失效、过拟合或模态忽略的实证研究 |
| `SL-09` | 2026-12-06 | arXiv API | 121 | 脉络三：可变形/柔性构件接触装配（arXiv） |
| `SL-10` | 2026-12-06 | OpenAlex API | 184 | 脉络三：航空制造/薄壁钣金弱刚性构件装配变形预测与控制（OpenAlex 高引） |
| `SL-11` | 2026-12-06 | OpenAlex API | 716 | 脉络三：2023-2026 柔性/弱刚性构件装配与控制（OpenAlex） |
| `SL-12` | 2026-12-06 | OpenAlex API | 146 | 脉络三：工业/航空蒙皮壁板装配变形控制经典与近期工作（T-ASE/RCIM/JMS/CIRP） |
| `SL-13` | 2026-12-06 | arXiv API | 13 | 脉络四：视觉+力/触觉融合形变状态估计 |
| `SL-14` | 2026-12-06 | arXiv API | 62 | 脉络四：Cosserat 杆与弹性梁力学模型结合力矩估计形状 |
| `SL-15` | 2026-12-06 | arXiv API | 9 | 脉络四：基于 FEM 与模型降阶（POD/模态坐标）的在线形变估计 |
| `SL-16` | 2026-12-06 | arXiv API | 14 | 脉络一：主流 VLA 模型精确检索 |
| `SL-17` | 2026-12-06 | arXiv API | 1973 | 脉络一：2025-2026 小型 VLA 与接触丰富任务失败分析工作 |
| `SL-18` | 2026-12-06 | arXiv API | 328 | 脉络五：可变形体仿真器与学习型仿真代表作 |
| `SL-19` | 2026-12-06 | arXiv API | 13 | 脉络五：2023-2026 弹性/可变形体操作 sim-to-real 论文 |
| `SL-20` | 2026-12-06 | OpenAlex API | 111 | 脉络五/Q5：SOFA 在机器人学习与可变形操作中的顶会使用情况 |
| `SL-21` | 2026-12-06 | arXiv API | 8 | 脉络六：显式3D/状态/世界模型中间表征 VLA 代表作 |
| `SL-22` | 2026-12-06 | arXiv API | 125 | 脉络六：显式物理状态中间表征/特权信息/辅助监督在策略中的正反效果 |
| `SL-23` | 2026-12-06 | arXiv API | 39 | 脉络七：学习型阻抗/导纳/柔顺控制与接触装配 |
| `SL-24` | 2026-12-06 | arXiv API | 6 | 脉络四/Q7：利用接触力历史（而非单帧）估计形变或刚度状态 |
| `SL-25` | 2026-12-06 | arXiv API | 114 | Q8：力/触觉策略中安慰剂对照（置零/均值/打乱时序/模态dropout）先例检索 |
| `SL-26` | 2026-12-06 | arXiv API | 6 | Q5/脉络五：扩大检索 SOFA/SofaGym/SofaEnv 在机器人学习中的论文 |
| `SL-27` | 2026-12-06 | Crossref API | 18 | 脉络三：IEEE T-ASE 弱刚性/薄壁件装配变形控制 |
| `SL-28` | 2026-12-06 | Crossref API | 108 | 脉络三：RCIM 弱刚性薄壁件/航空蒙皮机器人装配 |
| `SL-29` | 2026-12-06 | Crossref API | 497 | 脉络三：JMS 航空壁板/弱刚性件装配变形预测与控制 |
| `SL-30` | 2026-12-06 | Crossref API | 694 | 脉络三：CIRP Annals 柔性/弱刚性构件装配与变形控制 |
| `SL-31` | 2026-12-06 | arXiv API | 31 | 脉络三：机器人领域弹性/柔性构件插装与装配（cs.RO） |
| `SL-32` | 2026-12-06 | arXiv API | 1 | 脉络三：双臂搬运与操作大型柔性薄板/梁/壁板 |
| `SL-33` | 2026-12-06 | arXiv API | 15 | 脉络四：VIRDO/VIRDO++/PhysTwin 及视触觉形变估计代表作 |
| `SL-34` | 2026-12-06 | Crossref API | 1475305 | 脉络四：Cosserat 杆与末端力矩形状估计（Crossref） |
| `SL-35` | 2026-12-06 | arXiv API | 1456 | 脉络二：线索论文精确 arXiv 核实检索 |
| `SL-36` | 2026-12-06 | arXiv API | 254 | 脉络一：奠基与主流 VLA/Diffusion/Flow 策略精确核实 |
| `SL-37` | 2026-12-06 | arXiv API | 57 | 脉络七：学习型柔顺/阻抗/导纳控制与接触装配 |
| `SL-CIT-VIRDO` | 2026-12-06 | OpenAlex API | 47 | Q4 前向引文检索：VIRDO 后续接入策略学习/控制的工作 |
| `SL-CIT-VIRDO++` | 2026-12-06 | OpenAlex API | 24 | Q4 前向引文检索：VIRDO++ 后续接入策略学习/控制的工作 |
| `SL-26B` | 2026-12-06 | OpenAlex API | 109 | Q5/脉络五：OpenAlex 检索 SOFA + 模仿学习/策略学习 |
| `SL-38` | 2026-12-06 | 官方会议网站（直接 HTTP 访问核验） | 7 | Q10：核验 7 个目标顶会官方下一次截稿日期（仅 RSS 2027 已公布且 Stage 1 刚于 2026-12-04 截止；其余 6 会官方未公布，并同时核查往年官方日期页） |
| `SL-39` | 2026-12-06 | OpenAlex API + Web Search（Crossref DOI 补充摘要核验） | 32 | 脉络三/四/五/七：零编造元数据核实（23/32 获 OpenAlex 原始摘要，付费墙全文受限者全部如实标为“仅摘要”且数字标“未核实”） |
| `SL-40` | 2026-12-06 | GitHub 官方仓库直连核验（HEAD / Raw 源码核读） | 7 | Q2/Q6/脉络一/五：核实 SmolVLA 源码状态输入实现与核心开源仓库 HTTP 200 可达性 |

---

## 二、逐条详细检索记录

### SL-01
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`all:"vision-language-action" AND (all:force OR all:tactile) AND (all:deformable OR all:elastic OR all:flexible OR all:compliant)`
- **命中数**：14
- **目的与摘要**：Q1 核心交叉检索：VLA + 力/触觉 + 可变形/弹性/柔性
- **代表性命中 / 核验样本**：
  - 2611.31577 (2026-11-23): FabricBench: A Standardized Policy Benchmark for Bimanual Fabric Manipulation with a Contact-Driven Deformable Simulator
  - 2611.26744 (2026-11-19): FORTH: Grounding Tactile VLA Execution via Forward-Only Proxy-Control Pairing
  - 2611.26405 (2026-11-19): TacInno: Teaching Vision-Language-Action Models the Contact Dynamics Beyond Vision and Action
  - 2611.23963 (2026-11-18): CoRA-VTLA: Contact-Guided Attention and Queryable Response Memory for Tactile Post-Training
  - 2610.04391 (2026-10-03): AgenticTactileVLA: Contact-Guided Execution-Time Supervision for Generalizable Dexterous Manipulation without VLA Retraining
  - 2610.02802 (2026-10-02): ManiPhysicsBench: Physics-Based Assessment of Object Preservation in VLA Manipulation

### SL-02
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(ti:VLA OR abs:"vision-language-action") AND (abs:deformation OR abs:"elastic deformation" OR abs:"thin-walled" OR abs:"flexible beam" OR abs:"sheet metal")`
- **命中数**：40
- **目的与摘要**：Q1 核心交叉检索：VLA + 显式形变/弱刚性构件
- **代表性命中 / 核验样本**：
  - 2611.31577 (2026-11-23): FabricBench: A Standardized Policy Benchmark for Bimanual Fabric Manipulation with a Contact-Driven Deformable Simulator
  - 2611.26744 (2026-11-19): FORTH: Grounding Tactile VLA Execution via Forward-Only Proxy-Control Pairing
  - 2611.26405 (2026-11-19): TacInno: Teaching Vision-Language-Action Models the Contact Dynamics Beyond Vision and Action
  - 2611.23963 (2026-11-18): CoRA-VTLA: Contact-Guided Attention and Queryable Response Memory for Tactile Post-Training
  - 2611.11697 (2026-11-08): SurgTAP-3D: A Large-Scale Cross-Surgery Video Dataset with Contact-Aware 3D Motion Tracking
  - 2611.01190 (2026-10-31): ClothDojo: Learned Data Generation and Benchmarking for Bimanual Garment Flattening and Folding

### SL-03
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`all:"SmolVLA" AND (all:force OR all:tactile OR all:contact OR all:deformable)`
- **命中数**：11
- **目的与摘要**：Q6/脉络一：SmolVLA 接入力/触觉/接触扩展
- **代表性命中 / 核验样本**：
  - 2612.06252 (2026-12-03): Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates
  - 2611.39287 (2026-11-29): VeloLoop: Mixture-of-Loops Observation Encoders for Flow-Matching Manipulation Policies
  - 2611.31129 (2026-11-23): FATCAT: Fault Injection Attacks Targeting Chip-level Alignment
  - 2611.12113 (2026-11-09): Motion Belief Action: From a Visual Scene Map to Physical Decisions
  - 2610.08425 (2026-10-06): MIM-VLA: Learning Physical Interaction Representations from Gripper Motor Feedback
  - 2610.04536 (2026-10-03): WasserMan: Benchmark for Underwater Manipulation Policy Learning

### SL-04
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"SOFA" OR all:"SofaGym" OR all:"SofaPython3") AND (all:"imitation learning" OR all:"vision-language-action" OR all:"diffusion policy" OR all:"behavior cloning") AND all:deformable`
- **命中数**：0
- **目的与摘要**：Q5/脉络五：SOFA 用于模仿学习/VLA 策略
- **代表性命中 / 核验样本**：无（0 命中）

### SL-05
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(ti:ForceVLA OR ti:TacVLA OR ti:VTLA OR ti:Tactile-VLA OR ti:OmniVTLA OR ti:ForceDelta OR ti:ForceRFT OR ti:HapticVLA OR ti:Opt2VLA OR ti:TaF-VLA OR ti:CC-VLA OR ti:CRAFT OR ti:VLA-Touch)`
- **命中数**：406
- **目的与摘要**：脉络二：力/触觉 VLA 代表作精确检索
- **代表性命中 / 核验样本**：
  - 2612.05625 (2026-12-03): Act with Sight, Verify by Touch: Adapting VLAs to Object Insertion via Tactile Memory Retrieval
  - 2611.39730 (2026-11-29): CRAFTS: Candidate-Ranking Agent with Feedback-Refined Transferable Skills
  - 2611.35475 (2026-11-26): EmbroMaster: Controllable Multi-Stitch Embroidery Synthesis with Craft-Aware Planning
  - 2611.28752 (2026-11-21): VTLA-RL: Learning Visuotactile Policies for Load-Adaptive Grasping
  - 2611.27135 (2026-11-20): Crafting the Difference, Grounding the Evidence: Discriminative Concept Learning for Zero-Shot Skeleton Action Recognition
  - 2611.26912 (2026-11-19): Self-Evolving Beyond Human-Crafted Experience for EDA Scripting

### SL-06
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(ti:VLA OR abs:"vision-language-action") AND (ti:force OR ti:tactile OR ti:contact OR ti:compliance OR ti:haptic) AND submittedDate:[202507010000 TO 202612062359]`
- **命中数**：95
- **目的与摘要**：脉络二：2025年下半年至2026年12月所有力/触觉/接触VLA预印本全覆盖检索
- **代表性命中 / 核验样本**：
  - 2612.05666 (2026-12-03): Thor2: Force-Aware Humanoid Whole-Body Control from Aligned Motion-Force Priors
  - 2612.05635 (2026-12-03): Imitation Policies Fail Between Contacts: From Target Capability to Data Requirements
  - 2612.05625 (2026-12-03): Act with Sight, Verify by Touch: Adapting VLAs to Object Insertion via Tactile Memory Retrieval
  - 2611.38170 (2026-11-27): RT$^2$C: Closing the Tactile Feedback Loop in Real-Time Chunking for Dexterous Manipulation
  - 2611.37034 (2026-11-27): MXI-ReTac: When to Intervene and How to Correct in Contact-Rich Visuotactile Manipulation
  - 2611.36786 (2026-11-27): How Force Enters Matters: FiLM Conditioning for Behavior-Cloned VLA Policies

### SL-07
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"force history" OR all:"tactile history" OR all:"force-torque history") AND (all:"imitation learning" OR all:"diffusion policy" OR all:"VLA" OR all:"manipulation")`
- **命中数**：17
- **目的与摘要**：Q7/脉络二：力历史作为模仿学习/VLA输入
- **代表性命中 / 核验样本**：
  - 2612.03218 (2026-12-02): Learning Cross-Semantic Force Residuals for Whole-Body Humanoid Manipulation
  - 2612.00827 (2026-12-01): M-TaSA: Two-Phased Deep Predictive Learning of Multi-Fingertip Tactile Sensory Attenuation for In-Hand Grasp and Manipulation
  - 2611.37034 (2026-11-27): MXI-ReTac: When to Intervene and How to Correct in Contact-Rich Visuotactile Manipulation
  - 2611.18976 (2026-11-13): TMA: Sim-to-Real Forceful Humanoid Manipulation via Tactile-Driven Motor Adaptation
  - 2610.39314 (2026-10-29): Language-Grounded Force/Torque Pretraining for Extrinsic Contact Perception
  - 2610.35563 (2026-10-26): High-resolution tactile observation makes hidden racket-control mechanisms learnable

### SL-08
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"force" OR all:"tactile") AND (all:"modality collapse" OR all:"overfit" OR all:"overfitting" OR all:"shortcut" OR all:"hurts" OR all:"negative") AND (all:"imitation learning" OR all:"visuomotor" OR all:"VLA")`
- **命中数**：6
- **目的与摘要**：脉络二/Q8：力觉/触觉在模仿学习中失效、过拟合或模态忽略的实证研究
- **代表性命中 / 核验样本**：
  - 2610.14854 (2026-10-10): DEFT-VLA: Stage-Localized Force Specialization for Contact-Rich Robotic Manipulation
  - 2607.03387 (2026-07-03): Feeling the Unexpected: ResTacVLA for Contact-Rich Manipulation via Residual Tactile Representation
  - 2606.00515 (2026-05-30): PaCo-VLA: Passivity-Shielded Compliance Prior for Contact-Rich Vision-Language-Action Manipulation
  - 2604.01723 (2026-04-02): Causal Scene Narration: Inference-Time Text Restructuring for Vision-Language-Action Driving
  - 2508.14441 (2025-08-20): FBI: Learning Dexterous In-hand Manipulation with Dynamic Visuotactile Shortcut Policy
  - 2501.10356 (2025-01-17): DexForce: Extracting Force-informed Actions from Kinesthetic Demonstrations for Dexterous Manipulation

### SL-09
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"deformable" OR all:"flexible" OR all:"compliant" OR all:"thin-walled" OR all:"sheet metal") AND (all:"assembly" OR all:"insertion" OR all:"peg-in-hole" OR all:"mating") AND (all:robot OR all:robotic) AND (all:force OR all:tactile)`
- **命中数**：121
- **目的与摘要**：脉络三：可变形/柔性构件接触装配（arXiv）
- **代表性命中 / 核验样本**：
  - 2611.29377 (2026-11-22): Contact Harness: Enabling VLM Agents to Perform Contact-Rich Manipulation
  - 2611.23575 (2026-11-17): LuxTac: A Flexible, Scalable, and Open-Source Optical Taxel Array with Distributed Three-Axis Force Sensing for Tactile Robot Learning
  - 2611.12383 (2026-11-09): PCTac: Mechanochromic Photonic-Crystal Tactile Sensor for Dexterous Manipulation
  - 2610.38513 (2026-10-28): Force-Driven Hook Disassembly via Constraint-Aware Object-Centric Reinforcement Learning
  - 2610.31472 (2026-10-22): VecTile: A Low-Cost Flexible Tactile Array for 3-DoF Force Sensing
  - 2610.24209 (2026-10-16): CROPS: Cosserat-Rod-Based Co-Design of Soft Slender Programmable Material Systems for Biomedical Applications

### SL-10
- **日期**：2026-12-06
- **数据库 / 网站**：OpenAlex API
- **检索式 / 核验对象**：`thin-walled sheet metal aircraft skin compliant assembly deformation robot | filter=publication_year:>2017`
- **命中数**：184
- **目的与摘要**：脉络三：航空制造/薄壁钣金弱刚性构件装配变形预测与控制（OpenAlex 高引）
- **代表性命中 / 核验样本**：
  - 2019 [Polymers] (cit=2047): Fiber-Reinforced Polymer Composites: Manufacturing, Properties, and Applications
  - 2021 [Nature Reviews Materials] (cit=1037): Soft actuators for real-world applications
  - 2021 [Materials Science and Engineering R Reports] (cit=795): Additive manufacturing of structural materials
  - 2021 [Progress in Materials Science] (cit=712): Properties and applications of additively manufactured metallic cellular materials: A review
  - 2021 [Sensors] (cit=578): A Survey on AI-Driven Digital Twins in Industry 4.0: Smart Manufacturing and Advanced Robotics
  - 2021 [Polymers] (cit=522): Polydimethylsiloxane Composites Characterization and Its Applications: A Review

### SL-11
- **日期**：2026-12-06
- **数据库 / 网站**：OpenAlex API
- **检索式 / 核验对象**：`deformable flexible assembly robot force control thin-walled beam panel | filter=publication_year:>2022`
- **命中数**：716
- **目的与摘要**：脉络三：2023-2026 柔性/弱刚性构件装配与控制（OpenAlex）
- **代表性命中 / 核验样本**：
  - 2023 [Sensors] (cit=722): The Emergence of AI-Based Wearable Sensors for Digital Health Technology: A Review
  - 2023 [Sensors] (cit=651): A Systematic Review of Advanced Sensor Technologies for Non-Destructive Testing and Structural Health Monitoring
  - 2023 [Advanced Functional Materials] (cit=511): A Roadmap Review of Thermally Conductive Polymer Composites: Critical Factors, Progress, and Prospects
  - 2023 [International Journal of Mechanical Sciences] (cit=485): Additively manufactured materials and structures: A state-of-the-art review on their mechanical characteristics and energy absorption
  - 2023 [Discover Artificial Intelligence] (cit=479): A comprehensive literature review of the applications of AI techniques through the lifecycle of industrial equipment
  - 2023 [Advanced Functional Materials] (cit=476): Two‐Photon Polymerization Lithography for Optics and Photonics: Fundamentals, Materials, Technologies, and Applications

### SL-12
- **日期**：2026-12-06
- **数据库 / 网站**：OpenAlex API
- **检索式 / 核验对象**：`compliant assembly aircraft fuselage skin panel deformation prediction control | filter=publication_year:>2015`
- **命中数**：146
- **目的与摘要**：脉络三：工业/航空蒙皮壁板装配变形控制经典与近期工作（T-ASE/RCIM/JMS/CIRP）
- **代表性命中 / 核验样本**：
  - 2023 [International Journal of Mechanical Sciences] (cit=485): Additively manufactured materials and structures: A state-of-the-art review on their mechanical characteristics and energy absorption
  - 2016 [Soft Robotics] (cit=294): Digital Morphing Wing: Active Wing Shaping Concept Using Composite Lattice-Based Cellular Structures
  - 2021 [Progress in Aerospace Sciences] (cit=236): Recent developments in the aeroelasticity of morphing aircraft
  - 2021 [Chinese Journal of Aeronautics] (cit=235): High precision and efficiency robotic milling of complex parts: Challenges, approaches and trends
  - 2024 [Discover Civil Engineering] (cit=148): Advancements and applications of lightweight structures: a comprehensive review
  - 2019 [Topics in mining, metallurgy and materials engineering] (cit=111): Aerospace Alloys

### SL-13
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"deformation estimation" OR all:"shape estimation" OR all:"shape sensing" OR all:"deformation field") AND (all:"force" OR all:"tactile") AND (all:"vision" OR all:"RGB" OR all:"point cloud") AND all:robot`
- **命中数**：13
- **目的与摘要**：脉络四：视觉+力/触觉融合形变状态估计
- **代表性命中 / 核验样本**：
  - 2611.22990 (2026-11-17): Physics-Informed Tactile-based Shape Estimation of Deformable Linear Objects
  - 2611.15650 (2026-11-11): Single-View RGB-D Force--Deformation Estimation for Robotic Manipulation of Elasto-Plastic Materials
  - 2602.19850 (2026-02-23): TactiVerse: Generalizing Multi-Point Tactile Sensing in Soft Robotics Using Single-Point Data
  - 2601.14837 (2026-01-21): Modular magnetic soft robotic catheter enables visualized intervention in the pancreatobiliary tree
  - 2510.13595 (2025-10-15): Active Tactile Exploration for Rigid Body Pose and Shape Estimation
  - 2508.08685 (2025-08-12): PADReg: Physics-Aware Deformable Registration Guided by Contact Force for Ultrasound Sequences

### SL-14
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"Cosserat" OR all:"Kirchhoff" OR all:"Euler-Bernoulli") AND (all:"force" OR all:"wrench") AND (all:"shape estimation" OR all:"deformation" OR all:"robotic manipulation")`
- **命中数**：62
- **目的与摘要**：脉络四：Cosserat 杆与弹性梁力学模型结合力矩估计形状
- **代表性命中 / 核验样本**：
  - 2611.27282 (2026-11-20): HermiteTwin: Bicubic Hermite Shell Digital Twins for Contact-Rich Deformable Manipulation
  - 2611.24008 (2026-11-18): Modelling the human-exoskeleton interaction interface - Benchmarking MuJoCo's deformable model
  - 2610.24209 (2026-10-16): CROPS: Cosserat-Rod-Based Co-Design of Soft Slender Programmable Material Systems for Biomedical Applications
  - 2608.21332 (2026-08-21): Anatomy-Informed Neural Networks: Encoding Anatomic Priors in Loss and Architecture, with an SE(3) Formulation of Guidewire-Induced Aortoiliac Deformation
  - 2606.28131 (2026-06-26): Stochastically forced Navier-Stokes equations interacting with an elastic structure
  - 2606.22397 (2026-06-21): Do Rigid-Body Simulators Dream of Soft Robots? Learning Contact-Rich Manipulation for Tendon-Driven Continuum Robots

### SL-15
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"proper orthogonal decomposition" OR all:"modal coordinates" OR all:"reduced-order" OR all:"FEM") AND (all:"deformation" AND all:"estimation") AND (all:"robot" OR all:"manipulation" OR all:"assembly")`
- **命中数**：9
- **目的与摘要**：脉络四：基于 FEM 与模型降阶（POD/模态坐标）的在线形变估计
- **代表性命中 / 核验样本**：
  - 2609.15667 (2026-09-14): Tracking the Ground: Online Lidar Identification of Robot-Induced Soil Deformation in Agricultural Environments
  - 2608.17930 (2026-08-18): Love Handles: Decimation for Deformation Handles with Compact Support and Low Memory Footprints
  - 2604.20295 (2026-04-22): ETac: A Lightweight and Efficient Tactile Simulation Framework for Learning Dexterous Manipulation
  - 2311.14566 (2023-11-24): Multi-tap Resistive Sensing and FEM Modeling enables Shape and Force Estimation in Soft Robots
  - 2305.19509 (2023-05-31): SPADA: A Toolbox of Designing Soft Pneumatic Actuators for Shape Matching based on Surrogate Modeling
  - 2206.11626 (2022-06-23): Model-Based Disturbance Estimation for a Fiber-Reinforced Soft Manipulator using Orientation Sensing

### SL-16
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(ti:SmolVLA OR ti:OpenVLA OR ti:"OpenVLA-OFT" OR ti:"pi0.5" OR ti:"GR00T N1" OR ti:"RDT-1B" OR ti:CogACT OR ti:Octo) AND cat:cs.RO`
- **命中数**：14
- **目的与摘要**：脉络一：主流 VLA 模型精确检索
- **代表性命中 / 核验样本**：
  - 2612.05650 (2026-12-03): When Does a Small VLA Pay Off? A Controlled Study of SmolVLA and Diffusion Policy on PushT
  - 2611.36267 (2026-11-26): Do Inference Optimisations Survive the Closed Loop? A Cross-Layer Time-Budget Analysis of SmolVLA with Jetson Orin Nano Inference
  - 2610.37170 (2026-10-27): From 12 to 200 Demonstrations: How ACT, Diffusion Policy, SmolVLA and $π_{0.5}$ Scale on a Low-Cost Arm
  - 2609.14146 (2026-09-12): When Faster VLA Deployment Changes Closed-Loop Behavior: Task Success-Latency Analysis of SmolVLA Across PyTorch and ONNX Variants
  - 2608.21407 (2026-08-10): Mamba-based Selective State Space Modeling Improves the Accuracy-Complexity Tradeoff of SmolVLA Vision-Language-Action Experts
  - 2608.01013 (2026-08-02): RL Bootstrapping of OpenVLA-OFT for a Novel Robot Embodiment

### SL-17
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"vision-language-action" OR all:VLA) AND (all:"failure" OR all:"limitations" OR all:"contact-rich" OR all:"benchmark" OR all:"small VLA" OR all:"scaling") AND submittedDate:[202501010000 TO 202612062359] AND cat:cs.RO`
- **命中数**：1973
- **目的与摘要**：脉络一：2025-2026 小型 VLA 与接触丰富任务失败分析工作
- **代表性命中 / 核验样本**：
  - 2612.06308 (2026-12-03): Introspective Features for Failure Prediction in Vision-Language-Action Models
  - 2612.06252 (2026-12-03): Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates
  - 2612.05836 (2026-12-03): Beyond Motion Execution: Benchmarking Embodied Agents on Wet-Lab Operations and Procedures
  - 2612.05789 (2026-12-03): Learning Task Completion: Unified Training for VLA and Egocentric Video
  - 2612.05733 (2026-12-03): Think Less, Act Better: Adaptive Reasoning for Vision-Language-Action Models
  - 2612.05699 (2026-12-03): What Transfers to Action: Linking VLM Capabilities to VLA Performance

### SL-18
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(ti:SofaGym OR ti:SofaEnv OR ti:SoftGym OR ti:PlasticineLab OR ti:DiffCloth OR ti:Genesis OR ti:MeshGraphNets OR ti:"Isaac Lab" OR ti:Deformable) AND (all:simulation OR all:simulator OR all:benchmark) AND (cat:cs.RO OR cat:cs.LG)`
- **命中数**：328
- **目的与摘要**：脉络五：可变形体仿真器与学习型仿真代表作
- **代表性命中 / 核验样本**：
  - 2612.05364 (2026-12-03): Revisiting Mechanical Hypotheses with Deformable RGB-D Maps
  - 2611.41530 (2026-11-30): Morphological Symmetries of Deformable Objects: Theory, Taxonomy, and Applications to Robot Manipulation
  - 2611.40763 (2026-11-30): DLO-Anything: Towards a Foundation Model for Deformable Linear Objects
  - 2611.37740 (2026-11-27): Bridging Stability and Flexibility in Deformable Object Robotics Grasping across FEM, SPH and Spring-Regularized SPH Models
  - 2611.35846 (2026-11-26): Comparative Analysis of Sampling-Based Trajectory Optimization for Deformable Robots
  - 2611.34894 (2026-11-25): What a Drop Reveals: Sim-to-Real Material Estimation for Deformable Objects from Video

### SL-19
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"deformable" OR all:"elastic" OR all:"flexible") AND (all:"sim-to-real" OR all:"sim2real") AND (all:"manipulation" OR all:"assembly") AND (all:FEM OR all:SOFA OR all:Isaac OR all:MuJoCo OR all:Warp OR all:Taichi) AND submittedDate:[202301010000 TO 202612062359]`
- **命中数**：13
- **目的与摘要**：脉络五：2023-2026 弹性/可变形体操作 sim-to-real 论文
- **代表性命中 / 核验样本**：
  - 2611.07261 (2026-11-05): An Empirical Study of Reinforcement Learning for Keypoint Positioning of Deformable Linear Objects
  - 2606.22116 (2026-06-20): DeformX: A Versatile Co-Simulation Framework for Deformable Linear Objects
  - 2606.18959 (2026-06-17): TactSpace: Learning a Physics-enriched Shared Latent Space for Tactile Sim-to-Real Transfer
  - 2604.17513 (2026-04-19): FLASH: Fast Learning via GPU-Accelerated Simulation for High-Fidelity Deformable Manipulation in Minutes
  - 2603.16478 (2026-03-17): Fast and Reliable Gradients for Deformables Across Frictional Contact Regimes
  - 2602.21625 (2026-02-25): Tacmap: Bridging the Tactile Sim-to-Real Gap via Geometry-Consistent Penetration Depth Map

### SL-20
- **日期**：2026-12-06
- **数据库 / 网站**：OpenAlex API
- **检索式 / 核验对象**：`SOFA simulation framework deformable manipulation reinforcement learning imitation learning robotics | filter=publication_year:>2019`
- **命中数**：111
- **目的与摘要**：脉络五/Q5：SOFA 在机器人学习与可变形操作中的顶会使用情况
- **代表性命中 / 核验样本**：
  - 2021 [IEEE Transactions on Knowledge and Data Engineering] (cit=1840): A Review on Generative Adversarial Networks: Algorithms, Theory, and Applications
  - 2022 [neural information processing systems] (cit=750): ProcTHOR: Large-Scale Embodied AI Using Procedural Generation
  - 2025 [IEEE/ASME Transactions on Mechatronics] (cit=560): Aligning Cyber Space With Physical World: A Comprehensive Survey on Embodied AI
  - 2021 [IEEE Access] (cit=418): A Review of Physics Simulators for Robotic Applications
  - 2022 [IEEE Robotics & Automation Magazine] (cit=391): Challenges and Outlook in Robotic Manipulation of Deformable Objects
  - 2022 [Conference on Robot Learning] (cit=361): iGibson 2.0: Object-Centric Simulation for Robot Learning of Everyday Household Tasks

### SL-21
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(ti:"3D-VLA" OR ti:DreamVLA OR ti:"UP-VLA" OR ti:WorldVLA OR ti:PhysVLA OR ti:GeoVLA OR ti:StateVLA OR ti:DeformVLA) AND (cat:cs.RO OR cat:cs.CV)`
- **命中数**：8
- **目的与摘要**：脉络六：显式3D/状态/世界模型中间表征 VLA 代表作
- **代表性命中 / 核验样本**：
  - 2611.10872 (2026-11-07): DreamVLA: From Generated Human Motions to Humanoid Vision-Language-Action Policies
  - 2606.13886 (2026-06-11): PhysVLA: Towards Physically-Grounded VLA for Embodied Robotic Manipulation
  - 2604.09244 (2026-04-10): 2D or 3D? Rethinking Token Pruning in 3D VLAs with Cross-Modal Correlation Awareness
  - 2508.09071 (2025-08-12): GeoVLA: Empowering 3D Representations in Vision-Language-Action Models
  - 2507.04447 (2025-07-06): DreamVLA: A Vision-Language-Action Model Dreamed with Comprehensive World Knowledge
  - 2506.21539 (2025-06-26): WorldVLA: Towards Autoregressive Action World Model

### SL-22
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"privileged information" OR all:"teacher-student" OR all:"auxiliary supervision" OR all:"auxiliary loss" OR all:"intermediate representation" OR all:"state estimation") AND (all:"deformable" OR all:"contact-rich" OR all:"manipulation") AND (all:"imitation learning" OR all:"VLA" OR all:"diffusion policy" OR all:"reinforcement learning") AND submittedDate:[202301010000 TO 202612062359]`
- **命中数**：125
- **目的与摘要**：脉络六：显式物理状态中间表征/特权信息/辅助监督在策略中的正反效果
- **代表性命中 / 核验样本**：
  - 2612.05666 (2026-12-03): Thor2: Force-Aware Humanoid Whole-Body Control from Aligned Motion-Force Priors
  - 2612.05221 (2026-12-03): StriPE: A Phase-Aware Two-Stage Training Framework for Effective and Efficient Robotic Manipulation
  - 2612.03290 (2026-12-02): MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation
  - 2612.02556 (2026-12-01): SageVLA-D0: A Dual-System Framework for High-Frequency Interaction-Aware Dexterous Manipulation
  - 2611.37025 (2026-11-27): Predicting Body-Part Engagement for Humanoid Loco-Manipulation
  - 2611.32654 (2026-11-24): DexWAC: A Unified World-Actor-Critic Model for Dexterous Robot Manipulation

### SL-23
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"impedance control" OR all:"admittance control" OR all:"compliance control" OR all:"hybrid force") AND (all:"VLA" OR all:"diffusion policy" OR all:"imitation learning" OR all:"reinforcement learning") AND (all:"assembly" OR all:"peg-in-hole" OR all:"NIST" OR all:"contact-rich") AND submittedDate:[202301010000 TO 202612062359]`
- **命中数**：39
- **目的与摘要**：脉络七：学习型阻抗/导纳/柔顺控制与接触装配
- **代表性命中 / 核验样本**：
  - 2611.38921 (2026-11-28): Closed-form Action Projection for Constrained World Model Planning in Robotics
  - 2610.21140 (2026-10-15): Manifold Generative Annealing for Contact Constraint-aware Impedance Control with Reinforcement Learning Prior
  - 2610.09479 (2026-10-07): Precise SE(3) End-Effector Tracking in Whole-Body Humanoid Control
  - 2610.14035 (2026-10-01): Residual Compliant Policy: Learning Compliant Policies from Few Demonstrations
  - 2609.37552 (2026-09-29): Wrench-ACT: Enhancing Robot Policies for Contact Rich Behavior Using Direct Wrench Control
  - 2609.30842 (2026-09-25): Impedance Cloning: Learning Equilibrium Point Parameters for Contact-Rich Manipulation

### SL-24
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"force history" OR all:"temporal force" OR all:"force sequence") AND (all:"deformation" OR all:"elastic" OR all:"stiffness" OR all:"shape estimation")`
- **命中数**：6
- **目的与摘要**：脉络四/Q7：利用接触力历史（而非单帧）估计形变或刚度状态
- **代表性命中 / 核验样本**：
  - 2606.05465 (2026-06-03): Full-Field Calibration of Coupled Thermomechanical Material Models at Finite Strain
  - 2602.12918 (2026-02-13): Adding internal audio sensing to internal vision enables human-like in-hand fabric recognition with soft robotic fingertips
  - 2510.12528 (2025-10-14): Vision-Based Tactile Sensing for the Perception of the Object's Compliance and Hardness
  - 2301.01396 (2023-01-04): DiffXPBD : Differentiable Position-Based Simulation of Compliant Constraint Dynamics
  - 1706.05336 (2017-06-16): Encoding Mechano-Memories in Actin Networks
  - 0811.0623 (2008-11-04): Algorithmic complexity and randomness in elastic solids

### SL-25
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"modality dropout" OR all:"zeroed force" OR all:"mean force" OR all:"shuffled" OR all:"temporal order" OR all:"ablation") AND (all:"force" OR all:"tactile") AND (all:"visuomotor" OR all:"imitation learning" OR all:"VLA" OR all:"manipulation")`
- **命中数**：114
- **目的与摘要**：Q8：力/触觉策略中安慰剂对照（置零/均值/打乱时序/模态dropout）先例检索
- **代表性命中 / 核验样本**：
  - 2611.39287 (2026-11-29): VeloLoop: Mixture-of-Loops Observation Encoders for Flow-Matching Manipulation Policies
  - 2611.38172 (2026-11-27): Focus4Dex: Action-Guided Visual Information Selection and Utilization for Dexterous Manipulation
  - 2611.38170 (2026-11-27): RT$^2$C: Closing the Tactile Feedback Loop in Real-Time Chunking for Dexterous Manipulation
  - 2611.32967 (2026-11-24): VidForce: Predicting Force-Aware Articulation by Observing Humans
  - 2611.31782 (2026-11-24): Many Senses, One World: Learning Hierarchical Multimodal World Representations for Bimanual Dexterous Manipulation
  - 2611.26405 (2026-11-19): TacInno: Teaching Vision-Language-Action Models the Contact Dynamics Beyond Vision and Action

### SL-26
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:SofaGym OR all:SofaEnv OR all:"SOFA framework" OR all:SofaPython3) AND (all:robot OR all:manipulation OR all:learning)`
- **命中数**：6
- **目的与摘要**：Q5/脉络五：扩大检索 SOFA/SofaGym/SofaEnv 在机器人学习中的论文
- **代表性命中 / 核验样本**：
  - 2608.20967 (2026-08-21): Generalizing Soft Tissue Deformation and Force Prediction Across Material Stiffness and Geometry
  - 2605.21031 (2026-05-20): Modeling and Control of a Pneumatic Morphing Soft Quadrotor based on the SOFA Framework for Dynamic Soft Robotic Simulation
  - 2503.02280 (2025-03-04): Model-Based Capacitive Touch Sensing in Soft Robotics: Achieving Robust Tactile Interactions for Artistic Applications
  - 2305.11686 (2023-05-19): Domain Adaptive Sim-to-Real Segmentation of Oropharyngeal Organs Towards Robot-assisted Intubation
  - 2305.10883 (2023-05-18): Domain Adaptive Sim-to-Real Segmentation of Oropharyngeal Organs
  - 2009.00979 (2020-09-02): A Novel Design of Soft Robotic Hand with a Human-inspired Soft Palm for Dexterous Grasping

### SL-27
- **日期**：2026-12-06
- **数据库 / 网站**：Crossref API
- **检索式 / 核验对象**：`compliant assembly thin-walled sheet metal aircraft skin deformation variation | filter=container-title:IEEE Transactions on Automation Science and Engineering`
- **命中数**：18
- **目的与摘要**：脉络三：IEEE T-ASE 弱刚性/薄壁件装配变形控制
- **代表性命中 / 核验样本**：
  - 2026 [IEEE Transactions on Automation Science and Engineering] DOI:10.1109/tase.2026.3669249: A Robust and Compliant Robotic Assembly Control Strategy for Batch Precision Assembly Task
  - 2018 [IEEE Transactions on Automation Science and Engineering] DOI:10.1109/tase.2018.2811626: Planning for Manipulation of Interlinked Deformable Linear Objects With Applications to Aircraft Assembly
  - 2019 [IEEE Transactions on Automation Science and Engineering] DOI:10.1109/tase.2018.2868741: Surface Deformation Control of a Ferrofluid-Based Robotic Sheet for Object Handling
  - 2010 [IEEE Transactions on Automation Science and Engineering] DOI:10.1109/tase.2009.2038714: Predictive Control Considering Model Uncertainty for Variation Reduction in Multistage Assembly Processes
  - 2011 [IEEE Transactions on Automation Science and Engineering] DOI:10.1109/tase.2010.2102019: Design and Control of Paired Mobile Robots Working Across a Thin Plate With Application to Aircraft Manufacturing
  - 2021 [IEEE Transactions on Automation Science and Engineering] DOI:10.1109/tase.2020.3035735: Early Stage Variation Simulation and Visualization of Compliant Part Based on Parametric Space Envelope

### SL-28
- **日期**：2026-12-06
- **数据库 / 网站**：Crossref API
- **检索式 / 核验对象**：`thin-walled flexible sheet aircraft skin panel assembly deformation robot | filter=container-title:Robotics and Computer-Integrated Manufacturing`
- **命中数**：108
- **目的与摘要**：脉络三：RCIM 弱刚性薄壁件/航空蒙皮机器人装配
- **代表性命中 / 核验样本**：
  - 2024 [Robotics and Computer-Integrated Manufacturing] DOI:10.1016/j.rcim.2024.102726: A stiffness matching-based deformation errors control strategy for dual-robot collaborative machining of thin-walled parts
  - 2023 [Robotics and Computer-Integrated Manufacturing] DOI:10.1016/j.rcim.2022.102473: Analysis on quantifiable and controllable assembly technology for aeronautical thin-walled structures
  - 1989 [Robotics and Computer-Integrated Manufacturing] DOI:10.1016/0736-5845(89)90010-0: Flexible fixturing and automatic drilling of sheet metal parts using a robot manipulator
  - 2026 [Robotics and Computer-Integrated Manufacturing] DOI:10.1016/j.rcim.2025.103147: Robot compliance control framework for grinding thin-walled parts with unknown surface: Deformation and orientation adaptation
  - 2025 [Robotics and Computer-Integrated Manufacturing] DOI:10.1016/j.rcim.2024.102929: A flexible fixture system with integrated position optimization for large thin-walled component assembly
  - 2024 [Robotics and Computer-Integrated Manufacturing] DOI:10.1016/j.rcim.2023.102620: Fast scheduling of human-robot teams collaboration on synchronised production-logistics tasks in aircraft assembly

### SL-29
- **日期**：2026-12-06
- **数据库 / 网站**：Crossref API
- **检索式 / 核验对象**：`compliant assembly aircraft skin panel fuselage deformation prediction | filter=container-title:Journal of Manufacturing Systems`
- **命中数**：497
- **目的与摘要**：脉络三：JMS 航空壁板/弱刚性件装配变形预测与控制
- **代表性命中 / 核验样本**：
  - 2019 [Journal of Manufacturing Systems] DOI:10.1016/j.jmsy.2019.04.001: Virtual assembly and residual stress analysis for the composite fuselage assembly process
  - 2022 [Journal of Manufacturing Systems] DOI:10.1016/j.jmsy.2021.12.010: Productivity prediction in aircraft final assembly lines: Comparisons and insights in different productivity ranges
  - 2025 [Journal of Manufacturing Systems] DOI:10.1016/j.jmsy.2025.04.018: An explainable multi-layer graph attention network for product completion time prediction in aircraft final assembly lines
  - 2021 [Journal of Manufacturing Systems] DOI:10.1016/j.jmsy.2021.08.010: A New assembly precision prediction method of aeroengine high-pressure rotor system considering manufacturing error and deformation of parts
  - 2026 [Journal of Manufacturing Systems] DOI:10.1016/j.jmsy.2025.12.018: Predicting aircraft assembly gaps considering structural deformation: A CGAN-based surrogate modeling approach
  - 2024 [Journal of Manufacturing Systems] DOI:10.1016/j.jmsy.2024.10.009: A surrogate modeling framework for aircraft assembly deformation using triplet attention-enhanced conditional autoencoder

### SL-30
- **日期**：2026-12-06
- **数据库 / 网站**：Crossref API
- **检索式 / 核验对象**：`compliant sheet metal aircraft assembly deformation variation | filter=container-title:CIRP Annals`
- **命中数**：694
- **目的与摘要**：脉络三：CIRP Annals 柔性/弱刚性构件装配与变形控制
- **代表性命中 / 核验样本**：
  - 1998 [CIRP Annals] DOI:10.1016/s0007-8506(07)62776-0: Multivariate Analysis and Evaluation of Adaptive Sheet Metal Assembly Systems
  - 1981 [CIRP Annals] DOI:10.1016/s0007-8506(07)60921-4: Stretch Forming of Sheet Metal: a Mechanism of Deformation Involving Diffuse Neck Interaction
  - 1997 [CIRP Annals] DOI:10.1016/s0007-8506(07)60802-6: Topography Deformation of Sheet Metal during the Forming Process and Its Influence on Friction
  - 2006 [CIRP Annals] DOI:10.1016/s0007-8506(07)60357-6: Modeling and Control of Compliant Assembly Systems
  - 2002 [CIRP Annals] DOI:10.1016/s0007-8506(07)61457-7: Mode-based Decomposition of Part Form Error by Discrete-Cosine-Transform with Implementation to Assembly and Stamping System with Compliant Parts
  - 1999 [CIRP Annals] DOI:10.1016/s0007-8506(07)63211-9: Variation Modeling for a Sheet Stretch Forming Manufacturing System

### SL-31
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(ti:deformable OR ti:flexible OR ti:compliant OR ti:elastic OR ti:cable OR ti:hose OR ti:"snap-fit") AND (ti:assembly OR ti:insertion OR ti:"peg-in-hole" OR ti:mating OR ti:sheet OR ti:panel OR ti:beam) AND cat:cs.RO`
- **命中数**：31
- **目的与摘要**：脉络三：机器人领域弹性/柔性构件插装与装配（cs.RO）
- **代表性命中 / 核验样本**：
  - 2609.17627 (2026-09-15): Flexible-body Modeling, Kinematic Identification, and Assembly Accuracy of Overconstrained Spatial Linkages
  - 2608.06996 (2026-08-07): Automated Terminal-to-Housing Assembly System for Flat Ribbon Cable Harness
  - 2605.08831 (2026-05-09): AssemPlanner: A Multi-Agent Based Task Planning Framework for Flexible Assembly System
  - 2511.18153 (2025-11-22): A Coordinated Dual-Arm Framework for Delicate Snap-Fit Assemblies
  - 2509.13731 (2025-09-17): Reinforcement Learning for Robotic Insertion of Flexible Cables in Industrial Settings
  - 2509.10012 (2025-09-12): Towards simulation-based optimization of compliant fingers for high-speed connector assembly

### SL-32
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(all:"dual-arm" OR all:"bimanual") AND (all:"flexible sheet" OR all:"deformable sheet" OR all:"thin plate" OR all:"flexible beam" OR all:"flexible panel" OR all:"sheet metal") AND cat:cs.RO`
- **命中数**：1
- **目的与摘要**：脉络三：双臂搬运与操作大型柔性薄板/梁/壁板
- **代表性命中 / 核验样本**：
  - 2607.17970 (2026-07-20): MEVION: Low-Cost Open-Source Data Collection System for Powerful and High-Speed Dual-Arm Manipulation

### SL-33
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(ti:VIRDO OR ti:PhysTwin OR ti:"shape estimation" OR ti:"deformation estimation") AND (all:tactile OR all:force OR all:deformable) AND cat:cs.RO`
- **命中数**：15
- **目的与摘要**：脉络四：VIRDO/VIRDO++/PhysTwin 及视触觉形变估计代表作
- **代表性命中 / 核验样本**：
  - 2611.22990 (2026-11-17): Physics-Informed Tactile-based Shape Estimation of Deformable Linear Objects
  - 2611.15650 (2026-11-11): Single-View RGB-D Force--Deformation Estimation for Robotic Manipulation of Elasto-Plastic Materials
  - 2610.41702 (2026-10-30): Flexibility-Aware Robotic Manipulation: Deformation Estimation, Kinematics, and Control via Distributed Inertial Measurement
  - 2609.10308 (2026-09-09): Deformable Object Manipulation under Partial Observability via Real-Time Full-Shape Estimation
  - 2605.31352 (2026-05-29): Haptic Sorter: A Unified Planning Framework for Online Shape Estimation and Real-Time Pose Inference
  - 2510.13595 (2025-10-15): Active Tactile Exploration for Rigid Body Pose and Shape Estimation

### SL-34
- **日期**：2026-12-06
- **数据库 / 网站**：Crossref API
- **检索式 / 核验对象**：`Cosserat rod shape estimation force wrench tactile robotic`
- **命中数**：1475305
- **目的与摘要**：脉络四：Cosserat 杆与末端力矩形状估计（Crossref）
- **代表性命中 / 核验样本**：
  - 2023 [2023 International Symposium on Medical Robotics (ISMR)] DOI:10.1109/ismr57123.2023.10130210: Koopman Operator-based Extended Kalman Filter for Cosserat Rod Wrench Estimation
  - 2015 [2015 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)] DOI:10.1109/iros.2015.7353647: Catheter contact force estimation from shape detection using a real-time Cosserat rod model
  - 2023 [Intelligent Service Robotics] DOI:10.1007/s11370-023-00469-3: Model-aided 3D shape and force estimation of continuum robots based on Cosserat rod theory and using a magnetic localization system
  - 2018 [Proceedings of The 6th IIAE International Conference on Intelligent Systems and Image Processing 2018] DOI:10.12792/icisip2018.040: Object Shape and Force Estimation using Deep Learning and Optical Tactile Sensor
  - 2026 [] DOI:10.32657/10356/235042: Toward robust robotic interaction with deformable linear objects: modeling, control, and shape-based force estimation
  - 2020 [2020 International Conference on Biomedical Innovations and Applications (BIA)] DOI:10.1109/bia50171.2020.9244512: Accurate Estimation of Tip Force on Tendon-driven Catheters using Inverse Cosserat Rod Model

### SL-35
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(ti:"ForceVLA" OR ti:"FuSe" OR ti:"FACTR" OR ti:"Reactive Diffusion Policy" OR ti:"Adaptive Compliance Policy" OR ti:"DexForce" OR ti:"ForceMimic" OR ti:"Feel the Force" OR ti:"Tactile-Language-Action" OR ti:"HapticVLA")`
- **命中数**：1456
- **目的与摘要**：脉络二：线索论文精确 arXiv 核实检索
- **代表性命中 / 核验样本**：
  - 2612.03399 (2026-12-02): FFSeg: Freeze-and-Fuse for Remote Sensing Reasoning Segmentation
  - 2612.02832 (2026-12-01): LIM-Fuse: Automatic Lexical Hate Speech Detection through Anchor Identification and Multi-Source Fusion
  - 2612.02336 (2026-12-01): When do stateful traversals fuse?
  - 2612.01813 (2026-12-01): Verify-Before-Fuse: Cross-Modal Compatibility Verification and Adaptive Fusion for In-the-Wild Multimodal Depression Detection
  - 2612.01763 (2026-12-01): A Multi-Modal Approach to 3D Shape Classification: Fusing PointNet and Multi-View Convolutional Neural Networks
  - 2612.01288 (2026-12-01): CARVE: Efficient Cache-Fused RAG with Task-Aware Recomputation and KV-Scaling

### SL-36
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(ti:"RT-1" OR ti:"RT-2" OR ti:"Diffusion Policy" OR ti:"FlowPolicy" OR ti:"pi0:" OR ti:"FAST: Efficient Action Tokenization" OR ti:"OpenVLA" OR ti:"SmolVLA") AND cat:cs.RO`
- **命中数**：254
- **目的与摘要**：脉络一：奠基与主流 VLA/Diffusion/Flow 策略精确核实
- **代表性命中 / 核验样本**：
  - 2612.05650 (2026-12-03): When Does a Small VLA Pay Off? A Controlled Study of SmolVLA and Diffusion Policy on PushT
  - 2612.02746 (2026-12-01): CHORD: Rollout-Free Off-Policy Replay of the Denoising Chain for Sample-Efficient Diffusion-Policy Reinforcement Learning
  - 2612.02664 (2026-12-01): Knowing When to Yield: An Anatomy of Runtime Failure Alarms for Chunked Diffusion Policies
  - 2612.00926 (2026-12-01): TickTac: Long-Context Tactile Diffusion Policy
  - 2611.38170 (2026-11-27): RT$^2$C: Closing the Tactile Feedback Loop in Real-Time Chunking for Dexterous Manipulation
  - 2611.37396 (2026-11-27): CoDDP: Coordinated Decentralized Diffusion Policies with Semantic-Kinematic Affordances for Bimanual Manipulation

### SL-37
- **日期**：2026-12-06
- **数据库 / 网站**：arXiv API
- **检索式 / 核验对象**：`(ti:IndustReal OR ti:Factory OR ti:"Variable Impedance Control" OR ti:"HIL-SERL" OR ti:SERL OR ti:"Compliance" OR ti:"Admittance") AND (all:assembly OR all:"peg-in-hole" OR all:"contact-rich") AND cat:cs.RO`
- **命中数**：57
- **目的与摘要**：脉络七：学习型柔顺/阻抗/导纳控制与接触装配
- **代表性命中 / 核验样本**：
  - 2611.27579 (2026-11-20): Adesktop learning factory for smart and resilient manufacturing based on digital twin and AI
  - 2610.17161 (2026-10-12): Force-Modulated Dexterity: Unified Compliance for Contact-Rich Manipulation
  - 2609.36596 (2026-09-29): HACo: Learning Haptic Active Compliance for Force-Aware Dexterous Manipulation
  - 2609.31439 (2026-09-25): Learning to Leverage Compliance: A Policy-Admittance Learning Framework for Robotic Insertion
  - 2609.30889 (2026-09-25): PHASE: Compliance-Enabled Tactile Phase Retrieval for Few-Shot Insertion Learning
  - 2609.23614 (2026-09-20): CompVLA: A Variable Compliance Vision-Language-Action Model for Contact-rich Manipulation

### SL-CIT-VIRDO
- **日期**：2026-12-06
- **数据库 / 网站**：OpenAlex API
- **检索式 / 核验对象**：`policy OR control OR reinforcement OR imitation OR VLA OR manipulation | filter=cites:W4221167412`
- **命中数**：47
- **目的与摘要**：Q4 前向引文检索：VIRDO 后续接入策略学习/控制的工作
- **代表性命中 / 核验样本**：
  - 2022 [Robotics: Science and Systems] (cit=260): iSDF: Real-Time Neural Signed Distance Fields for Robot Perception
  - 2022 [neural information processing systems] (cit=206): Touch and Go: Learning from Human-Collected Vision and Touch
  - 2023 [Conference on Robot Learning] (cit=112): Visuo-Tactile Transformers for Manipulation
  - 2023 [Sensors] (cit=109): Tactile-Sensing Technologies: Trends, Challenges and Outlook in Agri-Food Manipulation
  - 2023 [Conference on Robot Learning] (cit=104): Learning Multi-Object Dynamics with Compositional Neural Radiance Fields
  - 2022 [neural information processing systems] (cit=88): Reinforcement Learning with Neural Radiance Fields

### SL-CIT-VIRDO++
- **日期**：2026-12-06
- **数据库 / 网站**：OpenAlex API
- **检索式 / 核验对象**：`policy OR control OR reinforcement OR imitation OR VLA OR manipulation | filter=cites:W4304195563`
- **命中数**：24
- **目的与摘要**：Q4 前向引文检索：VIRDO++ 后续接入策略学习/控制的工作
- **代表性命中 / 核验样本**：
  - 2024 [Science Robotics] (cit=226): NeuralFeels with neural fields: Visuotactile perception for in-hand manipulation
  - 2025 [Conference on Robot Learning] (cit=98): ManiWAV: Learning Robot Manipulation from In-the-Wild Audio-Visual Data
  - 2025 [Conference on Robot Learning] (cit=70): D$^3$Fields: Dynamic 3D Descriptor Fields for Zero-Shot Generalizable Rearrangement
  - 2024 [IEEE Robotics and Automation Letters] (cit=68): Benchmarking the Sim-to-Real Gap in Cloth Manipulation
  - 2024 [arXiv] (cit=39): All Robots in One: A New Standard and Unified Dataset for Versatile, General-Purpose Embodied Agents
  - 2025 [Robotics: Science and Systems] (cit=21): ViTaSCOPE: Visuo-tactile Implicit Representation for In-hand Pose and Extrinsic Contact Estimation

### SL-26B
- **日期**：2026-12-06
- **数据库 / 网站**：OpenAlex API
- **检索式 / 核验对象**：`SOFA simulation deformable manipulation imitation learning reinforcement learning policy | filter=publication_year:>2019`
- **命中数**：109
- **目的与摘要**：Q5/脉络五：OpenAlex 检索 SOFA + 模仿学习/策略学习
- **代表性命中 / 核验样本**：
  - 2020 [Proceedings - IEEE International Conference on Robotics and Automation/Proceedings] (cit=154): Dynamic Cloth Manipulation with Deep Reinforcement Learning
  - 2023 [Soft Robotics] (cit=73): SofaGym: An Open Platform for Reinforcement Learning Based on Soft Robot Simulations
  - 2023 [IEEE Robotics and Automation Letters] (cit=52): Sim-to-Real Surgical Robot Learning and Autonomous Planning for Internal Tissue Points Manipulation Using Reinforcement Learning
  - 2025 [Cyborg and Bionic Systems] (cit=24): Intuition-guided Reinforcement Learning for Soft Tissue Manipulation with Unknown Constraints
  - 2025 [Conference on Robot Learning] (cit=6): KineSoft: Learning Proprioceptive Manipulation Policies with Soft Robot Hands
  - 2026 [arXiv] (cit=3): FLASH: Fast Learning via GPU-Accelerated Simulation for High-Fidelity Deformable Manipulation in Minutes

### SL-38
- **日期**：2026-12-06
- **数据库 / 网站**：官方会议网站（直接 HTTP 访问核验）
- **检索式 / 核验对象**：`直接访问 CoRL 2027 (corl.org, robot-learning.org)、RSS 2027 (roboticsconference.org/information/cfp/)、IROS 2027 (2027.ieee-iros.org)、ICRA 2028 (2028.ieee-icra.org)、NeurIPS 2027 (neurips.cc/Conferences/2027 & 2026/Dates)、ICLR 2028 (iclr.cc/Conferences/2028/Dates & 2027/Dates)、CVPR 2028 (cvpr.thecvf.com/Conferences/2028/Dates & 2027/Dates)`
- **命中数**：7
- **目的与摘要**：Q10：核验 7 个目标顶会官方下一次截稿日期（仅 RSS 2027 已公布且 Stage 1 刚于 2026-12-04 截止；其余 6 会官方未公布，并同时核查往年官方日期页）
- **代表性命中 / 核验样本**：
  - RSS 2027 CFP (HTTP 200): Stage 1 Extended Abstract 2026-12-04 AoE, Stage 1 Decision 2027-02-05, Rebuttal 2027-02-12, Stage 2 Decision 2027-02-26, Final Paper 2027-04-16 AoE
  - IROS 2027 (HTTP 200): 2027-09-27~10-01 佛罗伦萨，官网未发布截稿日期页；IEEE RAS 列表页返回 HTTP 403
  - CoRL 2027 (HTTP 200): corl.org 仍停留在 CoRL 2026（2026-11-09~12 奥斯汀），2027 未公布
  - NeurIPS 2027 / ICLR 2028 / CVPR 2028: 对应 2027/2028 官方页均返回 404（未公布），已核验前一年官方 Dates 页面
  - ICRA 2028: 2028.ieee-icra.org 尚未上线（未公布）

### SL-39
- **日期**：2026-12-06
- **数据库 / 网站**：OpenAlex API + Web Search（Crossref DOI 补充摘要核验）
- **检索式 / 核验对象**：`批量按 DOI 查询 32 篇 Crossref 期刊/会议文献（含 IEEE T-ASE、RCIM、JMS、CIRP Annals、Science Robotics、IJRR、T-RO、RA-L、RSS、ICRA、Soft Robotics）获取 OpenAlex 摘要、机构与被引数，并对无 OpenAlex 摘要的 8 篇 Elsevier 航空薄壁论文做公开题录摘要检索`
- **命中数**：32
- **目的与摘要**：脉络三/四/五/七：零编造元数据核实（23/32 获 OpenAlex 原始摘要，付费墙全文受限者全部如实标为“仅摘要”且数字标“未核实”）
- **代表性命中 / 核验样本**：
  - 10.1016/j.jmsy.2025.12.018 (Sun et al. JMS 2026, CGAN 飞机装配间隙代理)
  - 10.1016/j.rcim.2025.103147 (Li et al. RCIM 2026, 薄壁件磨削变形与姿态自适应柔顺控制)
  - 10.1016/j.rcim.2024.102929 (Liu et al. RCIM 2025, 大型薄壁件柔性工装位姿优化)
  - 10.1016/j.jmsy.2024.10.009 (Zhang et al. JMS 2024, 三重注意力条件自编码器飞机变形代理)
  - 10.1016/j.rcim.2022.102473 (Guo et al. RCIM 2023, 航空薄壁结构可量化可控装配)

### SL-40
- **日期**：2026-12-06
- **数据库 / 网站**：GitHub 官方仓库直连核验（HEAD / Raw 源码核读）
- **检索式 / 核验对象**：`核验 huggingface/lerobot (configuration_smolvla.py & modeling_smolvla.py)、ft-robotic/ForceVLA、Genesis-Embodied-AI/Genesis、newton-physics/newton、NVIDIA/warp、sofa-framework/sofa、isaac-sim/IsaacLab`
- **命中数**：7
- **目的与摘要**：Q2/Q6/脉络一/五：核实 SmolVLA 源码状态输入实现与核心开源仓库 HTTP 200 可达性
- **代表性命中 / 核验样本**：
  - huggingface/lerobot: configuration_smolvla.py (n_obs_steps=1, max_state_dim=32, num_vlm_layers=16, chunk_size=50) & modeling_smolvla.py (state_proj single Linear token)
  - ft-robotic/ForceVLA, Genesis-Embodied-AI/Genesis, newton-physics/newton, NVIDIA/warp, sofa-framework/sofa, isaac-sim/IsaacLab 均 HTTP 200
