# B09 扩散策略与 Flow Matching

## 1. 这一章要回答的问题

为什么传统均方误差（MSE）模仿学习会在多路径绕障时撞墙，而 **Flow Matching（流匹配）** 与 **Diffusion Policy（扩散策略）** 怎样从一团高斯随机噪声出发、沿着学到的速度场分几步欧拉积分生成高质量连续动作块？它们的训练损失和公式分别是什么？

## 2. 前置知识

- 必须先读 [B08 模仿学习](ch08-imitation-learning.md)（理解行为克隆 MSE 损失、动作块与第 10 节练习 2 的多峰均值坍缩）；
- 所需数学基础：高斯分布、常微分方程（ODE）欧拉法数值积分、向量的欧氏范数平方；符号见 [B00 符号表](00-notation-table.md)。

## 3. 直觉

假设要把 1 mm 铝板绕过一根挡路的定位销插进卡槽：人类示范里一半从销子左边绕（动作 $-2$），一半从右边绕（动作 $+2$）。上一章看到，如果拿普通神经网络最小化均方误差（MSE），网络为了“两头讨好”会输出平均数 $0$——让铝板笔直撞死在定位销上！**Flow Matching** 的聪明做法是：不再直接猜最终动作，而是把动作生成变成“**画水流速度图**”——先把一把随机撒出的高斯噪声点（$\tau = 0$）放进水里，训练神经网络预测每个位置、每个流时刻的水流速度 $v_\theta(x^{(\tau)}, \tau)$，让不同区域（左半边 / 右半边）的噪声点顺着水流分别平稳流向左岸（$-2$）或右岸（$+2$），推理时只需用几步简单的欧拉步进，就能把任意随机起点精准送到合法动作峰上！

**准确地说**，条件流匹配（Conditional Flow Matching, Lipman et al. 2022；$\pi_0$ 与 `SmolVLA` 均采用此机制）在标准高斯噪声 $x^{(0)} = \boldsymbol{\varepsilon} \sim \mathcal{N}(\mathbf{0}, I)$ 与真实示教动作块 $x^{(1)} = \mathbf{A}_t$ 之间构造最简单的**直线插值路径** $x^{(\tau)} = (1-\tau)x^{(0)} + \tau x^{(1)}$，训练速度网络 $v_\theta(x^{(\tau)}, \tau, \mathbf{o}_t)$ 拟合恒定目标速度 $x^{(1)} - x^{(0)}$；虽然单个噪声–样本对 $(x^{(0)}, x^{(1)})$ 是随机配对的、不同对的直线会交叉，但数学上可以严格证明，最小化单对条件流匹配损失的梯度与最小化真实**边缘概率流**（把整个噪声分布整体搬运到整个真实动作分布的全局速度场）损失的梯度**完全等价**！**比方不成立之处**：① “水流”容易让人误以为这里的生成时间 $\tau \in [0, 1]$ 就是真实物理世界里机器人走动的秒表时间 $t$——**完全不是一回事！**在真实机器人的**每一个控制瞬间 $t$**（比如第 3.20 秒），模型都在神经网络内部瞬间把虚拟去噪时间 $\tau$ 从 $0$ 积分到 $1$（走完 10 步欧拉），吐出该时刻的整段未来动作块（详见 [B13 常见困惑（FAQ）](13-common-confusions.md) 常见困惑）；② 虽称“直线插值”，多条交叉直线取条件平均后的真实水流积分轨迹在前期其实是**弯曲分叉**的（见第 8 节误解二）。

## 4. 符号

| 符号 | 含义 | 形状 / 单位 |
| --- | --- | --- |
| $t$ | 真实物理世界机器人控制时间步（下标，如 $\mathbf{A}_t, \mathbf{o}_t$） | 离散整数步 |
| $\tau \in [0, 1]$ | Flow Matching 虚拟生成时间（一律写作上标或括号参数，与 $t$ 无关） | 标量，无量纲 |
| $\mathbf{A}_t = [a_t,\dots,a_{t+H-1}]$ | 目标干净动作块（1D 玩具记为 $x^{(1)}$） | $\mathbb{R}^{H\times d_a}$（SmolVLA $H=50$） |
| $\boldsymbol{\varepsilon} \sim \mathcal{N}(\mathbf{0}, I)$ | 起始标准高斯随机噪声（1D 玩具记为 $x^{(0)}$；区别于第 8 章出错率 $\epsilon$） | 同 $\mathbf{A}_t$ 形状 |
| $\mathbf{A}_t^\tau$（或 $x^{(\tau)}$） | 流时刻 $\tau$ 处的插值带噪动作 | 同 $\mathbf{A}_t$ 形状 |
| $p_{\text{path}}(\mathbf{A}_t^\tau \mid \mathbf{A}_t)$ | 给定目标动作 $\mathbf{A}_t$ 后，加噪插值路径的概率分布（原论文常记作 $q(\mathbf{A}_t^\tau \mid \mathbf{A}_t)$） | 条件高斯分布 |
| $\mathbf{v}_\theta(\mathbf{A}_t^\tau, \tau, \mathbf{o}_t)$ | 参数为 $\theta$ 的速度场预测网络（VLA 中的动作专家 Action Expert） | 输出同 $\mathbf{A}_t$ 形状 |
| $\mathbf{u}(\mathbf{A}_t^\tau \mid \mathbf{A}_t)$ | 给定目标样本时的条件目标速度场 | 同 $\mathbf{A}_t$ 形状 |
| $\delta_{\text{step}} = 1/N_{\text{ode}}$ | 欧拉积分步长（SmolVLA / $\pi_0$ 默认 $N_{\text{ode}}=10 \implies 0.1$） | 标量，无量纲 |

## 5. 推导

> 来源声明：Flow Matching 理论框架依据 *Y. Lipman et al., Flow Matching for Generative Modeling (ICLR 2023)*；下列机器人动作块损失与欧拉积分公式**直接核对自三篇原论文 LaTeX 源码**：[π0](../18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2410.24164)（arXiv:2410.24164，Sec. IV）、[SmolVLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2506.01844) [代码](https://github.com/huggingface/lerobot)（arXiv:2506.01844，Sec. 3.1）与 [Diffusion Policy](../18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2303.04137)（arXiv:2303.04137，Sec. 2.1–2.2 Eq. 1–3）。

### 5.1 Flow Matching 的直线插值路径与训练损失（核对自 $\pi_0$ 与 SmolVLA 原文）

我们想让模型学会条件动作分布 $p(\mathbf{A}_t \mid \mathbf{o}_t)$。采用最直观的**线性（最优传输，即两点间搬运代价最小的直线）插值路径**（记噪声为 $x^{(0)} = \boldsymbol{\varepsilon} \sim \mathcal{N}(\mathbf{0}, I)$，真实示教动作为 $x^{(1)} = \mathbf{A}_t$）：

$$
\mathbf{A}_t^\tau = (1 - \tau)\,\boldsymbol{\varepsilon} + \tau\,\mathbf{A}_t, \qquad \tau \in [0, 1]
$$

1. **检查两端点**：当 $\tau = 0$ 时，$\mathbf{A}_t^0 = \boldsymbol{\varepsilon}$（纯高斯噪声）；当 $\tau = 1$ 时，$\mathbf{A}_t^1 = \mathbf{A}_t$（目标真实动作块）。给定 $\mathbf{A}_t$ 和 $\tau$ 时，$\mathbf{A}_t^\tau$ 的条件概率分布就是高斯分布 $q(\mathbf{A}_t^\tau \mid \mathbf{A}_t) = \mathcal{N}(\tau \mathbf{A}_t,\; (1-\tau)^2 I)$（注：$\pi_0$ 原文 Sec. IV 写作 $\mathcal{N}(\tau \mathbf{A}_t,\; (1-\tau) I)$，严格按 $\mathbf{A}_t^\tau = \tau \mathbf{A}_t + (1-\tau)\boldsymbol{\varepsilon}$ 计算方差应为 $(1-\tau)^2 I$；此处分布符号 $q$ 沿用 $\pi_0$ 与 `SmolVLA` 原论文记号，区别于四元数与模态坐标）。
2. **对虚拟时间 $\tau$ 求导，得到沿这条直线行走的真实瞬时速度**：

$$
\mathbf{u}(\mathbf{A}_t^\tau \mid \mathbf{A}_t) = \frac{d\,\mathbf{A}_t^\tau}{d\tau} = \mathbf{A}_t - \boldsymbol{\varepsilon} \quad \text{（一维记号即 } x^{(1)} - x^{(0)}\text{）}
$$

3. **训练损失函数（$\pi_0$ Sec. IV 原式）**：每次训练随机抽一条示教 $(\mathbf{o}_t, \mathbf{A}_t)$、随机采一份噪声 $\boldsymbol{\varepsilon} \sim \mathcal{N}(\mathbf{0}, I)$、随机采一个流时刻 $\tau \in [0, 1]$（$\pi_0$ 与 SmolVLA 均采用强调低 $\tau$ 高噪声区的 Beta 分布采样 $\tau$，对 $\tau$ 取期望），构造 $\mathbf{A}_t^\tau$ 后最小化预测速度与目标速度的均方误差：

$$
\mathcal{L}^{\tau}(\theta) = \mathbb{E}_{\tau,\; p(\mathbf{A}_t \mid \mathbf{o}_t),\; q(\mathbf{A}_t^\tau \mid \mathbf{A}_t)} \left[ \left\| \mathbf{v}_\theta(\mathbf{A}_t^\tau, \tau, \mathbf{o}_t) - \mathbf{u}(\mathbf{A}_t^\tau \mid \mathbf{A}_t) \right\|_2^2 \right]
$$

在一维无条件简化记号下，它正是任务书中的核心形式：

$$
\mathcal{L}_{\text{FM}}(\theta) = \mathbb{E}_{x^{(0)}, x^{(1)}, \tau} \left[ \left\| v_\theta(x^{(\tau)}, \tau) - \bigl(x^{(1)} - x^{(0)}\bigr) \right\|_2^2 \right], \qquad x^{(\tau)} = (1-\tau)x^{(0)} + \tau x^{(1)}
$$

4. **为什么这个简单回归不会像普通 BC 那样坍缩到 0？（关键直觉，推导（非原文））**
   注意：在起点 $\tau = 0$ 时，噪声 $x^{(0)}$ 与目标 $x^{(1)}$ 彼此独立，所以 $x^{(0)} = +0.5$ 配到 $+2$ 和配到 $-2$ 的概率一模一样（各 50%），起初的条件平均速度甚至略微向中间收拢（$\mathbb{E}[x^{(1)} - x^{(0)} \mid x^{(0)}] = 0 - 0.5 = -0.5$）。**真正把水流干净劈向两峰的机制发生在 $\tau > 0$ 进入中间时刻之后**：假设某粒子在 $\tau = 0.5$ 时位于 $x^{(0.5)} = +1.0$——如果它来自右峰 $+2$，反推出发点 $x^{(0)} = \frac{1.0 - 0.5\times 2}{0.5} = \mathbf{0.0}$（正处标准高斯钟形曲线概率密度最高的核心峰顶！）；但如果它来自左峰 $-2$，反推出发点 $x^{(0)} = \frac{1.0 - 0.5\times(-2)}{0.5} = \mathbf{+4.0}$（落在 $4\sigma$ 远侧极低概率尾部，密度小了近 3000 倍！）。因此最小化均方误差学到的条件期望速度 $v^*(x^{(\tau)}, \tau) = \mathbb{E}[x^{(1)} - x^{(0)} \mid x^{(\tau)}]$ 在 $x^{(\tau)} > 0$ 一侧几乎 100% 指向右峰 $+2$，在 $x^{(\tau)} < 0$ 一侧指向左峰 $-2$，自然劈出两条清晰分岔的绕障水流！

### 5.2 推理期：用前向欧拉法（Forward Euler）积分几步生成动作

训练完成后，模型已学会连续速度场 $\frac{d\mathbf{A}_t^\tau}{d\tau} = \mathbf{v}_\theta(\mathbf{A}_t^\tau, \tau, \mathbf{o}_t)$。推理时给定实时观测 $\mathbf{o}_t$：
- 第 0 步：随机采样一个纯噪声起点 $\mathbf{A}_t^{0} \sim \mathcal{N}(\mathbf{0}, I)$；
- 将 $[0, 1]$ 等分成 $N_{\text{ode}}$ 步（$\pi_0$ 与 SmolVLA 默认仅需 **$N_{\text{ode}} = 10$ 步**，步长 $\delta_{\text{step}} = 0.1$），重复执行前向欧拉迭代（$\pi_0$ Sec. IV 原式）：

$$
\mathbf{A}_t^{\tau + \delta_{\text{step}}} = \mathbf{A}_t^\tau + \delta_{\text{step}}\,\mathbf{v}_\theta(\mathbf{A}_t^\tau, \tau, \mathbf{o}_t)
$$

走完 10 步到达 $\tau = 1$ 时，$\mathbf{A}_t^1$ 就是直接可下发给机器人的干净连续动作块！因为路径被拉直成了近似直线，10 步欧拉误差就已经极小，而且观测前缀 $\mathbf{o}_t$ 在 VLM 中算出的注意力键值缓存（**KV-Cache**，把图像和指令特征只算 1 次存起来反复查表）只需计算 **1 次**，10 步去噪只需反复跑轻量的**动作专家（Action Expert）**！

> **核对原论文与源码抓到的极重要符号细节（防写代码掉坑！）**：
> - **`π0`（arXiv:2410.24164, Sec. IV）**：插值 $\mathbf{A}_t^\tau = \tau \mathbf{A}_t + (1-\tau)\boldsymbol{\varepsilon}$（$\tau=0$ 为噪声，$\tau=1$ 为动作），求导得目标速度 $\mathbf{u} = \mathbf{A}_t - \boldsymbol{\varepsilon}$，推理沿 $\tau = 0 \to 1$ 以正步长 $+\delta_{\text{step}}$ 积分；
> - **`SmolVLA` 的 `lerobot` 官方源码（`modeling_smolvla.py`）**：采用相反时间箭头——插值写为 **$\mathbf{A}_t^\tau = \tau \boldsymbol{\varepsilon} + (1-\tau)\mathbf{A}_t$**（此时 $\tau=1$ 才是噪声 $\boldsymbol{\varepsilon}$，$\tau=0$ 才是干净动作 $\mathbf{A}_t$），对 $\tau$ 求导恰好得 **$\mathbf{u} = \boldsymbol{\varepsilon} - \mathbf{A}_t$**，推理时沿 $\tau = 1 \to 0$ 以负步长 $-\delta_{\text{step}}$ 积分，负负得正回到动作 $\mathbf{A}_t$！（特别提醒：`SmolVLA` arXiv v1 论文 Sec. 3.1 文字印刷中把插值式误沿用了 $\pi_0$ 的 $\tau\mathbf{A}_t + (1-\tau)\boldsymbol{\varepsilon}$，同时却配了源码的 $\mathbf{u} = \boldsymbol{\varepsilon} - \mathbf{A}_t$；自己写代码复现时务必保持“插值式、导数符号、积分方向”三者严格配套，千万别混用！）

### 5.3 一段话说清：Diffusion Policy（扩散策略）与 Flow Matching 的关系

**Diffusion Policy**（[Diffusion Policy](../18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2303.04137)，Sec. 2.1–2.2）基于**去噪扩散概率模型（DDPM）**，把动作生成建模为带随机噪声注入的 $K$ 步随机去噪过程（类似物理学中带热扰动的“随机朗之万”下坡找谷底，原文 Eq. 1）：

$$
\mathbf{x}^{k-1} = \alpha\bigl(\mathbf{x}^k - \gamma\,\epsilon_\theta(\mathbf{x}^k, k) + \mathcal{N}(0, \sigma^2 I)\bigr)
$$

其中 $\mathbf{x}^K$ 是起始纯噪声、$\mathbf{x}^0$ 是最终干净动作、$k$ 是倒数去噪步号、$\epsilon_\theta(\mathbf{x}^k, k)$ 是预测当前噪声分量的神经网络，$\alpha, \gamma, \sigma$ 是随步号预设的缩放与噪声步长表（Noise Schedule）；训练时给干净动作 $\mathbf{x}^0$ 加上噪声 $\boldsymbol{\varepsilon}^k$，让网络预测加入的噪声（原文 Eq. 3）：$\mathcal{L} = \mathrm{MSE}\bigl(\boldsymbol{\varepsilon}^k,\; \epsilon_\theta(\mathbf{x}^0 + \boldsymbol{\varepsilon}^k, k)\bigr)$。它和 Flow Matching 本质上是同一家族的**连续生成式概率流模型**（扩散的随机微分方程 **SDE** 对应一条去掉随机扰动的确定性常微分方程 **ODE** 概率流）：区别在于传统 DDPM 走的是弯曲加噪–去噪曲线（常需 50–100 步，或借快速采样器 **DDIM** 压到 10–16 步），而 **Flow Matching 直接拉直为最优传输直线路径**，训练公式更简洁、无需复杂噪声表调参，推理仅需 5–10 步确定性欧拉积分（结合把多步拉成一步的**一致性蒸馏**，如 `FlowPolicy`，甚至可压至 1 步），因此成为 2024–2026 年新一代 VLA（$\pi_0$、SmolVLA、GR00T N1、ForceVLA、ForceFlow）的事实标准动作头。

## 6. 手算例子

### 算例 A：单步 Flow Matching 损失手算

取噪声起点 $x^{(0)} = -0.5$，目标干净动作 $x^{(1)} = +1.5$，随机采到虚拟流时刻 $\tau = 0.4$：
1. 插值带噪动作：$x^{(0.4)} = (1 - 0.4)\times(-0.5) + 0.4\times 1.5 = -0.30 + 0.60 = \mathbf{0.30}$；
2. 目标真实速度：$u = x^{(1)} - x^{(0)} = 1.5 - (-0.5) = \mathbf{2.00}$；
3. 若当前网络预测速度 $v_\theta(0.30, 0.4) = 1.80$，则该样本的训练损失为：

$$
\ell = (1.80 - 2.00)^2 = (-0.20)^2 = \mathbf{0.0400}
$$

### 算例 B：2 步前向欧拉推理手算（$\delta_{\text{step}} = 0.5$）

从随机噪声 $x^{(0)} = 0.0$ 出发，假设训练好的速度网络给出 $v_\theta(0.0, 0.0) = 1.6$ 与 $v_\theta(0.8, 0.5) = 1.4$：
- 第 1 步（$\tau: 0.0 \to 0.5$）：$x^{(0.5)} = 0.0 + 0.5 \times 1.6 = \mathbf{0.80}$；
- 第 2 步（$\tau: 0.5 \to 1.0$）：$x^{(1.0)} = 0.80 + 0.5 \times 1.4 = \mathbf{1.50}$！

### 算例 C：1D 双峰绕障真实训练对照（配套 Notebook 实测）

目标分布设为双峰 $0.5\mathcal{N}(-2, 0.15^2) + 0.5\mathcal{N}(+2, 0.15^2)$（定义“落入两峰区间”为 $|x^{(1)} + 2| < 0.5$ 或 $|x^{(1)} - 2| < 0.5$，“中间障碍死区”为 $|x^{(1)}| < 0.5$，其余为峰外过渡区）。用纯 NumPy 训练一个仅 2 层（64 隐藏单元）的 MLP 速度场 2000 步（耗时不足 1 秒）：
- **MSE 行为克隆**：输出恒定坍缩在 **`+0.0046`**（100% 正撞障碍物！）；
- **Flow Matching（1 步欧拉）**：直线跨步过大、弯折不足，92.7% 样本仍掉在中间死区；
- **Flow Matching（5 步欧拉）**：95.2% 精准落入左右两峰，死区率骤降至 1.0%；
- **Flow Matching（10 步欧拉，SmolVLA / $\pi_0$ 默认步数）**：左峰均值 **`-1.955`**、右峰均值 **`+1.971`**，**97.6%** 精准落入两峰，仅 **0.2%** 落入中间死区（剩余 2.2% 落在峰外侧过渡区 $|x^{(1)}|\in[0.5, 1.5]$ 或 $>2.5$）！
- **Flow Matching（20 步欧拉）**：**98.8%** 落入两峰，死区仅 **0.1%**！

## 7. 代码验证

- **配套 Notebook**：[`notion/notebooks/ch09-diffusion-flow-matching.ipynb`](../../notebooks/ch09-diffusion-flow-matching.ipynb)（零 PyTorch 依赖，纯 NumPy 实现 MLP 反向传播与 Adam 优化，普通 CPU 约 1 秒跑完！）
- **已核对一致的输出数字**：
  - 手算例：`x_tau = 0.3000`，`u = 2.0000`，`loss = 0.0400`，2 步欧拉终点 `1.5000`；
  - 双峰真实训练：Step 1 损失 `5.0960` $\to$ Step 2000 降至 `1.9341`（注意：条件配对本身含随机噪声方差，理论最低损失不为 0！）；
  - 10 步欧拉 1000 样本统计：两峰命中率 **`97.6%`**，死区误入率 **`0.2%`**。

![图 14（第 9 章）：ch09-diffusion-flow-matching.ipynb 纯 NumPy 真实训练的 1D Flow Matching 10 步欧拉轨迹（左，清晰分裂绕开红色障碍死区）与 1000 样本生成直方图 vs MSE 行为克隆均值坍缩（右）。](../../figures/fig14-flow-matching-1d.svg)

*图 14（第 9 章）：ch09-diffusion-flow-matching.ipynb 纯 NumPy 真实训练的 1D Flow Matching 10 步欧拉轨迹（左，清晰分裂绕开红色障碍死区）与 1000 样本生成直方图 vs MSE 行为克隆均值坍缩（右）。*

## 8. 常见误解

1. **误解一：“为什么我训练 Flow Matching 时，MSE 损失降到 1.9 就不降了？是不是模型欠拟合没训好？”**
   - **纠正**：绝不是没训好！因为每次训练都是把**完全独立采样的随机噪声 $x^{(0)}$** 与**随机目标样本 $x^{(1)}$** 配对，在 $\tau$ 较小时，穿过同一个位置 $x^{(\tau)}$ 的直线有的通向左峰 $-2$、有的通向右峰 $+2$，所以真实目标速度 $x^{(1)} - x^{(0)}$ 在给定 $x^{(\tau)}$ 下存在**不可消除的条件方差（贝叶斯下界 $> 0$）**！看图 14：虽然训练损失停在 1.93，生成分布却已经 97.6% 完美复现双峰！
2. **误解二：“既然 Flow Matching 的目标路径是直线，那我直接 1 步欧拉积分（$\delta_{\text{step}}=1.0$）不就能一步到位了吗？”**
   - **纠正**：只有单对 $(x^{(0)}, x^{(1)})$ 是直线，但网络学到的是**多条交叉直线的条件期望速度场** $v^*(x^{(\tau)}, \tau)$——看图 14 左图，真实积分轨迹在 $\tau \in [0, 0.5]$ 处其实是**弯曲分叉**的！所以 1 步欧拉会产生严重截断误差（92.7% 掉进中间死区），必须走 5–10 步（或额外做 Rectified Flow / Consistency Flow 蒸馏如 `FlowPolicy`）才能弯进正确模态。

## 9. 和本项目 / 论文的关系

> 📌 **【已核实的事实】** [SmolVLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2506.01844) [代码](https://github.com/huggingface/lerobot)（Sec. 3.1）、[π0](../18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2410.24164)（Sec. IV）、[GR00T N1](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2503.14734)、[ForceVLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2505.22159) [代码](https://github.com/ft-robotic/ForceVLA)、[ForceVLA2](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)、[FM-VLA](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2607.18231) 与 [ForceFlow](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2605.11048) [代码](https://github.com/JokerESC/ForceFlow) 全部采用 Flow Matching 作为连续动作块生成器；[Diffusion Policy](../18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2303.04137) 与 [Reactive Diffusion Policy / RDP](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2503.02881) 采用 DDPM/DDIM 扩散策略；[FlowPolicy](../18-literature-database.md)（2025）[原文](https://doi.org/10.1609/aaai.v39i14.33617)（AAAI）通过一致性流匹配实现 1 步 7× 加速；[HapticVLA](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15257) [代码](https://github.com/huggingface/lerobot) 在 SmolVLA 上用触觉安全奖励加权 Flow Matching 损失。

> 🧭 **【Gemini 的判断】** Flow Matching 天生具备一项极具潜力的特性：**从不同初始高斯噪声 $\boldsymbol{\varepsilon}^{(1)},\dots,\boldsymbol{\varepsilon}^{(M)}$ 出发，可以在毫秒级并行采样出 $M$ 条不同的合法候选动作块**。在候选故事线 A（见 [13 候选方向（讨论中）](../13-candidate-directions.md)，讨论中）里，借鉴 [Visual Predicted Force](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.04741) [代码](https://visual-force.github.io/) 的思路，利用显式形变估计 $\hat{z}_t$ 在推理期对多条 Flow Matching 候选动作块做形变安全筛选，正是让 $z_t$ 因果主导安全决策的关键机制之一。

## 10. 练习

1. **【手算】验证 `modeling_smolvla.py` 的反向时间步约定**：沿用算例 A（噪声 $\boldsymbol{\varepsilon} = -0.5$，目标动作 $\mathbf{A}_t = +1.5$），按 `lerobot` 源码的反向插值约定 $\mathbf{A}_t^\tau = \tau \boldsymbol{\varepsilon} + (1-\tau)\mathbf{A}_t$ 与导数 $\mathbf{u}_{\text{smol}} = \boldsymbol{\varepsilon} - \mathbf{A}_t$：请先核对 $\tau=1$ 时 $\mathbf{A}_t^1 = \boldsymbol{\varepsilon} = -0.5$，再假设理想速度场恒等于 $\mathbf{u}_{\text{smol}}$，用 2 步负步长 $\Delta\tau = -0.5$ 从 $\tau=1$ 积分到 $\tau=0$，验证终点是否精确等于 $+1.5$。
<details>
<summary>点击查看第 1 题参考答案</summary>

将 $\tau=1$ 代入 $\tau\boldsymbol{\varepsilon} + (1-\tau)\mathbf{A}_t$ 得 $\mathbf{A}_t^1 = \boldsymbol{\varepsilon} = -0.5$；导数 $\mathbf{u}_{\text{smol}} = -0.5 - 1.5 = -2.0$。
第 1 步（$\tau: 1.0 \to 0.5$）：$x^{(0.5)} = -0.5 + (-0.5)\times(-2.0) = -0.5 + 1.0 = +0.5$；
第 2 步（$\tau: 0.5 \to 0.0$）：$x^{(0.0)} = +0.5 + (-0.5)\times(-2.0) = +0.5 + 1.0 = \mathbf{+1.5}$！两种约定完全等价，关键在于插值式、导数符号与积分步长方向必须三者自洽配对。
</details>

2. **【概念辨析】**：为什么 `SmolVLA` 和 `π0` 都把训练流时刻 $\tau$ 从 Beta 分布采样（偏向高噪声区），而不是均匀分布 $U[0,1]$？
<details>
<summary>点击查看第 2 题参考答案</summary>

从图 14 左图就能一眼看出：在接近终点（$\tau \to 1$）时，粒子已经分好边、基本沿着指向各自峰心的简单直线走，很容易学；真正决定“向左绕还是向右绕”的**关键分叉动力学**集中在高噪声区（$\tau$ 靠近纯噪声起点处）！偏向高噪声区的 Beta 采样把更多训练梯度集中到最难学的分叉阶段，显著提升了生成动作块的精准度与多峰覆盖率。
</details>

3. **【改代码看现象】**：打开 `ch09-diffusion-flow-matching.ipynb`，把目标分布 `sample_target` 改成**非对称三峰** `[-2.5, 0.0, +2.5]`（概率 0.2, 0.3, 0.5），重新运行 1 秒，观察纯 NumPy Flow Matching 能否自动学出三峰及其对应的非对称比例！
<details>
<summary>点击查看第 3 题参考答案</summary>

仅改一行代码重跑后，10 步欧拉生成的 1000 个样本会自动分裂成三个清晰尖峰，且落入左/中/右三峰的样本占比自动逼近 20% / 30% / 50%——证明 Flow Matching 不仅能处理对称双峰，更能忠实拟合任意多峰连续动作概率分布。
</details>

## 11. 三句话小结

1. 面对多路径绕障等多峰示教分布，传统 MSE 行为克隆必然坍缩到撞墙的均值，而 Flow Matching 通过学习从高斯噪声指向目标动作的速度场完美保留多峰结构。
2. 核心公式只需两行：线性插值 $\mathbf{A}_t^\tau = (1-\tau)\boldsymbol{\varepsilon} + \tau \mathbf{A}_t$ 与条件速度回归 $\mathcal{L}^\tau = \|\mathbf{v}_\theta(\mathbf{A}_t^\tau,\tau,\mathbf{o}_t) - (\mathbf{A}_t-\boldsymbol{\varepsilon})\|_2^2$，推理时仅需 10 步前向欧拉积分即可输出干净动作块（注意 `π0` 与 `SmolVLA` 源码的时间符号方向约定差异）。
3. 相比传统多步随机扩散（Diffusion Policy），Flow Matching 用更直的概率流路径实现了更快、更简洁的高频连续控制，成为当代 VLA 动作专家的事实标准。
