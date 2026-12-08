# 译文校对记录：2025-Delicate-Snap-Fit

- **原论文标题**：A Coordinated Dual-Arm Framework for Delicate Snap-Fit Assemblies
- **官方原文链接**：https://arxiv.org/abs/2511.18153
- **核对版本**：arXiv:2511.18153v1
- **校对脚本**：`scripts/check_translation.py`（随机种子 `4095564272`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 111 段 vs 中文 111 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 197 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 36 个，显式编号 17 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 6 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 6 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 阻抗控制 | 8 | 8 | ✅ |
| 变阻抗 | 6 | 6 | ℹ️ 见上下文 |
| 本体状态 | 7 | 7 | ✅ |
| 末端执行器 | 2 | 2 | ✅ |
| 模仿学习 | 1 | 1 | ✅ |
| 消融 | 3 | 3 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:20`）

> **[EN]** This multimodal dataset provides a synchronized, diverse basis for evaluating the reliability of different sensing modalities in detecting snap-fit events. The complete dataset, covering the bold-faced object categories from Table I, is made publicly available for research use.

**[ZH]** 这一多模态数据集为评估不同传感模态在检测卡扣事件方面的可靠性提供了时间同步、多样化的基础。涵盖表 I 中加粗标注物体类别的完整数据集已面向研究用途公开发布。

- **人工逐句核对结论**：逐句复核通过（含 2 处精修）。核对第 1 句 `synchronized, diverse basis` 与第 2 句 `Table I` 索引、`bold-faced object categories`（对应表 I 中已保留加粗的 5 类物体）及 `research use`；初稿将 `basis` 译作“实验基础”、将 `research use` 译作“学术研究”，复核时收紧为“基础”与“研究用途”，去除英文中未出现的限定词，语义完全贴合原文。

### 抽检段 2（原编号 `PAIR:56`）

> **[EN]** *Theorem 2:* Consider the tracking law (6) with adaptive gain (7)
with $0<\alpha_{\min}<\alpha_{\max}$ and $\delta>0$. Further, let $\boldsymbol{\gamma}_{i}(\cdot)$ be Lipschitz, and let $\lim_{t\to\infty}z_{i}(t)=z_{i}^{d}$ and $\lim_{t\to\infty}\dot{z}_{i}(t)=0$. Then,

**[ZH]** *定理 2：* 考虑采用式 (7) 所示自适应增益的跟踪控制律 (6)，其中 $0<\alpha_{\min}<\alpha_{\max}$ 且 $\delta>0$。进一步设 $\boldsymbol{\gamma}_{i}(\cdot)$ 为 Lipschitz 连续函数，且满足 $\lim_{t\to\infty}z_{i}(t)=z_{i}^{d}$ 与 $\lim_{t\to\infty}\dot{z}_{i}(t)=0$。则有

- **人工逐句核对结论**：逐句复核通过（含 1 处精修）。逐一核对了定理编号 `Theorem 2`、公式引用 `(6)` 与 `(7)`、以及全部 5 个行内数学表达式（$0<\alpha_{\min}<\alpha_{\max}$、$\delta>0$、$\boldsymbol{\gamma}_{i}(\cdot)$、$\lim_{t\to\infty}z_{i}(t)=z_{i}^{d}$、$\lim_{t\to\infty}\dot{z}_{i}(t)=0$），符号与下标 100% 一致；初稿将 `let $\boldsymbol{\gamma}_{i}(\cdot)$ be Lipschitz` 译作“假设……满足 Lipschitz 连续条件”，复核后改写为更贴合中文数学定理行文的“设 $\boldsymbol{\gamma}_{i}(\cdot)$ 为 Lipschitz 连续函数”。

### 抽检段 3（原编号 `PAIR:58`）

> **[EN]** The mechanical analysis, as stated in §II-A1, explains that snap-fit engagement generates significant transient forces during the rapid energy release phase. A fixed high-stiffness control strategy would transmit these impact loads directly to the manipulators, potentially causing misalignment, part damage, or unpredictable contact behavior. Conversely, a permanently compliant strategy would lack the precision required for part alignment prior to engagement.

**[ZH]** 如 §II-A1 节的力学分析所阐明，卡扣扣合在快速能量释放阶段会产生显著的瞬态力。固定高刚度控制策略会将这些冲击载荷直接传递至机械臂，进而可能引发对准偏差、零件损坏或不可预测的接触行为；反之，全程恒定柔顺的策略则缺乏扣合前对准零件所需的精度。

- **人工逐句核对结论**：逐句复核通过（含 3 处精修）。核对节号引用 `§II-A1`、三项并列后果（`misalignment, part damage, or unpredictable contact behavior` → 对准偏差、零件损坏、不可预测的接触行为）以及高刚度与恒定柔顺策略的对举逻辑；初稿误写为“如第 §II-A1 节”（“第”与“§”语义重复），且将 `transient forces` 增译为“瞬态接触力”、将 `precision` 增译为“定位精度”，复核时已同步修订为“如 §II-A1 节……所阐明”、“瞬态力”和“精度”，术语 `机械臂` 与 `柔顺` 符合《17 术语表》。

### 抽检段 4（原编号 `PAIR:64`）

> **[EN]** Because $\mathbf{K}(t)$ and $\mathbf{D}(t)$ remain symmetric positive-definite and vary smoothly with bounded derivatives, the impedance law (8) conforms to standard variable impedance control formulations known to preserve output passivity under continuous stiffness modulation [25].
This approach enables both precise pre-engagement alignment and compliant energy absorption during the critical snap transition phase.

**[ZH]** 由于 $\mathbf{K}(t)$ 与 $\mathbf{D}(t)$ 始终保持对称正定，且平滑变化、导数有界，阻抗控制律 (8) 符合已知在连续刚度调制下可保持输出无源性的标准变阻抗控制形式 [25]。该方法能够同时实现扣合前的精确对齐以及关键扣合跃变阶段的柔顺能量吸收。

- **人工逐句核对结论**：逐句复核通过（含 2 处精修）。核对行内矩阵符号 $\mathbf{K}(t)$ 与 $\mathbf{D}(t)$、公式编号 `(8)`、文献引用 `[25]` 以及核心术语 `变阻抗控制`、`输出无源性`（output passivity）；初稿漏译了 `known to` 限定语并在第 2 句增补了原文未写的“因此”，复核时补齐“已知”并将第 2 句修订为“该方法能够同时实现……”，语义与因果逻辑完全忠于原文。

### 抽检段 5（原编号 `PAIR:107`）

> **[EN]** where $\|J_{\gamma_{i}}(z_{i})\|\leq L_{i}$ (Lipschitz $\gamma_{i}$).
With $V_{i}=\tfrac{1}{2}\|e_{i}\|^{2}$,

**[ZH]** 其中 $\|J_{\gamma_{i}}(z_{i})\|\leq L_{i}$（由 $\gamma_{i}$ 的 Lipschitz 连续性保证）。取 $V_{i}=\tfrac{1}{2}\|e_{i}\|^{2}$，可得

- **人工逐句核对结论**：逐句复核通过（含 2 处精修）。核对雅可比范数上界 $\|J_{\gamma_{i}}(z_{i})\|\leq L_{i}$、Lipschitz 常数 $L_{i}$ 与二次函数 $V_{i}=\tfrac{1}{2}\|e_{i}\|^{2}$ 全部 LaTeX 符号完全原样保留；初稿将括号注释 `(Lipschitz $\gamma_{i}$)` 提前合句，并在第 2 句额外补写了原文未出现的“李雅普诺夫函数”字样，复核后恢复与原文一致的括号结构并精简为“取 $V_{i}=\tfrac{1}{2}\|e_{i}\|^{2}$，可得”，与下文式 (19) 衔接自然。
