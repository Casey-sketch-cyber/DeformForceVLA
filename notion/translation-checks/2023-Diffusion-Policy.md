# 译文校对记录：2023-Diffusion-Policy

- **原论文标题**：Diffusion Policy: Visuomotor Policy Learning via Action Diffusion
- **官方原文链接**：https://arxiv.org/abs/2303.04137
- **核对版本**：arXiv:2303.04137v5
- **校对脚本**：`scripts/check_translation.py`（随机种子 `2711946122`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 153 段 vs 中文 153 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 409 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 11 个，显式编号 9 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 7 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 18 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 扩散策略 | 61 | 61 | ✅ |
| 本体状态 | 2 | 2 | ✅ |
| 末端执行器 | 7 | 7 | ℹ️ 见上下文 |
| 行为克隆 | 9 | 9 | ✅ |
| 模仿学习 | 1 | 1 | ✅ |
| 遥操作 | 4 | 4 | ✅ |
| 消融 | 4 | 4 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:9`）

> **[EN]** We systematically evaluate Diffusion Policy across **15** tasks from **4** different benchmarks [14, 17, 33, 48] under the behavior cloning formulation. The evaluation includes both simulated and real-world environments, 2DoF to 6DoF actions, single- and multi-task benchmarks, and fully- and under-actuated systems, with rigid and fluid objects, using demonstration data collected by single and multiple users.

**[ZH]** 我们在行为克隆（behavior cloning）范式下，对来自 **4** 个不同基准测试 [14, 17, 33, 48] 的 **15** 项任务系统地评测了扩散策略。评测涵盖仿真与真实世界环境、2DoF 到 6DoF 动作、单任务与多任务基准、全驱动与欠驱动系统、刚体与流体对象，以及由单一用户和多位用户采集的示教数据。

- **人工逐句核对结论**：逐句核对 2 句英文原句。核实核心数值与引用 `**15**`、`**4**`、`[14, 17, 33, 48]`、`2DoF`、`6DoF` 全部准确保留；规范术语 `behavior cloning` 首次出现已标注“行为克隆（behavior cloning）”，`Diffusion Policy` 统一译为“扩散策略”，“fully- and under-actuated systems”准确译为“全驱动与欠驱动系统”。复核修订：将初稿中“2DoF 到 6DoF 动作空间”改回更忠实于原文 `actions` 的“2DoF 到 6DoF 动作”，避免无端增补“空间”一词。

### 抽检段 2（原编号 `PAIR:95`）

> **[EN]** The sauce pouring task requires the robot to remain stationary for a period of time to fill the ladle with viscous tomato sauce. The resulting idle actions are known to be challenging for behavior cloning algorithms and therefore are often avoided or filtered out. Fine adjustments during pouring are necessary during sauce pouring to ensure coverage and to achieve the desired shape.

**[ZH]** 酱料舀倒任务要求机器人在原位停留一段时间，以使黏稠的番茄酱装满汤勺。由此产生的空闲动作对行为克隆算法向来极具挑战，因此通常会被回避或过滤剔除。此外，在倾倒过程中还必须进行精细微调，以确保覆盖面积并达到期望形状。

- **人工逐句核对结论**：逐句核对 3 句英文原句。术语 `idle actions`（空闲动作）、`behavior cloning`（行为克隆）与前文（第 4.3 节）译名完全一致；原句 3 中存在重复语病（`during pouring ... during sauce pouring`），中文已自然顺译且不漏任何限定语义。复核修订：将初稿中的“粘稠”规范为现代汉语学术标准用字“黏稠”，并将“确保覆盖范围与期望形状”润色为更贴合原文 `ensure coverage and to achieve the desired shape` 的“确保覆盖面积并达到期望形状”。

### 抽检段 3（原编号 `PAIR:131`）

> **[EN]** We found Diffusion Policy to outperform LSTM-GMM Mandlekar et al. (2021) at every training dataset size, as shown in Fig. 15.

**[ZH]** 如图 15 所示，我们发现在每一种训练数据集规模下，扩散策略的表现均优于 LSTM-GMM Mandlekar et al. (2021)。

- **人工逐句核对结论**：逐句核对单句。核实图号 `Fig. 15`（图 15）、基线名 `LSTM-GMM` 与作者年份引用 `Mandlekar et al. (2021)` 完整无误；`at every training dataset size` 准确译为“在每一种训练数据集规模下”，`Diffusion Policy` 统一译为“扩散策略”。无需修订，通过。

### 抽检段 4（原编号 `PAIR:139`）

> **[EN]** The evaluation episodes are terminated by moving the spoon upward (away form the dough) for 0.5 seconds, or when the operator deems the policy’s behavior is unsafe.

**[ZH]** 当勺子向上移动（远离面饼）持续 0.5 秒，或操作员判定策略行为不安全时，评测回合即告终止。

- **人工逐句核对结论**：逐句核对单句。核实关键阈值 `0.5 seconds`（0.5 秒）与两项并行终止条件（“勺子向上远离面饼持续 0.5 秒”或“操作员判定不安全”）均无漏译；原文括号内拼写笔误 `away form the dough`（应为 `from`）已结合上下文准确译为“远离面饼”。无需修订，通过。

### 抽检段 5（原编号 `PAIR:149`）

> **[EN]** The operator uses a SpaceMouse or VR controller input device(s) to control the robot’s end effector(s), and the grippers are controlled by a trigger button on the respective device. Tele-op and learned policies run at 10Hz, and the mid-level controller runs around 1kHz. Desired end effector pose commands are interpolated by the mid-level controller. This station has 2 realsense D415 RGBD camera streaming VGA RGB images at 30fps, which are downsampled to 320x240 at 10fps as input to the learned policies.

**[ZH]** 操作员使用 SpaceMouse 或 VR 控制器输入设备来操控机器人的末端执行器（单臂或双臂），夹爪则由对应设备上的扳机键控制。遥操作与所学策略均以 10Hz 运行，中层控制器运行频率约 1kHz，期望末端执行器位姿指令由中层控制器进行插值。该工作站配备 2 台 RealSense D415 RGBD 相机，以 30fps 传输 VGA RGB 图像流，随后降采样至 10fps、320x240 分辨率作为所学策略的输入。

- **人工逐句核对结论**：逐句核对 4 句英文原句。核实全部硬件与频率参数：`10Hz`、`1kHz`、`2` 台、`D415`、`30fps`、`VGA RGB`、`320x240`、`10fps` 全部精确无误；规范术语 `end effector`（末端执行器）、`Tele-op`（遥操作）严格符合术语表。复核修订：将初稿中 `end effector(s)` 补充细化为“机器人的末端执行器（单臂或双臂）”以忠实体现单双臂复用语境；将两处“学习策略”修订为更精准对应 `learned policies` 的“所学策略”；将 `streaming VGA RGB images` 由“采集”修订为“传输”。
