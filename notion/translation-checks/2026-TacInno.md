# 译文校对记录：2026-TacInno

- **原论文标题**：TacInno: Teaching Vision-Language-Action Models the Contact Dynamics Beyond Vision and Action
- **官方原文链接**：https://arxiv.org/abs/2611.26405
- **核对版本**：arXiv:2611.26405v3
- **校对脚本**：`scripts/check_translation.py`（随机种子 `2132211939`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 131 段 vs 中文 131 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 552 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 25 个，显式编号 25 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 7 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 12 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 动作块 | 5 | 5 | ✅ |
| 流匹配 | 4 | 4 | ✅ |
| 扩散策略 | 1 | 1 | ✅ |
| 本体状态 | 8 | 8 | ✅ |
| 模仿学习 | 2 | 2 | ✅ |
| 遥操作 | 3 | 3 | ✅ |
| 消融 | 4 | 4 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:20`）

> **[EN]** The conditions determine the content of the code. Information that the decoder receives directly need not be encoded in the code. Given $X_{t}$ alone, the code would have to encode the entire tactile change, whereas a decoder that also receives the visual observations and executed actions has access to all variables on which the first term of Eq. 2 depends. Since the decoder receives no tactile observation after $t$, information about $\nu$ reaches the decoder only through $c_{t}$, and the reconstruction objective thus encourages the 16-bit code to encode $\nu$ [1]. The encoder receives the same conditions, which allows the encoder to identify the tactile changes that the conditions already explain.

**[ZH]** 所传入的条件决定了编码承载的内容：解码器可以直接获取的信息无需再编入编码之中。若仅提供 $X_{t}$，编码就必须囊括全部触觉变化；而当解码器同时接收视觉观测与已执行动作时，它便掌握了式 (2) 第一项所依赖的全部变量。由于解码器在 $t$ 步之后不再接收任何触觉观测，关于 $\nu$ 的信息只能经由 $c_{t}$ 传入解码器，因此重构目标会促使这个 16 比特编码去编码 $\nu$ [1]。编码器同样接收相同的条件，使其能够识别哪些触觉变化已由这些条件所解释。

- **人工逐句核对结论**：逐句核对 5 句原文与译文：符号 $X_{t}$、$t$、$\nu$、$c_{t}$、公式引用“式 (2)”、数字“16 比特”及文献编号 `[1]` 全部精确保留；复核发现初稿“促使这个 16 比特编码专门去编码 $\nu$”中“专门”一词较原文 `encourages ... to encode` 略微强化了语气，已回修删除“专门”并重跑构建与自动检查确认通过。

### 抽检段 2（原编号 `PAIR:28`）

> **[EN]** where $\mathcal{L}_{\text{flow}}$ is the flow matching loss of the VLA, and the weights $\lambda_{\text{contact}}$ and $\lambda_{\text{code}}$ are set such that each auxiliary loss equals 15% of $\mathcal{L}_{\text{flow}}$ at the beginning of training.

**[ZH]** 其中 $\mathcal{L}_{\text{flow}}$ 为 VLA 的流匹配损失，权重 $\lambda_{\text{contact}}$ 与 $\lambda_{\text{code}}$ 的设定使得每项辅助损失在训练初期各等于 $\mathcal{L}_{\text{flow}}$ 的 15%。

- **人工逐句核对结论**：逐句核对符号 $\mathcal{L}_{\text{flow}}$、$\lambda_{\text{contact}}$、$\lambda_{\text{code}}$ 与比例“15%”完全一致，术语 `flow matching` 严格按《17 术语表》译为“流匹配”；复核将初稿略显生硬的“经设定使两项辅助损失……各自等于”润色为“的设定使得每项辅助损失……各等于”，贴合 `each auxiliary loss` 原意并重跑构建与检查通过。

### 抽检段 3（原编号 `PAIR:34`）

> **[EN]** As shown in Tab. 1, TacInno-VLA achieves an average success rate of 87.5% across the six tasks, 10.7 and 12.2 percentage points above the two strongest baselines, SimpleTouch and $\mathcal{N}_{0}$-VTLA. Moreover, TacInno-VLA is the only policy that reaches at least 75% on every task, whereas each baseline drops to 54% or below on at least one task. With the execution horizon of TacInno-VLA, the baselines average 82.0% (FTP-1), 79.3% (SimpleTouch), 78.0% ($\mathcal{N}_{0}$-VTLA), and 68.0% (FTP-$\pi_{0.5}$), all below the 91.3% of TacInno-VLA on the same seeds. Note that TacInno-VLA requires no tactile pretraining, whereas FTP-1 and $\mathcal{N}_{0}$-VTLA are initialized from policies pretrained on external visuo-tactile data, and SimpleTouch employs a frozen encoder pretrained on external tactile data.

**[ZH]** 如表 1 所示，TacInno-VLA 在六个任务上达到了 87.5% 的平均成功率，分别高出最强的两个基线 SimpleTouch 和 $\mathcal{N}_{0}$-VTLA 10.7 和 12.2 个百分点。此外，TacInno-VLA 是唯一在所有任务上均达到至少 75% 成功率的策略，而每个基线都至少在一个任务上跌至 54% 或更低。若统一采用 TacInno-VLA 的执行视界，各基线的平均成功率为 82.0%（FTP-1）、79.3%（SimpleTouch）、78.0%（$\mathcal{N}_{0}$-VTLA）与 68.0%（FTP-$\pi_{0.5}$），在相同随机种子下均低于 TacInno-VLA 的 91.3%。值得注意的是，TacInno-VLA 无需任何触觉预训练，而 FTP-1 与 $\mathcal{N}_{0}$-VTLA 均由外部视触觉数据预训练的策略初始化，SimpleTouch 则使用了在外部触觉数据上预训练并冻结的编码器。

- **人工逐句核对结论**：逐句核对 4 句实验结果陈述：表号“表 1”、全部 10 处核心数值（87.5%、10.7、12.2、75%、54%、82.0%、79.3%、78.0%、68.0%、91.3%）及基线名称（SimpleTouch、$\mathcal{N}_{0}$-VTLA、FTP-1、FTP-$\pi_{0.5}$）100% 精确保留，“frozen encoder”按术语表译为“冻结的编码器”，无漏译或错译，无需修订。

### 抽检段 4（原编号 `PAIR:70`）

> **[EN]** so the order of the frames is given by the mask and no temporal position embedding is used. The outputs of the four queries of frame 3 pass through a LayerNorm and a linear layer from 384 to 32 dimensions, which yields $z_{t}=(z_{t}^{(1)},\dots,z_{t}^{(4)})\in\mathbb{R}^{4\times 32}$. Each vector is quantized to the nearest entry of its codebook $\mathcal{C}_{s}=\{e^{(s)}_{1},\dots,e^{(s)}_{16}\}\subset\mathbb{R}^{32}$,

**[ZH]** 因此，各帧的先后顺序由该掩码确定，无需使用时间位置嵌入。第 3 帧中四个查询的输出依次经过 LayerNorm 和从 384 维到 32 维的线性层，得到 $z_{t}=(z_{t}^{(1)},\dots,z_{t}^{(4)})\in\mathbb{R}^{4\times 32}$。每个向量均被量化为其对应码本 $\mathcal{C}_{s}=\{e^{(s)}_{1},\dots,e^{(s)}_{16}\}\subset\mathbb{R}^{32}$ 中距离最近的条目：

- **人工逐句核对结论**：逐句核对维度与公式符号（第 3 帧、384 维、32 维、$z_{t}\in\mathbb{R}^{4\times 32}$、$\mathcal{C}_{s}\subset\mathbb{R}^{32}$）准确无误；复核将初稿“由该掩码隐式编码，无需额外的时间位置嵌入”及“专属码本”修订为更忠实于原文 `is given by the mask and no temporal position embedding is used` / `its codebook` 的“由该掩码确定，无需使用时间位置嵌入”与“对应码本”，已回修并重跑构建与检查通过。

### 抽检段 5（原编号 `PAIR:122`）

> **[EN]** Figure 9: **Temporal distribution of tactile innovation on three further tasks. Layout as in Fig. 4, for one held-out demonstration each of Lift Bottle, Insert Hole, and Pull-out Key. The dashed line shows the tilt of the bottle, the displacement of the prism, and the rotation of the key, each normalized. The fraction explained by the code is omitted where the tactile change is below 10% of its maximum in the demonstration.**

**[ZH]** **[见原文第 21 页图 9]** 图 9：**另外三项任务上触觉新息的时间分布。排版同图 4，分别对应 Lift Bottle、Insert Hole 与 Pull-out Key 各一条留出示教。虚线依次表示水瓶倾角、棱柱位移与钥匙转角（均已归一化）。在触觉变化低于该示教最大值的 10% 处，省略了编码解释比例。**

- **人工逐句核对结论**：逐句核对图号（图 9、图 4）、页码占位符（第 21 页）、任务名称（Lift Bottle、Insert Hole、Pull-out Key）、物理量（水瓶倾角、棱柱位移、钥匙转角）及阈值“10%”全部准确；复核将初稿末句“省略了编码解释比例曲线”中原文未出现的“曲线”二字删去，改为直译“省略了编码解释比例”，已回修并重跑构建与检查通过。
