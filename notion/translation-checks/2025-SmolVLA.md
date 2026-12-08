# 译文校对记录：2025-SmolVLA

- **原论文标题**：SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics
- **官方原文链接**：https://arxiv.org/abs/2506.01844
- **核对版本**：arXiv:2506.01844v1
- **校对脚本**：`scripts/check_translation.py`（随机种子 `3389825619`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 83 段 vs 中文 83 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 357 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 1 个，显式编号 0 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 7 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 4 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 动作块 | 11 | 11 | ✅ |
| 流匹配 | 7 | 7 | ✅ |
| 扩散策略 | 1 | 1 | ✅ |
| 本体状态 | 1 | 1 | ✅ |
| 模仿学习 | 2 | 2 | ✅ |
| 遥操作 | 1 | 1 | ✅ |
| 消融 | 1 | 1 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:9`）

> **[EN]** - •

**Lightweight architecture.** We present SmolVLA, a compact and efficient vision-language agent optimized for training on consumer-grade GPUs and deployment on CPUs. Key design choices include: *(i)* skipping layers in the VLM, *(ii)* using a minimal number of visual tokens *(iii)* leveraging small pretrained VLMs, and *(iv)* interleaving self-attention layers with lighter cross-attention layers.
- •

**Pretraining on community-driven datasets.** SmolVLA is trained end-to-end on fewer than 30k episodes drawn entirely from publicly available, community-contributed datasets, demonstrating strong performance while using an order of magnitude less data than prior art.
- •

**Asynchronous inference.** We introduce an optimized asynchronous inference stack that decouples action execution from observation processing and action prediction, reducing latency and enabling fast, resource-efficient inference.

**[ZH]** - **轻量化架构。** 我们提出了 SmolVLA，一种紧凑高效的视觉–语言智能体，专为在消费级 GPU 上训练及在 CPU 上部署而优化。核心设计选择包括：*(i)* 在 VLM 中跳过部分层，*(ii)* 使用极少数量的视觉词元（visual tokens），*(iii)* 依托小型预训练 VLM，以及 *(iv)* 将自注意力层与更轻量的交叉注意力层交替堆叠。
- **基于社区驱动数据集的预训练。** SmolVLA 完全使用公开可得的社区贡献数据，以端到端（end-to-end）方式在不足 30k 个回合（episodes）上完成预训练，在数据量比现有先进方法少一个数量级的情况下仍展现出强劲性能。
- **异步推理。** 我们提出了一套经过优化的异步推理技术栈，将动作执行与观测处理及动作预测解耦，从而降低延迟并实现快速、资源高效的推理。

- **人工逐句核对结论**：逐句核对三条核心贡献要点（轻量化架构、社区数据集预训练、异步推理），四项架构设计要素 *(i)*–*(iv)*、数值 `30k`（“不足 30k 个回合”）与“少一个数量级”均完整对应无遗漏；术语 `visual tokens`（视觉词元）、`end-to-end`（端到端）、`cross-attention`（交叉注意力）、`self-attention`（自注意力）严格符合《17 术语表》且行文自然，无需修订。

### 抽检段 2（原编号 `PAIR:21`）

> **[EN]** The action expert $\mathbf{v}_{\theta}$ generates action chunks conditioned on the VLM features, with the interaction between the VLM and action expert in SmolVLA being facilitated by the attention mechanisms.
Unlike prior works relying exclusively on self-attention (SA) (Black et al., 2024) or cross-attention (CA) (Bjorck et al., 2025), we employ an interleaved approach, where each block contains either a CA or a SA layer.
This design choice also differs from standard VLM architectures, where each decoder block typically includes both SA and CA layers (Laurençon et al., 2023; Alayrac et al., 2022; Chen et al., 2022).
Within the action expert’s forward pass, the interaction between actions and VLM features takes place via attention, projecting tokens into query, keys and values (Vaswani, 2017).
In our setup, CA layers cross-attend the VLM’s keys and values, while SA layers allow the action tokens in $\mathbf{v}_{\theta}$ to attend to each other.
We employ a causal attention mask for the SA layers, ensuring that each action token can only attend to past tokens within the chunk, preventing future action dependencies. Empirically, we find that interleaving CA and SA layers provides higher success rates and faster inference time. In particular, we find self-attention to contribute to smoother action chunks $\mathbf{A}$, something particularly evident when evaluating on real robots.

**[ZH]** 动作专家 $\mathbf{v}_{\theta}$ 以 VLM 特征为条件生成动作块，而在 SmolVLA 中，VLM 与动作专家之间的交互由注意力机制完成。不同于前人工作仅单独依赖自注意力（SA）（Black et al., 2024）或仅依赖交叉注意力（CA）（Bjorck et al., 2025），我们采用交替式设计，每个网络块（block）内仅包含一层 CA 或一层 SA。这一设计选择也有别于标准 VLM 架构——在标准 VLM 中，每个解码器块通常同时包含 SA 层与 CA 层（Laurençon et al., 2023; Alayrac et al., 2022; Chen et al., 2022）。在动作专家的前向传播过程中，动作与 VLM 特征通过注意力机制交互，即将词元分别投影为查询（query）、键（keys）和值（values）（Vaswani, 2017）。在我们的设置中，CA 层对 VLM 的键与值执行交叉注意力，而 SA 层则允许 $\mathbf{v}_{\theta}$ 内部的动作词元彼此关注。我们对 SA 层施加因果注意力掩码（causal attention mask），确保每个动作词元只能关注当前动作块中过去时刻的词元，防止对未来动作产生依赖。实验表明，交替排布 CA 层与 SA 层不仅能带来更高的成功率，还能加快推理速度。特别是，我们发现自注意力有助于生成更加平滑的动作块 $\mathbf{A}$，这一点在真实机器人评测中尤为明显。

- **人工逐句核对结论**：逐句核对符号 $\mathbf{v}_{\theta}$、$\mathbf{A}$ 与全部 6 处文献引用（Black et al., 2024; Bjorck et al., 2025; Laurençon et al., 2023; Alayrac et al., 2022; Chen et al., 2022; Vaswani, 2017），以及动作专家、动作块、交叉注意力（CA）、因果注意力掩码等术语。复核发现初译中“每个模块块内”存在用字重复，已回修 `papers/translations_json/2025-SmolVLA.json`（block 35）改为“每个网络块（block）内”，并同步为 block 31 首次正式匹配到的 `action chunk` 补全双语标注“动作块（action chunk）”，重编译与自动复检均 0 告警通过。

### 抽检段 3（原编号 `PAIR:37`）

> **[EN]** Figure 3: Action queue size evolution at runtime for various levels of $g$ when (A) not filtering out observation based on joint-space similarity and (B) filtering out near-duplicates observation, measuring their similarity in joint-space.

**[ZH]** **[见原文第 7 页图 3]** 图 3：不同队列阈值 $g$ 下运行时动作队列长度的演化曲线：(A) 未基于关节空间相似度过滤观测，以及 (B) 通过在关节空间中度量相似度来过滤近重复观测。

- **人工逐句核对结论**：逐句核对图号（图 3）、PDF 真实页码占位符（第 7 页）、队列阈值符号 $g$ 及双子图 `(A)`/`(B)` 语义。复核时将 `(B)` 句由初译的“基于关节空间相似度过滤近重复观测”润色为“通过在关节空间中度量相似度来过滤近重复观测”（回修 block 56），更贴合原文 `measuring their similarity in joint-space` 的分句结构，重跑编译与自动复检通过。

### 抽检段 4（原编号 `PAIR:43`）

> **[EN]** For the pick and place task, SmolVLA is instructed to `pick up the cube and place it in the box`. The box is small in size and in a fixed position positions while the cube starting position is varied within 5 different starting conditions. We assess completion of the task with a fine-grained score resulting in a score of 0.5 for successfully grasping the cube, and 0.5 for successfully placing it into the box.

**[ZH]** 在抓取放置（pick and place）任务中，SmolVLA 接收的指令为 `pick up the cube and place it in the box`（拿起方块并放入盒中）。盒子尺寸较小且位置固定，而方块的起始位置在 5 种不同初始条件间变化。我们采用细粒度打分评估任务完成度：成功抓取方块得 0.5 分，成功将其放入盒中再得 0.5 分。

- **人工逐句核对结论**：逐句核对原始英文指令 `` `pick up the cube and place it in the box` ``（附中文释义）、实验条件（小盒子位置固定、方块 `5` 种起始位置）及细粒度打分数值（抓取 `0.5` 分、放入盒中 `0.5` 分），并顺畅处理了原文 `fixed position positions` 的笔误重复，无漏译或增补。

### 抽检段 5（原编号 `PAIR:67`）

> **[EN]** We compare how the VLM features interact with the action expert, comparing causal self-attention (SA), cross-attention (CA), or our proposed interleaved SA+CA setup.
In the SA setting, action tokens attend to each other using a causal mask, while in the CA setting the VLM features act as keys and values for attention in the $\mathbf{v}_{\theta}$.
As shown in Table 6, cross-attention outperforms self-attention significantly. Interleaving both yields the best results, highlighting their complementary strengths.

**[ZH]** 我们比较了 VLM 特征与动作专家交互的三种方式：因果自注意力（SA）、交叉注意力（CA），以及我们提出的交替式 SA+CA 架构。在 SA 设定下，动作词元使用因果掩码彼此关注；而在 CA 设定下，VLM 特征充当 $\mathbf{v}_{\theta}$ 中注意力机制的键与值。如表 6 所示，交叉注意力显著优于自注意力，而将两者交替结合则取得了最佳表现，印证了它们之间的优势互补。

- **人工逐句核对结论**：逐句核对三种注意力交互方案（SA、CA、交替式 SA+CA）、公式符号 $\mathbf{v}_{\theta}$ 及表号 `表 6` 的精确对应；术语动作专家、动作词元、因果自注意力、交叉注意力与键/值（keys and values）表述准确统一，忠实传达原文语义，无需修订。
