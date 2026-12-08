# 译文校对记录：2026-ForceVLA2

- **原论文标题**：ForceVLA2: Unleashing Hybrid Force-Position Control with Force Awareness for Contact-Rich Manipulation
- **官方原文链接**：https://arxiv.org/abs/2603.15169
- **核对版本**：arXiv:2603.15169v1
- **校对脚本**：`scripts/check_translation.py`（随机种子 `3845466417`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 84 段 vs 中文 84 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 242 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 17 个，显式编号 17 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 7 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 8 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 导纳控制 | 1 | 1 | ✅ |
| 流匹配 | 2 | 2 | ✅ |
| 本体状态 | 12 | 12 | ✅ |
| 末端执行器 | 6 | 6 | ✅ |
| 真值 | 2 | 2 | ✅ |
| 遥操作 | 3 | 3 | ✅ |
| 消融 | 7 | 7 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:32`）

> **[EN]** We define the ground truth for the subtask transition probability as the joint event that these quantities satisfy their respective progress conditions. Given observed values $(\theta,l,f)$ and assuming
$\Theta\sim\texttt{Beta}(\alpha,1)$,
$L\sim\texttt{Exponential}(\lambda)$,
$F\sim\texttt{Uniform}(n,m)$,
we calculate the subtask transition probability $\hat{s}_{t}$ as follows:

**[ZH]** 我们将子任务切换概率的真值定义为上述物理量同时满足各自进度条件的联合事件概率。给定观测值 $(\theta,l,f)$，并假设 $\Theta\sim\texttt{Beta}(\alpha,1)$、$L\sim\texttt{Exponential}(\lambda)$、$F\sim\texttt{Uniform}(n,m)$，则子任务切换概率 $\hat{s}_{t}$ 计算如下：

- **人工逐句核对结论**：通过（无需修订）。逐句核对了两个核心句子：第一句将 `ground truth` 严格译为“真值”（首次英文标注已见紧邻前段 `PAIR:31`），`joint event` 在概率定义语境下译为“联合事件概率”准确流畅；第二句完整保留了观测三元组 $(\theta,l,f)$、三个分布假设 $\Theta\sim\texttt{Beta}(\alpha,1)$、$L\sim\texttt{Exponential}(\lambda)$、$F\sim\texttt{Uniform}(n,m)$ 以及目标符号 $\hat{s}_{t}$，无漏译、误译或符号篡改。

### 抽检段 2（原编号 `PAIR:37`）

> **[EN]** **Hardware and sensor setup.**
Demonstrations were collected using a 7-DOF Flexiv Rizon 4s robotic arm equipped with a DH Robotics AG-95 adaptive gripper. Visual observations were acquired from three RGB cameras: two static third-person views (Intel RealSense D455, 1280×720 @ 30 fps) and one wrist-mounted egocentric view (Intel RealSense D435, 640×480 @ 30 fps), as shown in fig. 4. A 6D force/torque sensor attached to the end-effector recorded interaction forces at 300 Hz, while the robot joint states and end-effector (EE) 6D poses were logged synchronously. All visual streams were resized to 480×640 resolution, normalized, and timestamp-synchronized prior to storage.

**[ZH]** **硬件与传感器配置。** 示教数据采用一台配备 DH Robotics AG-95 自适应夹爪的 7 自由度（7-DOF）Flexiv Rizon 4s 机械臂进行采集。视觉观测来自三台 RGB 相机：两台固定第三人称视角相机（Intel RealSense D455，1280×720 @ 30 fps）和一台腕部第一人称视角相机（Intel RealSense D435，640×480 @ 30 fps），如图 4 所示。安装在末端执行器上的六维（6D）力/力矩传感器以 300 Hz 频率记录交互力，同时同步记录机器人关节状态与末端执行器（EE）6D 位姿。所有视觉图像流在存储前均统一缩放至 480×640 分辨率，并进行归一化与时间戳同步。

- **人工逐句核对结论**：经人工复核修订后通过。复核时发现初版译文对原文中的硬件品牌 `DH Robotics` 与 `Flexiv` 额外补充了中文译名“大寰机器人”“非夕”，且将 `6D force/torque sensor` 仅译为“6D 力/力矩传感器”。现已回修 JSON 并重编译：① 删除原文未提及的中文厂商名，直接保留 `DH Robotics AG-95` 与 `Flexiv Rizon 4s` 以杜绝任何增补；② 将传感器改译为“六维（6D）力/力矩传感器”以贴合《17 术语表》“六维力传感器”译名同时保留 `6D`。其余全部 16 处硬件型号、分辨率、帧率与频率数值（`7-DOF`、`Rizon 4s`、`AG-95`、`D455`、`1280×720 @ 30 fps`、`D435`、`640×480 @ 30 fps`、`图 4`、`300 Hz`、`6D`、`480×640`）核对无误。

### 抽检段 3（原编号 `PAIR:61`）

> **[EN]** The observability matrix for this system has full rank since both $\mathbf{p}_{e}$ and $\mathbf{f}$ are directly measured through vision and force sensors. However, the controllability analysis reveals a fundamental limitation. The controllability matrix for the augmented state $\mathbf{z}=[\mathbf{p}_{e}^{T},\mathbf{f}^{T}]^{T}\in\mathbb{R}^{12}$ is:

**[ZH]** 由于 $\mathbf{p}_{e}$ 与 $\mathbf{f}$ 均由视觉与力传感器直接测量，该系统的可观性矩阵满秩。然而，可控性分析揭示了一个根本局限。针对增广状态 $\mathbf{z}=[\mathbf{p}_{e}^{T},\mathbf{f}^{T}]^{T}\in\mathbb{R}^{12}$，其可控性矩阵为：

- **人工逐句核对结论**：经人工复核微调后通过。初版第一句将 `are directly measured through vision and force sensors` 译为“均可通过视觉和力传感器直接测量”，语义略偏可能性而非客观陈述；现已回修为“均由视觉与力传感器直接测量”，更忠实于原文时态与事实语气。`observability matrix` 严格译为“可观性矩阵”（与《17 术语表》一致），增广状态定义 $\mathbf{z}=[\mathbf{p}_{e}^{T},\mathbf{f}^{T}]^{T}\in\mathbb{R}^{12}$ 及维度 `12` 完整保留。

### 抽检段 4（原编号 `PAIR:69`）

> **[EN]** To quantify this enhancement, we define the effective controllability index:

**[ZH]** 为量化这一提升，我们定义有效可控性指标：

- **人工逐句核对结论**：通过（无需修订）。单句结构简洁准确，“effective controllability index” 译为“有效可控性指标”符合控制论中文表达习惯，与紧随其后的式 (17) 衔接自然。

### 抽检段 5（原编号 `PAIR:70`）

> **[EN]** where $\mathcal{R}$ is the reachable set and $\mathcal{Z}$ is the task space. For position-only control, $\kappa_{\text{position-only}}=6/12=0.5$, indicating that only 50% of the task space dimensionality is controllable. With Foca-VLA and a well-trained policy, the reachable set expands significantly as the policy learns to exploit the learned environment model, leading to $\kappa_{\text{FocaVLA}}\to\kappa_{\text{max}}$, where $\kappa_{\text{max}}$ depends on the richness of the training data and the physical constraints of the task.

**[ZH]** 其中 $\mathcal{R}$ 为可达集，$\mathcal{Z}$ 为任务空间。对于纯位置控制，$\kappa_{\text{position-only}}=6/12=0.5$，表明任务空间中仅有 50% 的维度是可控的。借助 Foca-VLA 以及训练充分的策略，随着策略学会利用所习得的环境模型，可达集显著扩大，使得 $\kappa_{\text{FocaVLA}}\to\kappa_{\text{max}}$，其中 $\kappa_{\text{max}}$ 取决于训练数据的丰富程度以及任务的物理约束。

- **人工逐句核对结论**：通过（无需修订）。逐句核对了三句表述及全部符号与数值：$\mathcal{R}$、$\mathcal{Z}$、$\kappa_{\text{position-only}}=6/12=0.5$、`50%`、$\kappa_{\text{FocaVLA}}\to\kappa_{\text{max}}$ 与 $\kappa_{\text{max}}$ 均 100% 原样保留；原文附录遗留的早期命名 `Foca-VLA` 如实保留（首次出现已在 `PAIR:68` 加注说明即 ForceVLA2），限定条件“取决于训练数据的丰富程度以及任务的物理约束”无遗漏。
