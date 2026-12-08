# 译文校对记录：2026-FM-VLA

- **原论文标题**：FM-VLA: Force-based Memory for Vision-Language-Action Models in Contact-Rich Manipulation
- **官方原文链接**：https://arxiv.org/abs/2607.18231
- **核对版本**：arXiv:2607.18231v1
- **校对脚本**：`scripts/check_translation.py`（随机种子 `468956894`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 88 段 vs 中文 88 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 231 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 5 个，显式编号 5 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 5 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 3 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 动作块 | 6 | 6 | ✅ |
| 流匹配 | 1 | 1 | ✅ |
| 本体状态 | 10 | 10 | ✅ |
| 力旋量 | 31 | 31 | ✅ |
| 消融 | 1 | 1 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:5`）

> **[EN]** Prior work has explored vision-based memory mechanisms to address this challenge.
MemoryVLA [29] maintains an explicit memory bank over past observations, while MEM [32] models multi-scale memory spanning long-term language context and short-term visual histories. However, these approaches still face several key limitations.
First, they struggle with tasks where visual changes are subtle or observations are severely occluded. For instance, repeated button presses with small motions may result in no observable change in the visual input.
Second, visual memory can introduce additional computational overhead, as storing and attending to past frames increases input token length and inference latency. As a result, vision-based memory alone can be less reliable and efficient in such scenarios, particularly under weak or occluded visual feedback.

**[ZH]** 已有研究探索了基于视觉的记忆机制来应对这一挑战。MemoryVLA [29] 针对历史观测维护了一个显式记忆库，而 MEM [32] 则建模了跨越长期语言上下文与短期视觉历史的多尺度记忆。然而，这些方法依然面临若干关键局限。首先，在视觉变化细微或观测遭到严重遮挡的任务中，它们往往表现吃力；例如，小幅度的重复按钮按压在视觉输入中可能不产生可观测的变化。其次，视觉记忆可能引入额外的计算开销，因为存储并对历史图像帧执行注意力计算会增加输入词元长度与推理延迟。因此，在此类场景中——尤其是在视觉反馈微弱或存在遮挡的情况下——仅靠基于视觉的记忆在可靠性与效率上往往有所欠缺。

- **人工逐句核对结论**：经逐句核对引文 `[29]`、`[32]` 及“视觉变化细微/遮挡”“词元长度与推理延迟”等全部语义与限定词。初稿曾将 `models` 译为“构建了”、将 `subtle` 过度强化为“极其细微”、将 `no observable change` 意译为“肉眼可见的变化”并弱化了末句 `in such scenarios, particularly...` 的层次；复核后已回修 `2026-FM-VLA.json` 第 6 块，改为“建模了”“视觉变化细微”“可观测的变化”并还原“在此类场景中——尤其是在视觉反馈微弱或存在遮挡的情况下”的递进语气，复核通过。

### 抽检段 2（原编号 `PAIR:23`）

> **[EN]** $\mathrm{Proj}_{\psi}$ is a lightweight linear projection that maps the joint-state window $\{s_{\tau}\}_{\tau=t-W+1}^{t}$ to a single token, learned end-to-end with the VLA finetuning, and $\|$ is context-wise concatenation.
We append both groups of tokens to the noisy-action tokens of the flow-matching action expert, realizing the memory-augmented policy of our problem formulation.

**[ZH]** $\mathrm{Proj}_{\psi}$ 是一个轻量级线性投影层，将关节状态窗口 $\{s_{\tau}\}_{\tau=t-W+1}^{t}$ 映射为单个词元，并在 VLA 微调过程中端到端学习；$\|$ 表示沿上下文维度的拼接操作。我们将这两组词元追加到流匹配动作专家的带噪动作词元之后，从而实现问题定义中的记忆增强策略。

- **人工逐句核对结论**：逐句核对符号 $\mathrm{Proj}_{\psi}$、时间窗口 $\{s_{\tau}\}_{\tau=t-W+1}^{t}$ 与拼接符 $\|$ 全部原样保留；术语 `flow-matching action expert`（流匹配动作专家）、`noisy-action tokens`（带噪动作词元）、`context-wise concatenation`（沿上下文维度的拼接操作）与《17 术语表》一致，无漏译或增译，复核通过。

### 抽检段 3（原编号 `PAIR:25`）

> **[EN]** To incorporate force-based temporal memory, we first process raw wrench readings, then encode long-horizon wrench history and short-window state history through two specialized modules.
The wrench stream goes through a frozen VAE encoder pretrained with reconstruction; the state stream goes through a single linear projection learned end-to-end with the policy.
The wrench encoder yields $K$ tokens $Z_{f}$ and the state encoder yields a single token $z_{s}$, which are appended to the action-expert suffix, after the noisy-action tokens.
We show our full training pipeline in Section 3.3.

**[ZH]** 为了融入基于力的时序记忆，我们首先对原始力旋量读数进行预处理，随后通过两个专用模块分别编码长时程力旋量历史与短窗口状态历史。力旋量信号流经由基于重建预训练且保持冻结（frozen）的 VAE 编码器处理；状态信号流则经由与策略共同端到端学习的单个线性投影层处理。力旋量编码器输出 $K$ 个词元 $Z_{f}$，状态编码器输出单个词元 $z_{s}$，二者均被追加至动作专家后缀（suffix）中的带噪动作词元之后。完整的训练流程详见第 3.3 节。

- **人工逐句核对结论**：逐句核对 `wrench` 统一译为“力旋量”、`frozen` 首次加注“冻结（frozen）”、`suffix` 标注“后缀（suffix）”；符号 $K$、$Z_{f}$、$z_{s}$ 及交叉引用“第 3.3 节”与原文完全对应，两路分支（冻结 VAE 编码器 vs 端到端单线性投影层）的逻辑对比准确清晰，复核通过。

### 抽检段 4（原编号 `PAIR:49`）

> **[EN]** Table 2: **Inference efficiency.** FM-VLA adds minimal overhead vs. $\pi$-MEM (K frame vision memory).

**[ZH]** 表 2：**推理效率。** 相较于 $\pi$-MEM（K 帧视觉记忆），FM-VLA 引入的额外开销极小。

- **人工逐句核对结论**：核对表号“表 2”、模型名 `FM-VLA` 与 `$\pi$-MEM` 及括号说明 `（K 帧视觉记忆）` 无误。初稿将表题 `**Inference efficiency.**` 译为“**推理效率对比。**”，多增“对比”二字；复核后已回修 `2026-FM-VLA.json` 第 83 块，精简为“**推理效率。**”以与原文严格对齐，复核通过。

### 抽检段 5（原编号 `PAIR:86`）

> **[EN]** Identical Perceiver-IO architecture, trained on long *state* histories of Task 1–3 for
$100\,000$ steps, replaces the Force-VAE.

**[ZH]** 采用完全相同的 Perceiver-IO 架构，在任务 1–3 的长*状态*历史上训练 $100\,000$ 步，以此替换 Force-VAE。

- **人工逐句核对结论**：逐句核对架构名 `Perceiver-IO`、斜体强调“长*状态*历史”（对应 `*state*`）、任务编号“任务 1–3”、训练步数 `$100\,000$` 及替换对象 `Force-VAE` 均 100% 准确保留，语义紧凑贴合附录 E.4 消融配置语境，复核通过。
