# B10 Transformer、VLM 与 VLA

## 1. 这一章要回答的问题

Transformer 里的 **Token、嵌入（Embedding）和自注意力（Self-Attention）** 到底是怎么用矩阵一步步算出来的？视觉–语言大模型（VLM）如何把一张彩色照片变成一排 Token，以及原方案底座 **SmolVLA-450M** 的真实内部结构与状态投影机制是怎样的？

## 2. 前置知识

- 建议先读 [03 基础概念速览](../03-basic-concepts.md) 概念 6（VLA 图 4）与 [B09 扩散策略与 Flow Matching](ch09-diffusion-flow-matching.md)（Flow Matching 动作专家）；
- 所需数学基础：矩阵乘法、指数函数 $e^x$ 与概率归一化；符号见 [B00 符号表](00-notation-table.md)。

## 3. 直觉

把 **Transformer 自注意力机制** 想成一个高效的**跨部门项目圆桌会议**：桌上坐着 3 位专家（3 个 Token）——“相机观察员”“文字指令翻译官”和“手腕状态报告员”。每人手里都有三张卡片：一张**提问卡 $Q$**（“我现在最想找什么信息？”）、一张**标签卡 $K$**（“我擅长提供什么信息？”）和一张**干货卡 $V$**（“我手里的实际数据内容”）。每个人都把自己的提问卡 $Q$ 去和全场所有人的标签卡 $K$ 挨个比对打分，谁最对口就给谁更高权重（Softmax 归一化成百分比），最后按权重把大家的干货卡 $V$ 加权汇总成自己更新后的认知！

**准确地说**，Transformer 将任意模态（文字子词、图像切块、机器人本体状态、带噪动作步）全部映射为统一维度的实向量序列（**Token 嵌入** $X \in \mathbb{R}^{L_{\text{seq}}\times d}$），再通过可学习的线性投影 $Q=XW_Q,\; K=XW_K,\; V=XW_V$ 计算缩放点积注意力 $\mathrm{Attention}(Q,K,V) = \mathrm{softmax}(QK^\top / \sqrt{d_k})V$；在 **VLA**（如 `SmolVLA-450M`）中，预训练 VLM 作为前缀编码“图像 + 语言 + 单步状态”，再由独立的 Flow Matching 动作专家通过**交叉注意力（Cross-Attention）**把 VLM 干货读入动作序列。**比方不成立之处**：“圆桌会议”默认人人平等、自由对视，但在 `SmolVLA` 真实源码里存在两大不平等：① **数量悬殊**：双视角图像就占了 128 个 Token，而整个机器人本体状态 `OBS_STATE` 被单层线性层压成了仅仅 **1 个 Token（仅占前缀的 0.69%！）**；② **单向注意力掩码**：图像和语言 Token 被掩码屏蔽，**根本看不见后面的状态 Token**！

## 4. 符号

| 符号 | 含义 | 形状 / 单位 |
| --- | --- | --- |
| $L_{\text{seq}}$ | 输入序列的 Token 总个数（SmolVLA 双视角前缀典型约 145） | 正整数 |
| $d,\; d_k,\; d_v$ | 模型隐藏维度、Query/Key 维度、Value 维度 | 正整数（手算例取 $d_k=4, d_v=2$） |
| $X$ | 输入 Token 嵌入矩阵 | $\mathbb{R}^{L_{\text{seq}}\times d}$ |
| $Q, K, V$ | 查询矩阵（Query）、键矩阵（Key）、值矩阵（Value） | $Q, K \in \mathbb{R}^{L_{\text{seq}}\times d_k}$，$V \in \mathbb{R}^{L_{\text{seq}}\times d_v}$ |
| $S = QK^\top / \sqrt{d_k}$ | 缩放注意力打分矩阵 | $\mathbb{R}^{L_{\text{seq}}\times L_{\text{seq}}}$ |
| $A = \mathrm{softmax}(S)$ | 逐行归一化的注意力权重矩阵（每行和为 1） | $\mathbb{R}^{L_{\text{seq}}\times L_{\text{seq}}}$ |
| $M_{\text{mask}}$ | 注意力掩码矩阵（允许看为 $0$，屏蔽为 $-\infty$） | $\mathbb{R}^{L_{\text{seq}}\times L_{\text{seq}}}$ |

## 5. 推导

> 来源声明：缩放点积自注意力与多头注意力依据原论文 *A. Vaswani et al., Attention Is All You Need (NeurIPS 2017)*；Vision Transformer（ViT）图像切块依据 *Dosovitskiy et al. (ICLR 2021)*；**SmolVLA-450M 全部架构参数与状态投影细节核对自 `literature/01-vla-foundations.md`（第三节）及官方源码 `huggingface/lerobot` 中的 `configuration_smolvla.py` 与 `modeling_smolvla.py`**。

### 5.1 缩放点积自注意力与为什么必须除以 $\sqrt{d_k}$

给定 $L_{\text{seq}}$ 个 Token 经线性投影得到的 $Q, K, V$，第 $i$ 个 Token 对第 $j$ 个 Token 的原始相似度打分为点积 $q_i^\top k_j = \sum_{m=1}^{d_k} q_{im} k_{jm}$。

**为什么要除以 $\sqrt{d_k}$？（一步方差推导）**
假设 $q_i, k_j$ 的每个分量独立同分布，均值为 $0$、方差为 $1$。则点积的均值为 $0$，但方差是 $d_k$ 个独立项之和：

$$
\mathrm{Var}(q_i^\top k_j) = \sum_{m=1}^{d_k} \mathrm{Var}(q_{im} k_{jm}) = d_k \quad \Longrightarrow \quad \mathrm{SD}(q_i^\top k_j) = \sqrt{d_k}
$$

当维度 $d_k = 64$ 或 $512$ 时，原始点积很容易飙升到 $\pm 20$ 以上。经过指数函数 $\mathrm{softmax}(s)_j = \frac{e^{s_j}}{\sum_l e^{s_l}}$ 后，最大项权重瞬间接近 `1.0000`、其余全是 `0.0000`，softmax 进入梯度几乎为零的**饱和死区**，反向传播彻底卡死！除以 $\sqrt{d_k}$ 恰好把打分方差拉回 $1$：

$$
\mathrm{Attention}(Q, K, V) = \mathrm{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}} + M_{\text{mask}}\right) V
$$

- **自注意力（Self-Attention）**：$Q, K, V$ 来自同一条序列（例如动作块内部 50 个动作步互相协调平滑性）；
- **交叉注意力（Cross-Attention）**：$Q$ 来自目标序列（如动作专家里的 50 个带噪动作 Token），而 $K, V$ 来自条件序列（如 VLM 编码好的图像+语言+状态前缀），让动作专家按需查询画面和指令；
- **因果掩码（Causal Mask）**：把 $M_{\text{mask}}$ 的严格上三角（$j > i$）设为 $-\infty$，强制第 $i$ 个 Token 只能看自己和过去，不能偷看未来。

### 5.2 VLM 怎样把一张图像变成 Token？

彩色 RGB 图像（如 $512 \times 512 \times 3$ 像素）不能直接逐像素进 Transformer（否则序列长达 26 万，注意力矩阵 $L_{\text{seq}}^2$ 直接爆显存）。现代 VLM（如 SmolVLM2 中的 **SigLIP** 视觉编码器）走三步完成“图像 $\to$ Token”：
1. **分块线性投影（Patchify）**：把 $512 \times 512$ 图像像切豆腐一样切成 $16 \times 16$ 的不重叠小方块（Patch），共 $(512/16)^2 = 32\times 32 = 1024$ 块，每块拉平为 $16\times 16\times 3 = 768$ 维向量，经线性层 + 位置编码送入 ViT 提取视觉语义；
2. **空间像素重组压缩（Pixel Shuffle）**：SmolVLA 为了把推理压缩到消费级 GPU 乃至 CPU，把相邻 $4\times 4$ 共 16 个空间 Patch 的特征在通道维拼合并做线性投影，将单帧视觉 Token 数直接压缩 **16 倍**：$1024 / 16 = \mathbf{64\text{ tokens/帧}}$！
3. **跨模态对齐拼接**：把这 64 个（双视角即 128 个）视觉 Token 直接和语言指令分词后的文本 Token 拼在同一条序列里，送进语言大模型主干（SmolLM2）。

### 5.3 SmolVLA-450M 源码级结构与状态投影机制（已核对 `lerobot` 源码）

综合 `literature/01-vla-foundations.md` 对 `configuration_smolvla.py` 与 `modeling_smolvla.py` 的逐行核查，SmolVLA-450M 的真实数据流如下：

1. **截断 VLM 主干（~350M 参数）**：并非用满 SmolVLM2 的全部层，而是采用 **Layer Skipping** 只取前 **`num_vlm_layers = 16` 层**，计算开销直接减半；且默认微调配方锁死视觉与 VLM 权重（`freeze_vision_encoder=True`, `train_expert_only=True`）。
2. **单步状态投影（源码 L28, L41, L464–465, L561, L671）**：
   - `n_obs_steps = 1`：在 `prepare_state` 中**强制只截取最后一帧** `batch[OBS_STATE][:, -1, :]`，原生丢弃历史！
   - `max_state_dim = 32`：把单步低维状态零填充到 32 维；
   - `self.state_proj = nn.Linear(32, text_hidden_size)`：用一层线性变换把全部本体状态压成 **1 个前缀 Token** 拼在视觉和语言 Token 末尾（占双视角 145 个前缀 Token 的 **0.69%**），且注意力掩码不允许前面图像和文本反向注意这个状态 Token！
3. **轻量 Flow Matching 动作专家（~100M 参数）**：宽度压缩为 VLM 隐藏维度的 $0.75\times$，输入 `chunk_size = 50` 个带噪动作 Token，网络内部**交替堆叠 Cross-Attention（查阅 VLM 第 1–16 层前缀 KV-Cache）与因果 Self-Attention（动作步间协调）**，经 `num_steps = 10` 步 Flow Matching 欧拉去噪输出未来 50 步连续动作块。

## 6. 手算例子

**题目**：手算一个 3-Token 自注意力（$d_k = 4 \implies \sqrt{d_k} = 2$，3 个 Token 依次代表 `[0:图像, 1:语言, 2:本体状态]`）：

$$
Q = \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 \\ 1 & 1 & 0 & 0 \end{bmatrix}, \qquad
K = \begin{bmatrix} 1 & 0 & 0 & 1 \\ 0 & 1 & 1 & 0 \\ 1 & 1 & 0 & 0 \end{bmatrix}, \qquad
V = \begin{bmatrix} 1 & 0 \\ 0 & 2 \\ 1 & 1 \end{bmatrix}
$$

**第 1 步：算点积矩阵 $Q K^\top$**（第 $i$ 行乘以 $K$ 的第 $j$ 行）：
- 行 0（图像）：$[1\cdot 1+0+0+0,\; 0+0+1\cdot 1+0,\; 1\cdot 1+0+0+0] = [1,\; 1,\; 1]$
- 行 1（语言）：$[0,\; 1+1,\; 1] = [0,\; 2,\; 1]$
- 行 2（状态）：$[1,\; 1,\; 1+1] = [1,\; 1,\; 2]$

**第 2 步：除以 $\sqrt{d_k} = 2$ 得缩放分数 $S$**

$$
S = \frac{QK^\top}{2} = \begin{bmatrix} 0.5 & 0.5 & 0.5 \\ 0.0 & 1.0 & 0.5 \\ 0.5 & 0.5 & 1.0 \end{bmatrix}
$$

**第 3 步：逐行做 Softmax（$e^0=1,\; e^{0.5}\approx 1.6487,\; e^{1.0}\approx 2.7183$）**
- 行 0：三数相等，权重严格均分 $[1/3,\; 1/3,\; 1/3] = \mathbf{[0.3333,\; 0.3333,\; 0.3333]}$；
- 行 1：分母 $1 + 2.7183 + 1.6487 = 5.3670 \implies \mathbf{[0.1863,\; 0.5065,\; 0.3072]}$（语言 Token 最关注自身与状态）；
- 行 2：分母 $1.6487 + 1.6487 + 2.7183 = 6.0157 \implies \mathbf{[0.2741,\; 0.2741,\; 0.4519]}$（状态 Token 45.2% 关注自身，各 27.4% 融合图像与语言）。

**第 4 步：乘以 $V$ 得到最终输出 $O = A V$**
- 行 0：$0.3333[1,0] + 0.3333[0,2] + 0.3333[1,1] = \mathbf{[0.6667,\; 1.0000]}$
- 行 1：$0.1863[1,0] + 0.5065[0,2] + 0.3072[1,1] = \mathbf{[0.4935,\; 1.3202]}$
- 行 2：$0.2741[1,0] + 0.2741[0,2] + 0.4519[1,1] = \mathbf{[0.7259,\; 1.0000]}$

**附：若加因果掩码**，行 0 看不到行 1/2，权重变 `[1, 0, 0]`，输出 `[1.0, 0.0]`；行 1 只能看行 0/1，分数 `[0, 1]` 经 softmax 变 `[0.2689, 0.7311, 0]`，输出 `[0.2689, 1.4621]`！

## 7. 代码验证

- **配套 Notebook**：[`notion/notebooks/ch10-transformer-vlm-vla.ipynb`](../../notebooks/ch10-transformer-vlm-vla.ipynb)
- **已核对一致的输出数字**：
  - 注意力权重 $A$、输出 $O$、因果掩码权重 $A_{\text{causal}}$ 与输出 $O_{\text{causal}}$ 全部精确到 4 位小数与手算一致；
  - SmolVLA Token 账本：单视角 `1024 -> 64 tokens`，双视角前缀 `128 + 16 + 1 = 145 tokens`（状态仅占 **`0.69%`**），动作专家后缀 `50 tokens`；
  - 不除 $\sqrt{d_k}$ 演示：维度 $d_k = 64$ 时，不缩放最大权重飙至 `0.9424`（softmax 饱和），缩放后保持平稳 `0.3832`！

## 8. 常见误解

1. **误解一：“既然 SmolVLA 有 450M 参数、预训练于互联网海量图文，微调时把视觉编码器冻结起来既省显存效果又好。”**
   - **纠正**：[When Does a Small VLA Pay Off?](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2612.05650) [代码](https://github.com/nellopai/pusht-vla)（2026，Table 1–2）在 PushT 受控实验中狠狠打脸了默认配方：默认冻结视觉的 SmolVLA 仅拿 **42%** 且在像素噪声下直接坍塌，而**仅仅解冻视觉编码器微调**，成功率便跃升至 **68%**（噪声扰动下仍保持 54%–61%），反超 Diffusion Policy！因为 SmolVLM2 原本是在文档 OCR 数据上预训练的，不解冻视觉根本看不清精细的物理边缘与微弯曲！
2. **误解二：“VLA 里的 VLM 和 Action Expert 必须是一模一样大的两个大模型。”**
   - **纠正**：不是！无论是 $\pi_0$（3B VLM + 300M Action Expert）还是 `SmolVLA`（~350M 前 16 层 VLM + ~100M 0.75 倍宽 Action Expert），都是“重语义理解主干 + 轻量高频动作专家”的非对称设计，配合前缀 KV-Cache 复用，才能把 10 步 Flow Matching 塞进几十毫秒的实时控制预算里。

## 9. 和本项目 / 论文的关系

> 📌 **【已核实的事实】** 本节 SmolVLA 结构与源码机制来自 [SmolVLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2506.01844) [代码](https://github.com/huggingface/lerobot)（Sec. 3.1、Table 1）与 `literature/01-vla-foundations.md` 对 `huggingface/lerobot` 源码的逐行核对。[π0](../18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2410.24164)首创 VLM + Action Expert 双权重架构（状态送入 Action Expert 而非 VLM 前缀）；[GR00T N1](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2503.14734)同样采用 Pixel Shuffle 压至 64 visual tokens/帧 + System 1 DiT 动作头；[Can Visual World Models See Force?](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.34422)证实现有视觉/VLM 表征本身看不出接触力幅值。

> 🧭 **【Gemini 的判断】** 看清了 SmolVLA 源码中 `OBS_STATE` 被单层 `Linear(32, d)` 压成仅占前缀 **0.69%** 的单步 Token 且前面视觉被单向掩码隔离的真相，就能瞬间明白下一章（[B11 力信号怎么接进策略](ch11-force-injection-vla.md)）和 [12 审稿人会怎么看 v0](../12-reviewer-perspective-on-v0.md) 弱点 8 的核心技术诊断：为什么把六维力历史硬塞进 `OBS_STATE` 会失效，以及应该把力历史与显式形变 $z_t$ 放在 VLM 之后注入 Action Expert 或通过 FiLM 调制！

## 10. 练习

1. **【手算】验证交叉注意力矩阵维度**：在 SmolVLA 的一层 Cross-Attention 中，动作专家有 $H = 50$ 个动作 Token（作为 $Q$），VLM 前缀有 $L_{\text{pre}} = 145$ 个观测 Token（作为 $K, V$），设单头维度 $d_k = d_v = 64$。请写出矩阵 $Q, K, V$、注意力权重矩阵 $A$ 和输出矩阵 $O$ 各自的精确形状！
<details>
<summary>点击查看第 1 题参考答案</summary>

$Q \in \mathbb{R}^{50\times 64}$，$K \in \mathbb{R}^{145\times 64}$，$V \in \mathbb{R}^{145\times 64}$。
因此 $QK^\top \in \mathbb{R}^{50\times 145}$，注意力权重矩阵 $A \in \mathbb{R}^{50\times 145}$（每个未来动作步分别决定要看 145 个画面/指令/状态 Token 里的哪几个！），最终输出 $O = AV \in \mathbb{R}^{50\times 64}$（保持 50 个动作 Token 序列长度不变）。
</details>

2. **【手算】Pixel Shuffle 计算**：如果把一台腕部相机的输入分辨率改成 $256\times 256$、Patch 大小为 $16\times 16$，经过 $4\times 4$ Pixel Shuffle 后每帧会产生多少个视觉 Token？如果换用 $2\times 2$ Pixel Shuffle 呢？
<details>
<summary>点击查看第 2 题参考答案</summary>

原始 Patch 数为 $(256/16)^2 = 16\times 16 = 256$ 块。经 $4\times 4$（合并 16 块）后仅剩 $256 / 16 = \mathbf{16\text{ tokens}}$；经 $2\times 2$（合并 4 块）后为 $256 / 4 = \mathbf{64\text{ tokens}}$。
</details>

3. **【改代码看现象】**：打开 `ch10-transformer-vlm-vla.ipynb`，把第 1 格中的 `Q[2]`（本体状态 Token 的查询向量）改成 `[0, 0, 0, 0]` 模拟“零初始化状态投影”，或把 `K[2]` 放大 5 倍模拟未归一化的大数值力传感器读数直接拼进特征，看看注意力权重矩阵 $A$ 如何被瞬间劫持或稀释！
<details>
<summary>点击查看第 3 题参考答案</summary>

当 `K[2]` 未经归一化放大 5 倍时，所有行对状态 Token 的打分都会被极端放大，导致整张注意力矩阵向异常尺度坍缩（梯度爆炸/破坏预训练 VLM 原有特征分布）——这正是为什么像 `FM-VLA`、`FiLM-VLA` 在接入新物理模态时都坚持**分位数/标准归一化 + 零初始化投影层**！
</details>

## 11. 三句话小结

1. Transformer 自注意力通过 $\mathrm{softmax}(QK^\top/\sqrt{d_k})V$ 实现任意 Token 间的动态信息汇总，除以 $\sqrt{d_k}$ 防止高维点积方差爆炸使 softmax 梯度死锁。
2. VLM 先将图像切块并用 Pixel Shuffle 压缩（SmolVLA 压至 64 tokens/帧），与语言拼成前缀，再借 Cross-Attention 驱动轻量 Flow Matching Action Expert 生成 50 步动作块。
3. 源码核查揭示 SmolVLA 原生 `OBS_STATE` 强制截断为单步且压成仅占前缀 0.69% 的 1 个 Token，这直接决定了下一章力信号的接入架构设计。
