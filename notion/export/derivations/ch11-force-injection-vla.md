# B11 力信号怎么接进策略

## 1. 这一章要回答的问题

把腕部六维力（或力历史）接入 VLA 策略共有哪四种主流方式——**拼接到状态、单独做 Token、FiLM 仿射调制、MoE 动态门控**？各自数学公式与优缺点是什么？`TA-VLA`、`ForceVLA`、`ForceVLA2`、`FM-VLA` 分别用了哪种？为什么直接把力历史拼进 SmolVLA 的 `OBS_STATE` 极易失效？

## 2. 前置知识

- 必须先读 [B10 Transformer、VLM 与 VLA](ch10-transformer-vlm-vla.md)（理解 Transformer Token、注意力与 SmolVLA 源码前缀结构）与 [05 脉络二：力觉与触觉增强 VLA 及模仿学习](../05-track-02-force-tactile-policies.md)（脉络二图 5）；
- 所需数学基础：向量逐元素乘法（Hadamard 积 $\odot$）、Softmax 门控加权和；符号见 [B00 符号表](00-notation-table.md)。

## 3. 直觉

想象你正在看一部高清电影（128 个高维视觉 Token，每秒涌来百万像素信息），旁边有个小助手轻声提醒你“手里稍微有点阻力”（6 个低维力数字）。如果你把小助手的 6 个数字悄悄塞进电影字幕的角落里（**直接拼接到状态**），你的大脑（预训练视觉主干）会完全沉迷看画面、把那 6 个微弱数字彻底当耳旁风（**视觉压制 / 模态坍缩**）！于是研究者发明了三种更聪明的“叫醒大脑”的接法：给小助手发一张专属 VIP 席位卡坐到动作小脑旁边（**独立力 Token**）、让小助手直接握住整个电影屏幕的亮度和音量总旋钮（**FiLM 调制**），或者干脆设一位前台总控调度员——空手赶路时听视觉专家的、一碰到零件立刻把麦克风切给力觉专家（**MoE 门控路由**）！

**准确地说**，力觉接入的核心矛盾是**高维稠密视觉与低维稀疏力信号之间的信息密度与梯度不平衡**，以及**冻结/预训练 VLM 的特征分布保护**：四种接法分别通过线性拼接、注意力槽位分配、逐通道仿射缩放平移（$h' = \gamma \odot h + \beta$）和条件稀疏专家路由（$y = \sum_m w_m E_m(x)$）来重构力信号的梯度通路与因果权威度。**比方不成立之处**：“VIP 席位”或“音量旋钮”容易让人以为接法越复杂越好——但 [TA-VLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962)（CoRL）的严格设计空间消融证明，在有限真机示教数据（几十到几百条）下，过度复杂的时序注意力编码器反而容易过拟合，反而是**简单 MLP 压成 1 个 Token 精准插进 Action Expert 解码器**稳居最优！

## 4. 符号

| 符号 | 含义 | 形状 / 单位 |
| --- | --- | --- |
| $h \in \mathbb{R}^d$ | 待调制的中间隐藏特征向量（状态 Token 或动作专家隐层） | $\mathbb{R}^d$ |
| $c_f$ | 从力（或力历史）编码得到的物理条件向量 | $\mathbb{R}^{d_c}$ |
| $\gamma(c_f),\; \beta(c_f)$ | FiLM 网络输出的逐通道缩放向量与平移偏置向量 | 均属于 $\mathbb{R}^d$ |
| $\odot$ | 两个同维向量的逐元素乘法（Hadamard 积） | 逐分量相乘 |
| $E_m(x),\; w_m(x)$ | 第 $m$ 个 MoE 子专家输出及其动态路由门控权重（$\sum_m w_m = 1$） | $E_m \in \mathbb{R}^d,\; w_m \in [0, 1]$ |
| $Z_f^{(1:K)}$ | 如 `FM-VLA` 由 Force-VAE 编码得到的 $K$ 个力记忆 Token | $\mathbb{R}^{K\times d_h}$（FM-VLA $K=8$） |

## 5. 推导

> 来源声明：FiLM 层源自 *E. Perez et al., FiLM: Visual Reasoning with a General Conditioning Layer (AAAI 2018)*；四篇代表性力觉 VLA 的准确接法与公式**均核对自原论文 LaTeX 源码**：[TA-VLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962)（arXiv:2509.07962，Sec. 4.1–4.2）、[ForceVLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2505.22159) [代码](https://github.com/ft-robotic/ForceVLA)（arXiv:2505.22159，Sec. 4.2）、[ForceVLA2](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)（arXiv:2603.15169，Sec. 3.1–3.2 Eq. 6）、[FM-VLA](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2607.18231)（arXiv:2607.18231，Sec. 3.2.3 Eq. 3）及 [FiLM-VLA / How Force Enters Matters](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.36786)（arXiv:2611.36786，Sec. IV-B）。

### 5.1 四种力信号接入方式的数学形式与优缺点

#### 方式 1：拼接到本体状态（State Concatenation）
直接把当前 6D 腕力 $F_t$（或展平历史 $F_{t-k:t}$）拼在关节角 $q_t$ 后面，通过一层线性映射进入网络：

$$
z_{\text{state}} = W_s \begin{bmatrix} q_t \\ F_t \end{bmatrix} + b_s
$$

- **优点**：实现最简单，零架构改动。
- **致命缺点**：① 在训练分布里，视觉画面（机械臂下压高度）往往与接触力高度共线，线性层在权重衰减与海量视觉维度下极易把归因全交给视觉（**模态坍缩**，参见 `FiLM-VLA` 揭示的真机每次撞破力上限惨案）；② 放在冻结 VLM 前缀里甚至会破坏预训练视觉–语言特征空间（`ForceVLA` Table 3 证实把力早融合进 VLM 前缀在部分任务上直接跌到 **0%**！）。

#### 方式 2：独立力 Token 注入动作专家（Dedicated Force / Memory Tokens）
保持预训练 VLM 主干不动，把力或力历史用独立轻量编码器（MLP 或预训练 Force-VAE）映射成 $K$ 个专属 Token，**绕过 VLM 前缀，直接送入后半段的 Flow Matching Action Expert（解码器）**！例如 `FM-VLA`（Sec. 3.2.3 Eq. 3）把 $K=8$ 个 Force-VAE 潜记忆 Token $Z_f^{(1:K)}$ 经零初始化线性层投影后，**追加在带噪动作 Token 之后**：

$$
\underbrace{\bigl[a_k^{(1)},\dots,a_k^{(H)}\bigr]}_{\text{带噪动作 tokens}} \;\Big\|\; \underbrace{\bigl[Z_f^{(1)},\dots,Z_f^{(K)}\bigr]}_{\text{力记忆 tokens}} \;\Big\|\; \underbrace{\bigl[z_s\bigr]}_{\text{短程状态历史 token}}
$$

- **为什么追加在末尾？（精妙工程细节）**：这样前 $H$ 个带噪动作 Token 保留了预训练时的原始旋转位置编码（RoPE）序号，不打乱预训练动作先验！
- **优点**：彻底保护预训练 VLM，零初始化保证微调起步平稳，且与 Action Expert 的去噪步直接高频交互。
- **缺点**：如果力 Token 占比仍过小且缺乏防视觉捷径训练（如 Force dropout / 接触掩码），仍可能被交叉注意力里的大量视觉 Token 部分稀释。

#### 方式 3：FiLM 仿射调制（Feature-wise Linear Modulation）
不把力当作一个容易被忽略的普通输入维，而是让力条件向量 $c_f$ 产出与隐藏特征 $h$ 等维的**逐通道乘法门控缩放 $\gamma(c_f)$** 和**加性平移 $\beta(c_f)$**，强行对特征实施全局仿射调制：

$$
h' = \mathrm{FiLM}(h \mid c_f) = \gamma(c_f) \odot h + \beta(c_f) = \bigl(\mathbf{1} + \Delta\gamma(c_f)\bigr) \odot h + \beta(c_f)
$$

- **零初始化恒等技巧（`FiLM-VLA` Sec. IV-B）**：把预测 $\Delta\gamma$ 和 $\beta$ 的最后一层线性权重和偏置初始化为全 $0$，于是训练第 0 步时 $\gamma = \mathbf{1}, \beta = \mathbf{0} \implies h' = h$，**可以无缝“后装（Retrofit）”到任何已经训好的 VLA 权重上**！并且 `FiLM-VLA` 刻意把原始腕力从状态中掩码屏蔽，强迫全部力信息只走 FiLM 仿射通路——正因为乘法缩放 $\gamma(c_f)$ 与力幅值呈仿射外推关系，遇超分布外力时策略能自然产生**随外力单调增强的制动与退让**！
- **优点**：极低参数量、防视觉淹没能力极强、强外推单调性、即插即用。
- **缺点**：纯全局逐通道标量调制对极复杂的长程非马尔可夫力波形结构表达力略弱于多 Token 序列记忆。

#### 方式 4：稀疏混合专家门控路由（Force-Aware MoE）
准备多个专攻不同物理阶段或模态的子专家 MLP（$E_1, \dots, E_M$），由动态路由器（Gating Network）根据当前多模态/力特征实时打分并选择权重最大的专家组合处理（`ForceVLA` Sec. 4.2；`ForceVLA2` Sec. 3.2.2 Eq. 6）：

$$
\mathbf{w} = \mathrm{softmax}\!\bigl(W_g x\bigr), \qquad y(x) = \sum_{m \in \text{TopK}(\mathbf{w})} w_m \cdot E_m(x)
$$

在 `ForceVLA2` 中具体为视觉、本体状态、力觉三个专职 MLP 专家加权：$\mathbf{E}_{\text{MoE}} = \sum_{m\in\{V,S,F\}} w_m \cdot \texttt{Expert}_m(\mathbf{E}_{\text{cond}})$。
- **优点**：自然实现**阶段解耦**——自由空间未接触时路由给视觉专家，一碰卡槽立刻把路由权重切给力觉专家，缓解非接触期力噪声干扰与接触期视觉压制的阶段冲突！
- **缺点**：新增多组专家参数，数据量太小时存在路由器负载不均/路由坍缩风险，需要负载均衡损失与更多微调数据。

### 5.2 四篇代表论文各自用了哪一种？（逐篇核对原文）

| 代表论文 | 力信号形态 | 接入方式与准确位置（核对自原文） | 关键实证发现 |
| --- | --- | --- | --- |
| [TA-VLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962)（CoRL） | 关节力矩历史窗口 | **独立单 Token（MLP 压缩整段力矩历史）注入 Action Expert 解码器**（Sec. 4.1–4.2） | 有限微调数据下，单 Token + MLP 注入解码器胜过注入 VLM 编码器，也胜过 RNN / Attention 聚合器；附带辅助预测未来力矩将成功率从 78/100 再提到 86/100 |
| [ForceVLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2505.22159) [代码](https://github.com/ft-robotic/ForceVLA)（NeurIPS） | 单帧 6D 腕力 | **VLM 后 FVLMoE 稀疏路由融合**（Sec. 4.2） | Table 3 证明把力提前拼进 VLM 前缀在部分接触任务掉至 0%，必须放在 VLM 之后做融合 |
| [ForceVLA2](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)（CVPR） | 单帧 6D 腕力 + 力提示 | **VLM 层 Force Prompt + 动作专家侧 Cross-Scale MoE（3 模态专家）**（Sec. 3.1–3.2） | 输出升级为混合力–位控制，5 项任务平均成功率从 `ForceVLA` 的 35.0% 跃升至 **66.0%** |
| [FM-VLA](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2607.18231) | 整回合长程 6D 腕力历史 | **预训练 Force-VAE 压成 $K=8$ 个独立记忆 Token + 零初始化追加至动作专家后缀**（Sec. 3.2.3） | 揭露“历史长度捷径”，靠前拼随机长度高斯噪声破解，3 项双臂任务均值达 **83.3%** |
| *补充对照*：[FiLM-VLA / How Force Enters Matters](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.36786) | 单帧计算条件向量 $\hat{c}$ | **屏蔽原始腕力 + 零初始化 FiLM 仿射调制状态 Token**（Sec. IV-B） | 同数据同离线误差下，朴素拼接每次撞破力限，FiLM 100% 自主轻柔制动并通过反事实力探针 |

### 5.3 为什么“把力历史直接拼进 SmolVLA 的 `OBS_STATE`”大概率失效？

结合 [B10 Transformer、VLM 与 VLA](ch10-transformer-vlm-vla.md) 对 `huggingface/lerobot` 源码的逐行核查（`literature/01-vla-foundations.md` 第三节），把六维力历史硬拼进 SmolVLA 的 `OBS_STATE` 会连踩**四颗地雷**：
1. **源码强制截断历史**：`configuration_smolvla.py` 默认 `n_obs_steps = 1`，`modeling_smolvla.py` L464 直接写死取最后一帧 `[:, -1, :]`——不改代码，历史帧直接被删！
2. **32 维硬上限与暴力展平**：即便强行把 $k=10$ 帧 × 6 维 = 60 维力历史展平塞进单步状态，也直接撑爆 `max_state_dim = 32`；
3. **1/145 极端稀释 + 单向掩码**：即便改大 `max_state_dim`，单层 `nn.Linear` 依然把所有本体和力历史全挤进 **1 个前缀 Token**（仅占双视角 145 个 VLM 前缀 Token 的 **0.69%**），且注意力掩码禁止 128 个视觉 Token 反向看这个状态 Token；
4. **冻结 VLM 分布冲突**：默认 `train_expert_only=True` 锁死 SmolVLM2 前 16 层权重，强行把全新的高频六维力塞进冻结 VLM 前缀，极易复现 `ForceVLA` Table 3 的分布错配崩塌或 `FiLM-VLA` 的完全忽略力信号！

> **合理改造方向**（参考 `TA-VLA`、`FM-VLA`、`FiLM-VLA`、`GeoVLA` 与 SmolVLA 四篇 2026 改造先例）：**保持预训练 VLM 处理图像与语言（并视需要解冻视觉编码器防像素噪声坍塌），另建并行物理分支处理力–位移历史并输出低维物理/形变表征 $z_t$，在 VLM 之后以“独立 Token + FiLM 调制”注入 Flow Matching Action Expert！**

## 6. 手算例子

### 算例 A：FiLM 仿射调制手算

设某隐藏特征 $h = [1.0,\; -0.5,\; 2.0,\; 0.5]^\top$，力条件网络算出缩放 $\gamma = [1.2,\; 0.8,\; 0.5,\; 1.0]^\top$、平移 $\beta = [0.1,\; -0.1,\; -0.5,\; 0.0]^\top$。逐分量手算 $h' = \gamma \odot h + \beta$：
- 第 1 维：$1.2 \times 1.0 + 0.1 = \mathbf{1.30}$
- 第 2 维：$0.8 \times (-0.5) + (-0.1) = -0.4 - 0.1 = \mathbf{-0.50}$
- 第 3 维：$0.5 \times 2.0 + (-0.5) = 1.0 - 0.5 = \mathbf{0.50}$（该通道受外力显著压低！）
- 第 4 维：$1.0 \times 0.5 + 0.0 = \mathbf{0.50}$

得 $h' = [1.30,\; -0.50,\; 0.50,\; 0.50]^\top$。当零初始化 $\Delta\gamma = \mathbf{0}, \beta = \mathbf{0}$ 时，$\gamma = \mathbf{1}$，精确退化为恒等映射 $h' = h$。

### 算例 B：MoE 动态门控路由手算

设视觉专家输出推进动作 $E_V = [1.0,\; 0.0]^\top$，力觉专家输出减载退让动作 $E_F = [0.0,\; -1.0]^\top$。
- **接触受力阶段**：路由器打分 $[0.5,\; 2.5]$。作差归一化：$e^{0.5-2.5} = e^{-2} \approx 0.1353,\; e^0 = 1.0$，分母 $1.1353$，得权重：

$$
w_V = \frac{0.1353}{1.1353} = \mathbf{0.1192}, \qquad w_F = \frac{1.0}{1.1353} = \mathbf{0.8808}
$$

融合输出 $y = 0.1192[1, 0]^\top + 0.8808[0, -1]^\top = \mathbf{[0.1192,\; -0.8808]^\top}$（主导权瞬间交给力觉退让专家！）。反之自由空间打分 $[2.5, 0.5]$ 时，权重翻转为 $[0.8808, 0.1192]$，输出 $[0.8808, -0.1192]^\top$。

## 7. 代码验证

- **配套 Notebook**：[`notion/notebooks/ch11-force-injection-vla.ipynb`](../../notebooks/ch11-force-injection-vla.ipynb)
- **已核对一致的输出数字**：
  - FiLM 调制：`h_film = [1.3, -0.5, 0.5, 0.5]`，零初始化恒等误差 `0.0`；
  - MoE 门控：接触阶段权重 `[0.1192, 0.8808]`，输出 `[0.1192, -0.8808]`；
  - **高维视觉淹没 vs FiLM 反事实力探针玩具实验**（64 维强共线视觉 + 1 维力 $F$，理想动作 $-1.0 + 0.5F$）：
    - **朴素拼接**学到的力权重被 64 维视觉瓜分至仅 **`w_F = 0.0307`**（不到理想 0.50 的 1/16！），因此在固定“未接触画面”下哪怕人为注入高达 **`6.0 N`** 的危险外力，朴素拼接依然输出 **`-0.82`**（继续猛往下压！）；
    - **FiLM 仿射调制**则随外力完美单调响应：`0 N -> -1.00`，`1 N -> -0.50`，`2 N -> 0.00（停止）`，`4 N -> +1.00（退让）`，`6 N -> +2.00（加速回退）`！

## 8. 常见误解

1. **误解一：“既然把力拼进状态不好，那我直接把原始六维力同时拼进状态、又再加一个 FiLM，双保险肯定更强！”**
   - **纠正**：[FiLM-VLA / How Force Enters Matters](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.36786)（Sec. IV-B）专门做消融反驳了“双保险”——把同样的原始腕力保留在状态里会导致模型仍有一部分路径靠记忆状态里的视觉–力伪相关作弊，削弱 FiLM 通路的因果权威度与反事实外推单调性；因此 `FiLM-VLA` 显式**屏蔽（Mask）状态里的原始腕力**，让全部力信息干净地单通道经 FiLM 进入。
2. **误解二：“力觉 VLA 的唯一架构创新空间就是发明第五种接法。”**
   - **纠正**：看 [11 竞争地图](../11-competitive-map.md) 竞争地图就知道，2025–2026 年在刚体任务上研究“力怎么接进 VLA”已有超过 95 篇检索命中工作（含 4 篇直接改造 SmolVLA），单纯卷接法本身已极难打动顶会审稿人！选对稳健接法（VLM 后独立 Token + FiLM 调制）是工程基本功，真正的顶会增量必须落在“弱刚性构件的物理可辨识形变估计 + 形变约束柔顺闭环”上！

## 9. 和本项目 / 论文的关系

> 📌 **【已核实的事实】** [HapticVLA](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15257) [代码](https://github.com/huggingface/lerobot)、[VT-Bridge](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.22606)、[ForceRFT](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.22840) 与 [MIM-VLA](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.08425)（均为 2026 年工作）已经提供了 4 个直接基于 SmolVLA-450M 接入触觉/腕力/电机电流的公开先例（全部避开了粗暴修改冻结 VLM 前缀，详见 [04 脉络一：VLA 与通用机器人策略底座](../04-track-01-vla-foundations.md) 与 [05 脉络二：力觉与触觉增强 VLA 及模仿学习](../05-track-02-force-tactile-policies.md)）；[Compliance for Free](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.19976) [代码](https://icra2027.github.io/free-compliance/)进一步提出训练期 Force dropout + 随机力偏置注入来对抗高维视觉淹没。

> 🧭 **【Gemini 的判断】** 本章内容直接帮助团队读懂 [ForceVLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2505.22159) [代码](https://github.com/ft-robotic/ForceVLA)、[ForceVLA2](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)、[TA-VLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962)、[FM-VLA](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2607.18231) 与 [FiLM-VLA / How Force Enters Matters](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.36786) 五篇核心论文的方法论公式，同时为未来重构 `DeformForceVLA` 的 SmolVLA 接入模块提供现成的避坑设计蓝图。

## 10. 练习

1. **【手算】零初始化 FiLM 第一步微调**：设初始状态特征 $h = [2.0, -1.0]^\top$，微调几步后 FiLM 增量输出 $\Delta\gamma = [-0.25, +0.50]^\top$、$\beta = [0.20, -0.30]^\top$，请手算调制后的 $h' = (1 + \Delta\gamma)\odot h + \beta$。
<details>
<summary>点击查看第 1 题参考答案</summary>

$\gamma = [1 - 0.25,\; 1 + 0.50]^\top = [0.75,\; 1.50]^\top$；
$h'_1 = 0.75\times 2.0 + 0.20 = \mathbf{1.70}$，$h'_2 = 1.50\times(-1.0) - 0.30 = \mathbf{-1.80}$。即 $h' = [1.70,\; -1.80]^\top$。
</details>

2. **【手算】三专家 MoE 权重计算**：在 `ForceVLA2` 的三模态 MoE（$V, S, F$）中，某帧路由器打分为 $[0, 0, \ln 8]$，请手算三个专家的 Softmax 路由权重 $[w_V, w_S, w_F]$。
<details>
<summary>点击查看第 2 题参考答案</summary>

$e^0 = 1,\; e^0 = 1,\; e^{\ln 8} = 8$，总和 $1 + 1 + 8 = 10$！故路由权重为 $w_V = \mathbf{0.10},\; w_S = \mathbf{0.10},\; w_F = \mathbf{0.80}$（80% 算力与表达权瞬间切给力觉专家）。
</details>

3. **【改代码看现象】**：打开 `ch11-force-injection-vla.ipynb`，把玩具实验中的视觉维度从 `64` 改成 `4` 或 `256`，或者把岭回归正则 `lam` 从 `10.0` 改成 `0.01`，观察朴素拼接学到的单维力权重 `w_F` 如何随视觉维度暴涨而被急速稀释！
<details>
<summary>点击查看第 3 题参考答案</summary>

当视觉维度升到 `256`（仍远小于真实 ViT 的上千维特征！）时，朴素拼接学到的 `w_F` 暴跌至不足 `0.008`，反事实力探针下哪怕施加 `6.0 N` 外力输出仍死死停在 `-0.95`；这用极简线性代数直观重现了为什么高维视觉在拼接架构下必然淹没低维力觉。
</details>

## 11. 三句话小结

1. 接触力接入 VLA 主要有状态拼接、独立力 Token（`TA-VLA` / `FM-VLA`）、FiLM 仿射调制（`FiLM-VLA`）与 VLM 后 MoE 路由（`ForceVLA` / `ForceVLA2`）四种范式。
2. 直接把力历史硬塞进 SmolVLA 原生 `OBS_STATE` 会触发单步截断、32 维上限、0.69% Token 极度稀释与视觉淹没四重雷区。
3. 工程最佳实践是保持 VLM 专注视–语理解（按需解冻视觉），在 VLM 之后以零初始化的独立物理 Token 或 FiLM 通道将力历史与显式形变注入 Action Expert，并用反事实力探针检验其真实因果权威。
