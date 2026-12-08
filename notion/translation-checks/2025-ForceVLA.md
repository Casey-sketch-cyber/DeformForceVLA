# 译文校对记录：2025-ForceVLA

- **原论文标题**：ForceVLA: Enhancing VLA Models with a Force-aware MoE for Contact-rich Manipulation
- **官方原文链接**：https://arxiv.org/abs/2505.22159
- **核对版本**：arXiv:2505.22159v3
- **校对脚本**：`scripts/check_translation.py`（随机种子 `707562647`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 67 段 vs 中文 67 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 206 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 0 个，显式编号 0 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 7 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 19 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 动作块 | 2 | 2 | ✅ |
| 流匹配 | 1 | 1 | ✅ |
| 本体状态 | 6 | 6 | ✅ |
| 力旋量 | 2 | 2 | ✅ |
| 末端执行器 | 2 | 2 | ✅ |
| 遥操作 | 3 | 3 | ✅ |
| 消融 | 4 | 4 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:4`）

> **[EN]** Building on this progress, OpenVLA [9] introduced Vision-Language-Action (VLA) models to bridge perception and control for real-world robotic manipulation. By leveraging VLM-based encoders, these models demonstrate strong performance in semantic grounding, language following, and zero-shot generalization. $\pi_{0}$ [10] further enhances this framework using stronger VLM backbones [11] and flow-based action generation, showing that pretrained multimodal VLA models can acquire robust physical-world priors and can be fine-tuned efficiently with only a few demonstrations.

**[ZH]** 在这一进展的基础上，OpenVLA [9] 提出了视觉–语言–动作（VLA）模型，为真实世界机器人操作架起了感知与控制之间的桥梁。借助基于 VLM 的编码器，此类模型在语义落地（semantic grounding）、语言指令遵循以及零样本（zero-shot）泛化方面均表现出色。$\pi_{0}$ [10] 进一步引入更强的 VLM 主干网络 [11] 与基于流的动作生成机制，对该框架加以增强，表明预训练多模态 VLA 模型能够习得稳健的物理世界先验，并仅凭少量示教即可实现高效微调（fine-tune）。

- **人工逐句核对结论**：✅ 逐句核对通过。核实公式符号 $\pi_{0}$ 及文献引用 `[9]`、`[10]`、`[11]` 全部保留无误；`Vision-Language-Action (VLA)`、`VLM-based encoders`、`zero-shot generalization` 与 `fine-tuned` 译法均与《17 术语表》一致，“语义落地（semantic grounding）”与“基于流的动作生成机制”准确传达原文含义，无漏译或语义偏移。

### 抽检段 2（原编号 `PAIR:28`）

> **[EN]** We trained ForceVLA using approximately 50 expert demonstrations per task. Evaluation was conducted over 20 trials each for the insertion and pumping tasks, 10 trials for the more time-consuming whiteboard task, and 15 trials for the cucumber peeling task, each involving 15 peeling strokes. Success was defined by task-specific criteria such as complete insertion, effective wiping motion, or substantial cumulative peel coverage. These tasks were designed to rigorously probe ForceVLA’s capacity to model and control complex, uncertain dynamics through the integration of vision, language, and force modalities.

**[ZH]** 我们对每项任务使用约 50 条专家示教轨迹训练 ForceVLA。评测环节中，各项插装任务与按压瓶泵任务均各测试 20 个回合，耗时更长的擦拭白板任务测试 10 个回合，削黄瓜皮任务测试 15 个回合（每回合包含 15 次削皮行程）。任务成功与否依据各任务专属标准判定，例如完全插合、有效擦拭运动或可观的累计削皮覆盖度。这一系列任务旨在严格检验 ForceVLA 通过融合视觉、语言与力觉模态来建模并控制复杂不确定动力学的能力。

- **人工逐句核对结论**：✅ 修订后逐句核对通过。核实全部 5 处关键实验规模数值（约 50 条示教、20 回合、10 回合、15 回合、每回合 15 次削皮行程）100% 准确；复核时发现初稿“插装类任务与按压瓶泵任务各测试 20 个回合”易误解为两项插装任务合计 20 回合，已将 `20 trials each for the insertion and pumping tasks` 回修为“各项插装任务与按压瓶泵任务均各测试 20 个回合”，消除数量歧义并重跑装配与自动检查通过。

### 抽检段 3（原编号 `PAIR:37`）

> **[EN]** Figure 6: Variants of generalization settings used in our experiments. (a–b) Different object geometries; (c) variation in socket height; (d) partial visual occlusion; (e) unstable socket conditions. These scenarios evaluate robustness under diverse physical and perceptual perturbations.

**[ZH]** **[见原文第 7 页图 6]** 图 6：实验中使用的各类泛化测试场景变体。（a–b）不同的物体几何形状；（c）插座高度变化；（d）局部视觉遮挡；（e）不稳定插座条件。这些场景用于评估模型在多种物理与感知扰动下的鲁棒性。

- **人工逐句核对结论**：✅ 逐句核对通过。核实原图页码占位符（第 7 页图 6）及子图编号 `(a–b)`、`(c)`、`(d)`、`(e)` 与英文图注逐项严格对应；注：原文图注 `(c)` 写为 `variation in socket height`（译为“插座高度变化”），与第 5.3 节正文所述的瓶子初始高度略有出入，译文严格忠于原图注文字，未擅自篡改，相关出入已在精读笔记中单独指出。

### 抽检段 4（原编号 `PAIR:40`）

> **[EN]** To validate the architectural design of *ForceVLA*, particularly the integration of force feedback, we conducted comprehensive ablation studies shown in Table 3. We compared early, late, and our proposed fusion strategy. Early fusion methods, such as “linear before VLM” and “MoE before VLM,” which inject force data prior to the visual-language model (VLM), significantly degraded performance. Notably, the MoE-based early fusion failed entirely (0% success rate), highlighting that altering the input representations of a pretrained VLM disrupts its learned feature distributions and undermines its capacity to process visual-linguistic signals effectively.

**[ZH]** 为验证 *ForceVLA* 的架构设计（特别是力反馈的集成方式），我们开展了全面的消融实验，结果见表 3。我们对比了早期融合、晚期融合与本文提出的融合策略。在视觉–语言模型（VLM）之前注入力数据的早期融合方法（如“VLM 前线性投影（linear before VLM）”与“VLM 前 MoE 融合（MoE before VLM）”）显著拉低了性能。值得注意的是，基于 MoE 的早期融合彻底失败（成功率为 0%），这凸显出改动预训练 VLM 的输入表征会破坏其已习得的特征分布，并削弱其有效处理视觉–语言信号的能力。

- **人工逐句核对结论**：✅ 修订后逐句核对通过。核实 `Table 3`、`0%` 及核心术语 `ablation studies`（译为“消融实验”）准确无误；复核时发现初稿省略了两个消融变体的英文原名，与表 3 及下段“VLM 后直接拼接（concatenate after VLM）”的标注风格不统一，已将“VLM 前线性投影”“VLM 前 MoE 融合”补标英文原名 `（linear before VLM）` 与 `（MoE before VLM）`，确保全文变体名称严格对照并重跑自动检查通过。

### 抽检段 5（原编号 `PAIR:43`）

> **[EN]** Figure 7: Trajectory visualizations across tasks and conditions. (a) USB insertion, (b) bottle pumping, and (c) plug insertion under stable and unstable socket conditions. Each sequence illustrates how ForceVLA adapts its actions in response to contact dynamics, retrying or adjusting pose when failures occur, ultimately achieving successful task completion.

**[ZH]** **[见原文第 9 页图 7]** 图 7：跨任务及不同条件下的轨迹可视化。（a）插入 U 盘，（b）按压瓶泵，以及（c）稳定与不稳定插座条件下的插入插头。每组序列均展示了 ForceVLA 如何响应接触动力学动态调整动作，在遭遇失误时主动重试或修正位姿，最终成功完成任务。

- **人工逐句核对结论**：✅ 逐句核对通过。核实原图页码占位符（第 9 页图 7）与三项任务子图编号 `(a)`、`(b)`、`(c)` 完整对应；`contact dynamics`、`retrying or adjusting pose when failures occur` 等关键短语翻译准确自然，未遗漏任何限定条件。
