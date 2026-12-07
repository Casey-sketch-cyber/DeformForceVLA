# 审稿人视角深度评估与推进路线（CoRL / RSS / ICRA 视角）

> 本文以 **2026 年 12 月**的 CoRL / RSS / ICRA 审稿人标准，对 `docs/IDEA.md`（v0）做毫不留情但具建设性的技术审计。严格遵循格式约定：**每条事实性判断后均标注支撑它的文献短名（与 `papers.csv` 一致）；无法直接由文献证明的策略性推演与预判均显式标注`（判断）`**。

---

## 一、最接近的 5 组工作与增量价值评估

站在审稿人立场，我会首先把 `DeformForceVLA`（v0）放进下面 5 组最直接的包夹工作中审视其增量边界：

### 1. `ForceVLA`（NeurIPS 2025）与 `ForceVLA2`（CVPR 2026）
- **核心做法**：`ForceVLA` 首次将 6 轴腕力经 VLM 后 FVLMoE 注入 $\pi_0$ 流匹配策略（开源）；`ForceVLA2` 进一步加入 Force Prompt 与 Cross-Scale MoE，并把动作输出升级为**混合力–位控制**，在 5 项真机接触任务上把平均成功率从 35.0% 拉升到 66.0%（`ForceVLA`、`ForceVLA2`）。
- **与本 idea 的具体差异**：（1）两者均只输入**单帧** 6D 腕力，不含时序力历史；（2）全部任务对象为刚体或蔬果表面接触（插头、U 盘、齿轮、白板、黄瓜），不涉及弱刚性结构件；（3）无任何物体形变状态表征或形变安全约束（`ForceVLA`、`ForceVLA2`）。
- **增量是否足够**：如果本 idea 只是把底座换成 SmolVLA-450M 并输入力历史、却依然输出裸位置动作 $a_t \in \mathbb{R}^7$，在动作控制层反而**倒退于 `ForceVLA2`**；只有当我们在“**构件自身发生弹性弯曲耦合且必须满足形变/内应力安全约束**”这一 `ForceVLA2` 未覆盖的物理工况中证明：单帧力 + 无形变表征必然导致薄壁压屈/间隙超差，而力历史 + 显式形变表征能系统性攻克该问题，增量才清晰成立（`ForceVLA2`、`ManiPhysicsBench`）。

### 2. `TA-VLA`（CoRL 2025）与 `FM-VLA`（2026）
- **核心做法**：`TA-VLA` 系统剖析了“力矩历史怎么进 VLA”的设计空间，证实把整段力矩历史用轻量 MLP 压缩为单个 token 注入动作解码器（Decoder）最优，且做了随机噪声破坏对照（`TA-VLA`）；`FM-VLA` 将多步力历史与视觉融合为非马尔可夫力记忆模块，并设计随机长度噪声前缀防止“历史长度捷径”（`FM-VLA`）。
- **与本 idea 的具体差异**：两者都已把**力历史编码进 VLA 动作专家**做到了相当成熟的地步，但对象仍是刚体按压/插装/旋转等任务，没有弹性构件的几何形变场估计与形变约束控制（`TA-VLA`、`FM-VLA`）。
- **增量是否足够**：**`docs/IDEA.md` v0 里“将力历史 $F_{t-k:t}$ 接入 VLA 检验它是否优于纯视觉 D0”的命题，已被 `TA-VLA` 和 `FM-VLA`（及 `CoRA-VTLA`、`CC-VLA`、`ForceFlow`）抢先完成，此维度单独看增量不足**；本 idea 必须把增量重心从“力历史用于刚体接触进度/抗阻”转移到“**力-位移历史用于在线反演弱刚性构件的未知刚度、边界接触与全局弹性模态变形**”（`FORM`、`Flexibility-Aware Manipulation`）（判断）。

### 3. `VIRDO++`（CoRL 2022）与 `NDCF`（RSS 2023）
- **核心做法**：`VIRDO++` 用局部点云 + 腕部 6D 反力 + 动作条件化粒子滤波，在真机 15% 尖端重度遮挡下实现弹性锅铲/链条的 3D 形变场与外接触线估计（误差 <8 mm）（`VIRDO++`）；`NDCF` 进一步联合估计形变与接触面片并零样本迁移至真机（`NDCF`）。
- **与本 idea 的具体差异**：两者是**独立感知器**而非端到端 VLA 策略；尤其 `VIRDO++` 在 A6000 上单步推理需 0.7 s（≈1.4 Hz），根本塞不进 10–50 Hz 高频接触装配控制闭环（`VIRDO++`）。
- **增量是否足够**：将 `VIRDO++`/`NDCF` 这一脉络的“视力融合形变状态估计”**首次低延迟化、前馈化并闭环接入现代 VLA 接触装配控制**，克服“只感知不控制、1.4 Hz 太慢”的长期断层，属于**高度清晰且有工程价值的真实增量**（`VIRDO++`、`NDCF`、`cRVAE Full-Shape Estimation`、`SOFA Soft Tissue GNN`）。

### 4. `FORTH`（2026）与 `CompVLA`（CoRL 2026）
- **核心做法**：`FORTH` 揭露冻结 VLA 上叠加代理监督会产生“代理损失下降≠真机力控制落地”的断裂，并在**弹塑性结构薄壳**上通过防滑/防压溃门控验证避免永久塑性变形（`FORTH`）；`CompVLA`（CoRL 2026）将变柔顺指令输出融入 VLA 完成高难接触操作（`CompVLA`）。
- **与本 idea 的具体差异**：`FORTH` 的薄壳实验仅限于防压溃抓持，没有多步接触对准装配与构件级三维形变场估计；`CompVLA` 聚焦刚体接触而非薄壁弹性结构形变耦合（`FORTH`、`CompVLA`）。
- **增量是否足够**：增量在于**从“局部防捏扁抓持”或“刚体变柔顺”推进到“全局结构形变约束下的弱刚性装配闭环”**；但 `FORTH` 直接封堵了“随便在冻结 SmolVLA 上挂一个形变 MSE 辅助损失”的捷径，迫使本 idea 必须证明显式形变 $z_t$ 真的因果改变了下游接触动作（`FORTH`、`FiLM-VLA`、`TacInno`）。

### 5. `VT-Bridge`、`ForceRFT`、`HapticVLA`、`MIM-VLA`（均为 2026 年 SmolVLA 底座直接改造先例）
- **核心做法**：这四篇 2026 年工作均直接以 **SmolVLA-450M** 为底座接入了力/触觉/电机电流历史（分别采用冻结主干外挂残差流匹配、残差 RL、训练期触觉对齐蒸馏、夹爪电流历史表征）（`VT-Bridge`、`ForceRFT`、`HapticVLA`、`MIM-VLA`）。
- **与本 idea 的具体差异**：四者均聚焦常规刚体插装或易碎品抓持，未建模弱刚性结构件的连续体形变场与装配变形约束（`VT-Bridge`、`ForceRFT`、`HapticVLA`、`MIM-VLA`）。
- **增量是否足够**：**“把力/触觉接到 SmolVLA 上”本身已毫无新意**；SmolVLA 只能作为“轻量、可复现的验证载体”，绝不能包装为主要架构贡献（`HapticVLA`、`MIM-VLA`、`When Does a Small VLA Pay Off?`）。

---

## 二、研究空白是否真实存在？

**核心判断：在“表层标签”上已经没有空白，但在“深层物理与系统闭环”上存在一块极其真实、有高价值的研究空白。** 必须用文献证据把二者切开：

1. **已经不存在空白（2026 年彻底红海）的伪命题**：
   - “把接触力/触觉历史加进 VLA（包括 SmolVLA）能提升接触丰富操作”——2025.07–2026.12 已有超 95 篇相关预印本与多篇顶会（`ForceVLA`、`ForceVLA2`、`TA-VLA`、`CompVLA`、`FM-VLA`、`CC-VLA`、`GuidedVTLA`、`RT2C`、`CoRA-VTLA`、`VT-Bridge`、`ForceRFT`、`MIM-VLA`）。
   - “纯视觉模型看不出接触力大小，需要加力传感器”——已有 `Can Visual World Models See Force?`（2026，Sec. 1 对 13 个图像/视频/世界模型与机器人策略做线性探针）给出强实证，表明纯视觉表征大多难以线性还原接触力幅值（`Can Visual World Models See Force?`）。
2. **真实存在、有跨学科文献断层支撑的真空白**：
   - **断层一（制造科学 vs 机器人学习）**：航空与先进制造顶刊近三十年积累了大量弱刚性薄壁/壁板/舱门装配变形与残余应力研究（`Liu & Hu MIC Sheet Metal`、`Manohar et al. PIXI-DUST Shim Gaps`、`Wen et al. Composite Fuselage Virtual Assembly`、`Guo et al. Aeronautical Thin-Walled Assembly`、`Zhang et al. C2AE-Tri Deformation Surrogate`、`Sun et al. CGAN Gap Surrogate`），清晰证明工业弱刚性装配的核心痛点在于**“既要消除装配间隙，又要防止结构过变形与隐蔽残余内应力”**；但该社区几乎全部停留在离线 FEM/代理模型 + 激光扫描 + 柔性工装/经典加工柔顺控制，**完全没有面向非结构化接触装配的 VLA / 模仿学习策略**（`Liu et al. Flexible Fixture Optimization`、`Li et al. Thin-Walled Compliance Grinding`）。
   - **断层二（视触觉形变感知 vs 高频 VLA 控制）**：机器人感知界做出了 `VIRDO` → `VIRDO++` → `NDCF` → `ViTaSCOPE`、`SOFA Soft Tissue GNN` 与 `Physics-Informed Tactile DLO Shape`，但前向引文追踪显示**至今无人把视力融合的弹性形变表征接入 VLA 或扩散策略完成弱刚性装配闭环**（`VIRDO++`、`NDCF`、`ViTaSCOPE`）。
   - **断层三（柔顺控制学习 vs 构件自身柔顺耦合）**：2025–2026 柔顺 VLA 与力控学习（`ForceVLA2`、`CompVLA`、`PaCo-VLA`、`CC-VLA`、`Wrench-ACT`、`LeCo`、`Compliance for Free`）全部默认**刚体工件**，尚未解决“**机械臂柔顺 $K_r$ 与弹性构件结构刚度 $K_p$ 串联耦合、在未知刚度/局部遮挡下如何借力-位移历史实时感知形变模态并安全合规地完成装配**”这一科学问题（`FORM`、`Delicate Snap-Fit Dual-Arm`、`ManiPhysicsBench`）。

---

## 三、现方案（`docs/IDEA.md` v0）的主要弱点逐项审计

> 按 CoRL / RSS 审稿标准，逐一审视任务书要求的全部 8 项及本次调研新揭露的 2 项关键隐患，并标明严重程度（**致命 / 重要 / 次要**）。

### 弱点 1：纯仿真无真机（仅用 SOFA 仿真验证策略）—— **【致命】**
- **审稿人炮火**：近两年 CoRL / RSS / ICRA / CVPR / NeurIPS 录用的“力/触觉 + 策略学习”方法论文几乎 **100% 带真机实验**（`ForceVLA`、`ForceVLA2`、`TA-VLA`、`CompVLA`、`RDP`、`ACP`、`ForceMimic`、`FD-VLA`、`ResTacVLA`、`TactileReflex`、`CC-VLA`）。更致命的是，2026 年的 `PhysReader` 与 `SimuGuard` 刚给出了强力实证：纯仿真验证会**错误排序不同几何输入模态**（`PhysReader`），且仿真接触求解器常存在严重误穿透与非物理反力伪影（`SimuGuard`、`Benchmarking MuJoCo Deformable`）。纯仿真只有在核心贡献是“大规模新仿真引擎 / 基准 + 大规模多模型审计”（如 `Factory`、`DaXBench`、`ETac`、`FabricBench`）时才可能过审，而绝不支持“单场景策略方法论文”（`Factory`、`DaXBench`、`ETac`、`FabricBench`）。
- **如何补救**：要么补上**低成本真机弱刚性薄板/梁对合测试台**（见定向问题 9），要么彻底转轨为多任务 GPU 物理审计基准论文（故事线 B）（判断）。

### 弱点 2：装配任务本身的定义极度模糊（甚至停留在“加载/压弯测试”而非“装配”）—— **【致命】**
- **审稿人炮火**：读完 `docs/IDEA.md` 全文，第 4 节只写了“加载轨迹 → 节点形变”、第 5 节只做开环回归“形变估计 $\hat{u}_t$”、第 6 节仅一行“装配验证（动作误差↓、接触稳定性↑、形变约束满足率↑）”，**完全没有定义具体的接触装配任务几何、公差、成功条件、失败模式与形变约束红线**。在审稿人眼里，“压弯一根悬臂梁测位移”只是基础力学实验，离 CoRL / RSS 所要求的“多阶段接触装配任务”（如 `NIST ATB`、`LABIT`、`ForceVLA2`、`Delicate Snap-Fit Dual-Arm`）差着一个数量级（`NIST ATB`、`LABIT`、`ForceVLA2`）。
- **如何补救**：必须先清晰定义至少 3–4 个递进式真实弱刚性装配任务（如：弹性薄板贴合刚性曲框消隙、柔性悬臂耳片带偏差插槽、弹性薄壁舱门盲区滑入卡扣锁紧），并借鉴 `ManiPhysicsBench` 把评测严格拆分为 **Task Success Rate**（几何到位）与 **Deformation-Safe Success Rate**（几何到位且全过程最大挠度/弯矩/残余应变不超安全阈值）（`ManiPhysicsBench`、`Wen et al. Composite Fuselage Virtual Assembly`）（判断）。

### 弱点 3：动作空间仅为裸笛卡尔位姿 $a_t \in \mathbb{R}^7$，缺失柔顺/力控输出层—— **【致命】**
- **审稿人炮火**：2026 年接触丰富操作领域已达成高度共识——**只把力当作观测输入而动作端仍是纯位置指令，在紧公差接触任务中极易卡死或过载**。`Wrench-ACT` 的 2×2 真机消融证明紧公差插装下位姿动作成功率仅 2–6%，直接力旋量动作达 74%（`Wrench-ACT`）；`ForceVLA2` 相比裸位控 `ForceVLA` 将成功率从 35.0% 翻倍至 66.0%（`ForceVLA2`）；`Delicate Snap-Fit Dual-Arm` 中纯位控成功率仅 40%，事件变阻抗达 100%（`Delicate Snap-Fit Dual-Arm`）；`LeCo` 甚至揭示即使底面垫固定导纳，慢策略不感知导纳也会硬顶对抗（`LeCo`）。在弱刚性构件上用裸位姿控制，极易在接触错位瞬间直接压屈薄板（判断）。
- **如何补救**：将动作空间升级为“目标位姿 + 方向柔顺刚度/期望接触力（变阻抗或混合力位）”（参照 `ForceVLA2`、`CompVLA`、`ACP`、`Compliance for Free`），或加挂无源稳定性安全盾/多速率导纳协调机制（`PaCo-VLA`、`LeCo`）（判断）。

### 弱点 4：接触力历史对形变的物理可辨识性未经充分论证（定刚度悬臂梁会令“力历史”退化为“单帧力”）—— **【致命】**
- **审稿人炮火**：这是力学背景审稿人一眼就会击穿的漏洞！在 `docs/IDEA.md` 第 4.3 节给出的验证公式 $\delta_{tip} = FL^3/(3EI)$ 中，如果材料模量 $E$、截面惯性矩 $I$、长度 $L$ 与加载点位置都固定，且处于准静态无滞回状态，那么**单帧瞬时力 $F_t$ 与形变 $\delta$ 是一一映射的**！根本不需要“力历史 $F_{t-k:t}$”，甚至连视觉都不需要就能靠公式精确算出形变！反之，如果引入未知摩擦、多点未知接触位置或高阶模态，单纯腕部 6D F/T 能否满足模态可观的满秩条件也存在理论边界——例如在未接触自由态重力下垂阶段腕力仅反映静重，在双点同时接触超静定工况下存在内力自平衡零空间（作为理论旁证，`Flexibility-Aware Manipulation` 在**机械臂自身柔性连杆**上已展示高阶模态估计需要满足满秩传感可观条件，不过该工作用分布式 IMU 测连杆自身倾角而非腕部六维力测工件，仅作旁证参考）（判断）。
- **如何补救**：必须在问题设定中显式引入**让单帧力 $F_t$ 不可辨识、而力-位移历史 $(F_{t-k:t}, x_{t-k:t})$ 物理可辨识的真实工业工况**——（1）**外观相同但弯曲刚度 $EI$ 未知且跨数倍变化的构件**（必须靠加载初期的力-位移斜率历史 $\Delta F/\Delta x$ 在线辨识刚度，参见 `FORM`）；（2）**未知/滑动接触点与接触模态切换**（单帧静态力在“近端小刚度”与“远端大刚度”间存在歧义，参见 `VIRDO` vs `VIRDO++`）；（3）**存在摩擦滞回或动态振动模态**。同时把**单帧力 $F_t$** 设为必比消融项，用实验和灵敏度分析划出可辨识与不可辨识边界（`FORM`、`VIRDO++`；模态截断理论旁证见 `Flexibility-Aware Manipulation`）（判断）。

### 弱点 5：“显式形变表征 $z_t$”是否只是一个无因果效力的辅助损失？—— **【重要 → 若处理不好升级为致命】**
- **审稿人炮火**：2026 年已有两篇重磅反面证据：`FORTH` 明确证明在冻结 VLA 主干上加代理辅助损失会出现**代理损失下降但真机物理控制毫无改善**的断裂（`FORTH`）；`TacInno` 用 `tactile-off` 测试揭露，凡是能由视觉和动作直接推算的中间接触特征，策略都会静默忽略它（`TacInno`）；`DreamVLA` 也发现多项辅助表征直接共享注意会互相打架掉点（`DreamVLA`）。如果 $z_t$ 只是训完就扔的 MSE 辅助头，审稿人会问：“跟直接拿力历史端到端训 `TA-VLA`/`FM-VLA` 相比，凭什么要花大代价造 FEM 形变真值？”（`TA-VLA`、`FM-VLA`、`FORTH`、`TacInno`）。
- **如何补救**：必须让 $z_t$ 成为**推理期因果驱动决策与安全的物理瓶颈**，而不是装饰性辅助头：例如（a）类似 `RMA` / `MetricBridge`，在未知刚度 OOD 泛化时显式估计低维弯曲模态坐标与应变裕度 $\hat{z}_t$ 并允许做“真值替换因果归因实验”（`RMA`、`MetricBridge`）；（b）类似 `Visual Predicted Force` / `PhysVLA`，在推理期用预测形变场 $\hat{z}_t$ 实时筛选 Flow Matching 采样的候选动作块或调制柔顺刚度上限，保证形变安全约束硬满足（`Visual Predicted Force`、`PhysVLA`、`KineSoft`）（判断）。

### 弱点 6：D0 / D1 / D2 实验设计偏弱，无法支撑顶会级因果结论—— **【重要】**
- **审稿人炮火**：（1）在 2026 年，单靠 `D1 > D0` 只能证明“加力比纯视觉好”，这是已被 `ForceVLA`、`TA-VLA`、`FM-VLA` 等数十篇工作证明过的常识（`TA-VLA`、`FM-VLA`）；（2）`D2`（固定常数训练均值 $\bar{F}$）方差为零，线性层用一个偏置项就能抵消掉，根本排不掉“单帧力即可、无需历史”或“历史长度捷径”（`FM-VLA` 专门发现了该漏洞！）等核心混淆因子（`FM-VLA`）；（3）未包含推理期反事实探针，无法证明模型不是靠视觉记忆动作模板（`FiLM-VLA`、`TacInno`）。
- **如何补救**：升级为六维因果消融矩阵：`D0`（纯视觉）vs `D1-single`（视觉+单帧 $F_t$）vs `D1-hist`（视觉+真实力历史 $F_{t-k:t}$）vs `D2-shuffle`（打乱时间顺序的力历史，严格检验时序信息！）vs `D2-noise`（同分布随机噪声，类似 `TA-VLA`）+ 推理期 `force-off` 测试（`TacInno`）与反事实力探针曲线（`FiLM-VLA`）。

### 弱点 7：对象只有单一简单梁 / 薄板，场景说服力单薄—— **【重要】**
- **审稿人炮火**：如果全文只在单一悬臂梁或一块平板上做加载/按压，极易被批为“toy problem / 力学课实验”，无法匹配标题中“面向弱刚性构件（薄板、梁、舱门）接触装配”的宏大叙事（判断）。对照同领域，即便是探索性工作也至少覆盖 3–6 个具有几何/刚度/边界条件梯度的任务或零件族（如 `VIRDO++` 4 训练+2 未见铲具与链条，`FORM` 4 类材料与任务，`Delicate Snap-Fit Dual-Arm` 多类卡扣基准，`ForceVLA2` 5 类任务）（`VIRDO++`、`FORM`、`Delicate Snap-Fit Dual-Arm`、`ForceVLA2`）。
- **如何补救**：构造覆盖**几何递进（1D 柔性梁 → 2D 弹性薄板 → 带加强筋/开口的薄壁舱门面板）× 刚度递进（软/中/硬 3–5 档未知刚度，同外观喷涂）× 接触复杂度递进（单边抵靠 → 双槽插装 → 遮挡盲区合拢锁紧）**的阶梯套件，并做跨刚度/跨几何的 OOD 泛化评测（判断）。

### 弱点 8：选 `SmolVLA-450M` 的理由不充分，且存在默认配方陷阱—— **【重要】**
- **审稿人炮火**：（1）“因为显卡小/便宜所以选 SmolVLA”在顶会不算科学理由；审稿人立刻会问：“单任务或少量装配任务上，为什么不用从零训练的加力 `Diffusion Policy` / `RDP` / `ACT`，非要用 450M 预训练 VLA？”——`When Does a Small VLA Pay Off?`（2026）与 `From 12 to 200 Demonstrations`（2026）刚用严苛受控实验证实，在单任务窄域场景中等算力下 Diffusion Policy / ACT 可以追平甚至反超 SmolVLA（`When Does a Small VLA Pay Off?`、`From 12 to 200 Demonstrations`）；（2）SmolVLA 默认冻结视觉编码器极易在像素噪声下坍塌（42% vs 解冻视觉 68%），且在真实 SO-101 臂上 47% 回合出现未启动僵死（`When Does a Small VLA Pay Off?`、`From 12 to 200 Demonstrations`）；（3）SmolVLA 原生 `OBS_STATE` 仅支持单步 32 维经单层线性映射进冻结 VLM，直接拼接力历史必然失效（`SmolVLA`、`ForceVLA`、`FiLM-VLA`）。
- **如何补救**：（1）在实验设计中必须包含**多任务语言指令泛化**（例如不同形变安全容限指令“轻柔贴合避免翘曲”vs“快速定位”，或跨多类弱刚性部件语言切换）以证明 VLA 预训练先验的不可替代性，同时必须把加力历史 `Diffusion Policy` / `RDP` 列为必比基线；（2）技术上明确**解冻视觉编码器**、清理遥操作开头静止帧防僵死，并把力历史与形变隐码**在 VLM 之后注入 Action Expert（或 FiLM 调制）**（`When Does a Small VLA Pay Off?`、`From 12 to 200 Demonstrations`、`TA-VLA`、`FiLM-VLA`）。

### 弱点 9：仿真引擎仅选 `SOFA` 面临渲染、并发与顶会社区接受度三重阻力—— **【重要】**
- **审稿人炮火**：SOFA 至今在顶会 VLA/IL 论文中几乎零出场（`SL-04` 零命中），`LapGym` Sec. 7.1 与 `FLASH` Table I 均明确吐槽其**缺乏多环境 GPU 并行、无 PyTorch Tensor API、原生 OpenGL 渲染失真（对依赖真实视觉先验的预训练 VLM/SmolVLA 尤其致命）且刚性接触调参痛苦**（`LapGym / sofa_env`、`FLASH`）；同时 `SOFA Soft Tissue GNN` 证实上游本构未经实物标定会直接污染下游力数据（`SOFA Soft Tissue GNN`）。
- **如何补救**：将 SOFA 定位为**高精度静态/准静态力学基准校验器**（与解析解及真机拉伸/弯折标定对标），而在需要大量逼真 RGB 渲染与多环境数据生成的策略训练阶段，优先调研并采用 **Isaac Lab（+ Newton/Warp）或 FLASH**，或借鉴 `DeformX` 路线将高精连续体核与 Isaac Sim RTX 渲染协同仿真，并引入 `SimuGuard` 式接触伪影审计（`Isaac Lab`、`FLASH`、`DeformX`、`SimuGuard`）（判断）。

### 弱点 10：未区分“是否需要真机”与“不同顶会赛道定位”—— **【次要 → 若选错赛道即变致命】**
- **审稿人炮火**：如果项目目标是 CoRL / RSS / ICRA 的**策略方法论文**，真机是事实上的硬门槛（见弱点 1 与 `questions.md` 问题 11）；如果团队确实短期内没有任何真机条件，就绝不能硬写方法论论文去撞 CoRL/RSS，而必须一开始就切换赛道定位为高质量基准/审计/缩放律工作（`Factory`、`DaXBench`、`ManiPhysicsBench`、`Imitation Policies Fail Between Contacts`）（判断）。

---

## 四、提升到顶会水平的 3 条具体故事线

> 结合 2026-12-06 核验的会议窗口期（RSS 2027 第一阶段已于 2026-12-04 截止；后续核心窗口依次为 **IROS 2027 [往年约 3 月]**、**NeurIPS 2027 / CoRL 2027 [往年约 5 月]**、**ICRA 2028 / ICLR 2028 [往年约 9 月]**），以下给出 3 条不同资源门槛、均具备冲刺顶会潜力的升级故事线：

### 故事线 A（推荐主路线 — 方法 + 低成本真机闭环）：*跨未知刚度与遮挡的“形变约束型”柔顺装配 VLA*
- **核心创新点**：
  1. **物理可辨识的问题设定**：聚焦“**外观相同但弯曲刚度未知（跨 3–5 倍）、且存在局部遮挡**”的弱刚性结构构件（弹性梁、薄板、薄壁舱门）接触装配，要求同时满足**装配到位公差**与**全过程最大弹性变形/内力安全红线**（避免压屈与锁入残余应力，呼应 `Guo et al. Aeronautical Thin-Walled Assembly`、`Wen et al. Composite Fuselage Virtual Assembly`）。
  2. **力-位移历史驱动的“形变模态 + 刚度新息”在线编码器（$z_t$）**：借鉴 `RMA`、`FORM` 与 `TacInno`，在仿真 FEM（SOFA/Isaac 交叉标定）特权监督下，让轻量时序编码器从 $(F_{t-k:t}, x_{t-k:t})$ 联合视觉实时估计低维物理模态形变坐标与剩余安全裕度 $\hat{z}_t$（而非高维逐节点预测，避免 `VIRDO++` 0.7 s 延迟）。
  3. **VLM 后注入 + 变柔顺动作专家 + 推理期形变安全筛选**：解冻 SmolVLA 视觉编码器，在 VLM 后用单/少物理 token + FiLM 注入 Flow Matching Action Expert（借鉴 `TA-VLA`、`FiLM-VLA`），动作端输出“目标位姿 + 各向异性柔顺刚度”（借鉴 `ACP`、`CompVLA`、`ForceVLA2`），并在推理期利用 $\hat{z}_t$ 对 Flow Matching 采样出的多个候选动作块做**形变安全约束筛选**（借鉴 `Visual Predicted Force`、`PhysVLA`），让显式形变表征 $z_t$ 因果主导安全决策。
- **为什么有新意（精确对照）**：
  - 相对 `ForceVLA2`（CVPR 2026）/`CompVLA`（CoRL 2026）/`TA-VLA`（CoRL 2025）/`FM-VLA`（2026）：攻克其未触及的**弱刚性构件双柔顺耦合装配**与**未知刚度跨模态形变约束**；
  - 相对 `VIRDO++`（CoRL 2022）/`NDCF`（RSS 2023）：将视力形变估计从 1.4 Hz 离线/开环感知推进到 **20–50 Hz 高频闭环 VLA 柔顺装配**；
  - 相对 `FORTH`（2026）/`TacInno`（2026）：显式回应代理-控制脱节问题，以推理期筛选 + 反事实探针证明 $z_t$ 的因果效力。
- **必需实验（含 Baseline 与消融）**：
  - 仿真（3 类递进任务 × 5 档刚度 × 遮挡/无遮挡）+ **真机 7-DoF 机械臂（如 Franka FR3 / UR5e）+ 腕部 6D F/T + 同色涂装不同厚度弹性钢片/铝板/亚克力薄板对接工装 + 动捕或高速侧视 ArUco 测真实弯曲挠度**（每条件 $\ge 20$ trials）；
  - 必比基线与六维消融矩阵（见第五节），特别报告 **Task SR vs Deformation-Safe SR**、跨未见刚度零样本泛化、以及推理期 `force-off` / 反事实力探针曲线与 `MetricBridge` 式真值替换归因实验。
- **主要风险**：需要建设一套哪怕紧凑但可靠的真机弱刚性测试台及真机形变标定手段；双边/柔顺遥操作示教采集有一定工程量（可参考 `FACTR` 或 `Residual Compliant Policy` 减少真机示教数）（判断）。
- **最适合目标顶会**：**CoRL 2027（若 2027 年 5 月前真机可成型）** 或 **ICRA 2028（2027 年 9 月，时间最充裕且极其契合工业装配主题）**（判断）。

### 故事线 B（无真机条件下的纯仿真破局路线 — 基准 + 审计 + 实证规律）：*DeformAssemblyBench：面向弱刚性结构装配的物理审计基准与力-形变评测*
- **核心创新点**：
  1. **填补行业基准空白**：当前 `NIST ATB` / `LABIT` / `Factory` 偏刚体，`FabricBench` / `ClothDojo` / `SoftGym` 偏布料，`ManiPhysicsBench` 仅做后验抓持评估——**全球尚无面向弱刚性薄板/梁/卡扣/舱门接触装配的标准化物理基准**（`NIST ATB`、`LABIT`、`FabricBench`、`ManiPhysicsBench`）。
  2. **物理严格校验 + 接触伪影审计管线**：用 `SOFA` / 商业 FEM / 解析解（Euler–Bernoulli 与 Kirchhoff–Love 薄板解）加少量实物弯折力学曲线对标标定 GPU 高并发仿真环境（如 **Isaac Lab + Newton/Warp** 或 **FLASH**），并内置类似 `SimuGuard` 的接触穿透/非物理弹飞审计器，发布 6–8 项弱刚性装配任务与多模态数据集（RGB + 6D F/T 历史 + 全场 FEM 形变与应力真值）。
  3. **大规模跨策略评测与物理可辨识规律**：统一评测 8–10 种代表性策略（`Diffusion Policy`、`RDP`、`SmolVLA`、`π0`、`ForceVLA`、`TA-VLA`、`CompVLA`、以及我们提出的形变条件化柔顺强基线），定量揭示当前 VLA 在“任务成功 vs 形变安全成功”上的巨大鸿沟、视觉解冻/力历史窗口长度/刚度变化下的失败规律（类似 `FabricBench`、`Imitation Policies Fail Between Contacts`、`When Does a Small VLA Pay Off?`）。
- **为什么有新意（精确对照）**：
  - 相对 `FabricBench`（2026）与 `DaXBench`（ICLR 2023 Oral）：首次把接触驱动高保真可变形基准从“织物/塑形”推进到**带弯曲刚度、装配公差与内力约束的工程薄壁构件装配**；
  - 相对 `ManiPhysicsBench`（2026）：从后验静态刚体夹持判伤升级为**全闭环连续体形变耦合接触装配基准**；
  - 相对 `SimuGuard`（2026）：把接触伪影审计推进到刚-柔薄壁耦合仿真。
- **必需实验**：物理标定误差表（仿真 vs 解析解 vs 3–5 根廉价实物薄片静态压弯测力曲线）、审计前后接触伪影率、8+ 策略 × 多刚度 × 遮挡/扰动的系统评测表、以及至少 1 组简化真机排序一致性校验（哪怕只做 3 个策略的真机难度相关性，参见 `FabricBench` 的 Spearman $\rho=0.94$）。
- **主要风险**：工程量集中在搭建稳定、快速且经得起审稿人苛刻力学挑刺的 GPU 刚-柔耦合仿真环境（避开 `SimuGuard` 指出的 PhysX 薄壁误穿透雷区）；且纯基准论文对开源代码、文档、可复现性要求极高（判断）。
- **最适合目标顶会**：**NeurIPS 2027 Datasets & Benchmarks Track（往年 5 月）**、**CoRL 2027** 或 **ICLR 2028（往年 9 月）**（判断）。

### 故事线 C（极客物理表征路线 — 显式物理接口 + 跨刚度零样本迁移）：*Physics-Grounded Modal-Force Interface for Weakly-Rigid Assembly*
- **核心创新点**：
  1. **把 `MetricBridge`（2026）与 `FORM`（2026）/`HermiteTwin`（2026）的思想嫁接到弱刚性 VLA**：保留预训练 VLM 完全冻结（极低可训练参数量），但不在黑盒特征里瞎拼力向量，而是构建一个**具备严格物理量纲的中间状态接口**——由“力-位移历史弱形式刚度辨识器 + 粗壳/低阶模态形变估计器”实时输出可解释物理状态（刚度估计 $\hat{E}$、前 $m$ 阶弯曲模态幅值 $q_{1:m}$、接触点位置与峰值应变比），再喂给极轻量的跨刚度柔顺流匹配策略。
  2. **核心卖点从“精度提高几个点”升格为“极低参数量 + 跨 5–10 倍未见刚度零样本泛化 + 逐分量可解释失败归因”**：直接复刻 `MetricBridge` 的逐分量真值替换诊断实验，精准量化“装配失败到底有多少来自视觉位姿、多少来自刚度未知、多少来自模态形变估计误差”（`MetricBridge`、`FORM`、`Flexibility-Aware Manipulation`）。
- **为什么有新意（精确对照）**：
  - 相对 `MetricBridge`（2026）：把刚体 6D 位姿物理接口拓展到**连续体弹性模态 + 在线刚度辨识物理接口**；
  - 相对 `FORM`（2026）与 `HermiteTwin`（2026）：摒弃 2–5 秒离线辨识或耗时优化，用神经网络摊销（amortized）物理特征实现高频实时闭环并与语言条件策略结合；
  - 相对 `HapticVLA` / `MIM-VLA`（2026）：摆脱黑盒特征微调，在 3×–10× 未见材料刚度与换用不同机械臂/薄板尺寸时具备强外推能力。
- **必需实验**：跨刚度外推曲线（训练刚度 $[E_1, E_2]$，测试外推至 $0.3 E_1$ 与 $3 E_2$）、逐分量真值替换因果归因表、与端到端黑盒力觉 VLA（`TA-VLA` / `ForceVLA` 复现）的小样本（20/50 条示教）和 OOD 刚度对比，以及至少一套真机跨材质薄板验证。
- **主要风险**：若复杂二维异形舱门的非线性多点接触难以用低阶正交模态干净表达，则显式物理接口可能像 `cRVAE Full-Shape Estimation` 一样产生建模失配瓶颈（`cRVAE Full-Shape Estimation`）（判断）。
- **最适合目标顶会**：**RSS 2028**、**CoRL 2027** 或 **ICLR 2028**（理论品味与物理可解释性极受 RSS / CoRL 偏爱）（判断）。

---

## 五、必须对比的 Baseline 与必须使用/构建的 Benchmark

### 1. 必比 Baseline 清单（按审稿人必问问题分组）

| 分组 | 必比 Baseline | 该 Baseline 用于回答审稿人的哪个关键问题 |
| --- | --- | --- |
| **底座必要性对照** | 1. **纯视觉 SmolVLA-450M**（同时报告默认冻结视觉 vs **解冻视觉**两版，`SmolVLA`、`When Does a Small VLA Pay Off?`）<br>2. **带力历史的 `Diffusion Policy` / `RDP`**（`Diffusion Policy`、`Reactive Diffusion Policy / RDP`） | “解冻视觉后纯视觉够不够？”以及“窄域任务下为什么不用从零训练的加力扩散策略，非要用 450M VLA？” |
| **主流力觉 VLA 竞争基线** | 3. **`ForceVLA`**（单帧力 + VLM 后 FVLMoE，有开源代码，适配同底座或 $\pi_0$）<br>4. **`TA-VLA` 风格基线**（力历史 MLP 压为单 token 注入动作专家，无形变表征，`TA-VLA`）<br>5. **`ForceVLA2` / `CompVLA` / `ACP` 风格变柔顺基线**（单帧力 + 混合力位/变刚度输出，无形变表征）<br>6. **SmolVLA 轻改造基线**（`FiLM-VLA` 调制 或 `VT-Bridge` 残差适配） | “相比 2025–2026 SOTA 力觉 VLA，你们的显式形变表征 $z_t$ 和弱刚性机制到底带来了多少超越‘单帧力 MoE / 纯力历史 / 刚体变柔顺’的真增量？” |
| **显式表征与输入因果消融** | 7. **端到端无形变监督版**（完全同架构+同力历史，仅去掉 $z_t$ 监督与推理期形变约束）<br>8. **单帧力 `D1-single`**（输入 $F_t$ 而非历史 $F_{t-k:t}$）<br>9. **时序打乱 `D2-shuffle`** + **随机噪声 `D2-noise`** + **推理期 `force-off` & 反事实力探针**（`TacInno`、`FiLM-VLA`、`FM-VLA`）<br>10. **特权形变真值上界 Oracle**（`MetricBridge` 逐分量真值替换） | “形变表征 $z_t$ 到底有没有因果作用？”“力‘历史’到底是不是真的胜过单帧力？”“模型有没有偷看历史长度捷径或默默忽略力通道？” |

### 2. 必须使用或构建的 Benchmark

1. **必须自建的核心 Benchmark — 弱刚性结构构件接触装配套件（仿真 + 缩比真机同构）**：
   - 因现有公开基准完全空白（见脉络三第四节与脉络五第四节），必须自建至少 **3–4 项递进弱刚性装配任务**（如：① 柔性梁/耳片带初始偏心插槽；② 弹性薄板与刚性骨架/曲框贴合消隙；③ 薄壁柔性舱门盲区滑入弹性卡扣锁紧），设置 **同外观多刚度（未知 $E$）+ 局部视觉遮挡 + 初始几何偏差**，严格同时汇报 **Task Success Rate**、**Deformation-Safe Success Rate（形变与接触力均不越红线）**、**峰值接触力/弯矩**与**全过程形变估计 RMSE / 最大偏差**（`ManiPhysicsBench`、`Delicate Snap-Fit Dual-Arm`、`Guo et al. Aeronautical Thin-Walled Assembly`）。
2. **可选辅助公开基准（用于证明通用性不退化）**：
   - 仿真通用物理安全校验：引入 **`ManiPhysicsBench` 的薄壁容器变形轴**（2610.02802）检验通用力敏无损能力；
   - 工业装配真机对照：若具备硬件条件，补充 1–2 项 **`NIST ATB`** 标准卡扣/柔性插装子任务，建立与主流工业装配社区的公共锚点（`NIST ATB`、`Funnel Peg-in-Hole`）。

---

## 六、三档总体结论

| 决策档位 | 审稿人预测结果 | 核心理由与支撑文献 |
| --- | --- | --- |
| **第一档：按 `docs/IDEA.md` 原方案（v0）直接执行** | **大概率直接拒稿（CoRL / RSS / ICRA 录用概率极低，<10%）**（判断） | 触发四重致命雷区：（1）纯 SOFA 仿真无真机且渲染/并发落后（`LapGym / sofa_env`、`FLASH`、`PhysReader`、`SimuGuard`）；（2）仅用裸笛卡尔位姿输出 $a_t \in \mathbb{R}^7$ 落后于 2026 变柔顺/混合力位范式（`ForceVLA2`、`Wrench-ACT`、`CompVLA`）；（3）任务定义模糊且定刚度悬臂梁无法区分“力历史 vs 单帧力”（`TA-VLA`、`FM-VLA`、`FORM`）；（4）单一 D2 均值对照与训练期形变辅助损失无法回应 2026 因果审计质疑（`FORTH`、`TacInno`、`FiLM-VLA`）。 |
| **第二档：按故事线 A（有真机条件）或故事线 B / C（视真机与算力条件）重构后推进** | **具备真实的 CoRL / ICRA / NeurIPS(D&B) / RSS 冲击力（中上胜算，强烈推荐）**（判断） | 四向交叉点“**弱刚性工程结构构件接触装配 × 力-位移历史在线模态形变/刚度估计 × 形变安全约束柔顺 VLA**”经系统核查确属**真实存在且具明确航空/工业痛点的空白**（`SL-01`、`SL-02`、`SL-24`、`Guo et al. Aeronautical Thin-Walled Assembly`、`VIRDO++`、`ForceVLA2`）。只要补齐**物理不可辨识工况（未知刚度/遮挡）+ 变柔顺输出 + 推理期形变约束 + 严谨因果消融 + 缩比真机验证（或升级为完整审计级 GPU 基准）**，就能避开 2026 刚体力觉 VLA 红海，形成清晰、差异化且可延续成系列工作的顶会故事。 |
| **第三档：建议换方向的明确触发条件** | **满足下列任一硬约束时应果断止损换题**（判断） | （1）既**完全无法获得任何 6/7-DoF 机械臂 + 6D F/T 传感器的真机测试条件**，又**无力投入工程人力搭建高并发 GPU 刚-柔耦合基准（仅能勉强在单机 CPU 跑 SOFA 简单悬臂梁）**；（2）或团队仅打算做“纯软件调包 SmolVLA + 拼 6D 力历史跑通简单仿真”，不愿深挖连续体形变模态可观性与柔顺控制耦合——该方向在 2026 下半年已彻底红海化，不如尽早转向其他差异化方向。 |
