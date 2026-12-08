# 精读笔记：ForceVLA2（CVPR 2026）

> 📌 **【论文元信息卡片】**
> - **原论文标题**：*ForceVLA2: Unleashing Hybrid Force-Position Control with Force Awareness for Contact-Rich Manipulation*
> - **中文译题**：ForceVLA2：以力感知释放富接触操作中的混合力–位控制潜能
> - **作者**：Yang Li, Zhaxizhuoma, Hongru Jiang, Junjie Xia, Hongquan Zhang, Jinda Du, Yunsong Zhou, Jia Zeng, Ce Hao, Jieji Ren, Qiaojun Yu, Cewu Lu, Yu Qiao, Jiangmiao Pang
> - **发表处 / 年份**：IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2026 录用（arXiv:2603.15169）（2026）
> - **官方原文链接**：https://arxiv.org/abs/2603.15169
> - **官方代码**：**未公开**（原文摘要中项目主页仅留占位 `URL`；同期工作 `CompVLA` arXiv:2609.23614v2 亦证实其实现尚未公开）
> - **核对版本与核对深度**：`arXiv:2603.15169v1`（arXiv non-exclusive license）｜**全文（含正文 6 节 + 附录 A–D + 全部 17 个公式与 5 张表格）**
> - **译文校对记录**：[2026-ForceVLA2 译文自动检查与 5 段人工复核记录](../../translation-checks/2026-ForceVLA2.md)（84 段全部匹配、242 处数字 0 缺失、17 个公式 0 偏差、核心术语 0 冲突）
> - **一句话看懂核心贡献**：在 $\pi_0$（PaliGemma + SigLIP + Flow Matching）底座上提出“**VLM 长时域力提示 + 动作专家反应式力旁路 + 跨尺度三专家稀疏 MoE + 位姿/力/子任务进度联合流匹配去噪**”架构，并基于力反馈 GELLO 遥操作构建 5 任务 1,000 条轨迹数据集 `ForceVLA2-Dataset`，在 5 项真机富接触任务上将平均成功率提升至 **66.0%**（较 $\pi_0$ 提升 **48.0%**，较 $\pi_{0.5}$ 提升 **35.0%**，较初代 `ForceVLA` 提升 **31.0%**）。

---

## 一、核心符号映射表（对照 B00 符号表）

为防止读本论文或后续写代码时与本项目推演体系串台，下表将 `ForceVLA2` 全文（含附录 A–C）的关键数学符号显式映射到 [B00 符号表](../derivations/00-notation-table.md)，并重点标出**同名异义与约定冲突**：

| ForceVLA2 原文符号 | 原文含义与张量维度 | 对应 [B00 符号表](../derivations/00-notation-table.md) 符号 | 约定差异 / 防串台警告 |
| --- | --- | --- | --- |
| $\mathbf{E}_v, \mathbf{T}_t, \mathbf{T}_f, \mathbf{E}$ | 视觉词元、任务文本提示词元、力提示词元、VLM 融合输出词元 $\in \mathbb{R}^{(N_v+N_t+N_f)\times D_{\text{model}}}$ | $\mathbf{o}_t$（VLM 编码特征） | ⚠️ **高度重名**：B00 中正体/斜体 $E$ 是材料**杨氏模量**（铝合金 $70\text{ GPa}$）；本论文内部甚至也把 $E, E_t$ 复用于第 3.2.2 节的末端朝向向量！ |
| $\mathbf{p} \in \mathbb{R}^7$（正文） / $\mathbf{p}_e \in \mathbb{R}^6$（附录 A） | 机器人末端执行器（EE）6D 位姿：正文为 3 位置 + 4 四元数，附录 A 简化为 3 位置 + 3 旋转 | $a_t \in \mathbb{R}^7$ / $(p_{B,T}, R_{B,T})$ / $x \in \mathbb{R}^3$ | ⚠️ **维度不统一**：B00 用 $p_{B,T}$ 仅指 3D 平移位置；本文正文用 7 维 $\mathbf{p}$，附录 A 为凑 12 维增广状态改记 6 维 $\mathbf{p}_e$。 |
| $\mathbf{f}_{\text{raw}}, \mathbf{f}_t, \mathbf{f} \in \mathbb{R}^6$ | 原始/预测/实际 6D 力旋量（3 维力 + 3 维力矩） | $F_{\text{raw}}, F = [f; m] \in \mathbb{R}^6$ | ⚠️ **大小写倒置**：B00 中小写 $f \in \mathbb{R}^3$ 仅指纯力，大写 $F \in \mathbb{R}^6$ 才指六维力旋量；本文用粗体小写 $\mathbf{f} \in \mathbb{R}^6$ 表示六维力旋量，而式 (10) 中大写 $F = \|\mathbf{f}\|$ 反而是**标量力模长**！ |
| $\mathbf{E}_P, \mathbf{E}_F, \mathbf{E}_{\text{state}}, \mathbf{E}'_{\text{state}}, \mathbf{E}_{\text{cond}}$ | 线性编码后的位姿/力词元、拼接状态词元、交叉注意力后状态词元、含力旁路的 MoE 输入 $[\mathbf{E}; \mathbf{E}'_{\text{state}}; \mathbf{E}_F]$ | 对应 [B11 力信号怎么接进策略](../derivations/ch11-force-injection-vla.md) 中融合隐特征 | 核心区别：$\mathbf{E}_F$ **同时走两条路**（一条经跨模态注意力，一条走旁路直达 MoE）。 |
| $\mathbf{w} = [w_V, w_S, w_F],\; \texttt{Expert}_m$ | 跨尺度 MoE 的视觉/状态/力三专家门控权重与子专家输出（$m \in \{V, S, F\}$） | $w_m, E_m$（B11 MoE 符号） | ⚠️ **字母 $w, m$ 复用**：注意区分 B04–B05 的梁横向挠度 $w(x)$、B02 的三维力矩 $m$，以及本文式 (10) 中表示力归一化上界的 $m$！ |
| $\mathbf{a}_t^{(\tau)}, \tau \in [0, 1], \Delta_\tau, F_\theta$ | 流匹配第 $t$ 步在去噪时刻 $\tau$ 的带噪动作、离散去噪步长、速度场网络 | $\mathbf{A}_t^\tau, \tau \in [0, 1], \delta_{\text{step}}, \mathbf{v}_\theta$ | ⚠️ **两处细节**：① 本文速度场记作 $F_\theta$（与力 $F$ 同字母，B00 改记 $\mathbf{v}_\theta$ 防冲突）；② 正文式 (7)–(9) 写单步 $\mathbf{a}_t$，实际据附录 C 采用 `chunk size = 30` 的动作块（对应 B00 的 $\mathbf{A}_t$）。 |
| $\Delta \mathbf{p}_t \in \mathbb{R}^7,\; \mathbf{f}_t \in \mathbb{R}^6$ | 策略输出的期望末端位姿增量与期望接触力旋量（共 13 维；附录 A 记作 $\mathbf{a}=[\mathbf{a}_p^T, \mathbf{f}_t^T]^T \in \mathbb{R}^{12}$） | $a_t$（纯位姿） + 混合力–位指令 $(x_d, F_d)$ | 本文并未给出把 $(\Delta \mathbf{p}_t, \mathbf{f}_t)$ 下发到底层关节的 $S_{\text{pos}}/S_{\text{frc}}$ 或阻抗/导纳控制方程。 |
| $s_t,\; \hat{s}_t \in [0, 1]$ | 模型预测的子任务完成进度指示量 $s_t$ 与训练用**真值** $\hat{s}_t$ | B00 中无直接对应（注意：B00 中带帽 $\hat{z}_t$ 表示**估计值**！） | ⚠️ **戴帽惯例完全相反**：全书与统计学中 $\hat{\cdot}$ 通常表“模型预测/估计值”，但 ForceVLA2 把**真值**写作 $\hat{s}_t$、把模型预测写作 $s_t$！ |
| $A, A_t, E, E_t, \Theta, L, F, n, m$ | 式 (10) 中末端当前/目标位置与朝向、姿态对齐度 $\Theta \in (0,1)$、剩余距离 $L$、力模长 $F \in [n, m]$ | B00 中 $L$ 为梁长、$E$ 为杨氏模量、$A$ 为注意力矩阵/截面积、$F$ 为六维力旋量 | 仅在本文第 3.2.2 节子任务切换概率公式中局部使用，切勿与结构力学符号混淆。 |
| $\mathbf{z} = [\mathbf{p}_e^T, \mathbf{f}^T]^T \in \mathbb{R}^{12}$ | 附录 A 中的“位置+接触力”增广控制状态向量 | ⚠️ 区别于 B00 的 $z_t$（**显式低维形变状态表征**） | ForceVLA2 的 $\mathbf{z}$ 仅含刚体末端位姿与腕部力旋量，**不包含构件弹性形变**。 |
| $\boldsymbol{\Phi}(\mathbf{p}_e, \dot{\mathbf{p}}_e, \boldsymbol{\theta}_e),\; \mathcal{C},\; \mathcal{R},\; \kappa$ | 未知环境本构映射（未知参数 $\boldsymbol{\theta}_e$）、可控性矩阵、可达集、有效可控性指标 $\kappa = \text{dim}(\mathcal{R})/\text{dim}(\mathcal{Z})$ | 对应 B03 刚度 $K_p$ 与 B07 未知参数辨识 | 附录 A 用来论证“纯位置控制只有 $\kappa = 6/12 = 0.5$”的控制论工具（详见第六节审稿人挑刺）。 |

---

## 二、按论文真实章节逐节拆解

### 1. 摘要、第 1 节（引言）与第 2 节（相关工作）

**① 这一节要解决什么问题？**
作者精准抓住了当前力觉 VLA（包括自家前作 `ForceVLA` Yu et al. 2025）的一个核心瓶颈：**“把力当眼睛看（力感知），却不把力当手使（主动闭环力控制）”**。
- 现有主流 VLA（OpenVLA、GR00T-N1、$\pi_0$、$\pi_{0.5}$）只输出纯位置/位姿指令，靠位置控制硬推，遇到花瓶角度偏了、黑板阻力大了或齿轮卡齿了，就只会“闷头按原位姿往前挤”，轻则打滑脱接触，重则触发机械臂力过载保护急停。
- 即便引入了腕部六维力或视触觉传感器（`ForceVLA`、`TLA`、`Tac-Man` 等），大多仍只把力作为输入观测，动作输出依然是纯位姿；且在跨阶段长时域任务中，VLM 缺乏围绕交互力的阶段概念，无法判断“现在是该轻摸找孔，还是该用力下压”。
- 在数据集层面，Open-X-Embodiment 覆盖 22 种机器人超百万条轨迹却缺乏统一标准的力模态；RH20T 和 REASSEMBLE 虽包含力信号，但缺少“阶段力提示”和“力控制动作监督”。

**② 核心思路（双层人机类比）**
受人类小脑–运动皮层分层感觉运动控制启发（Hogan & Buerger 2018），`ForceVLA2` 把力信号拆成**两条时间尺度**同时融入 VLA：
1. **长时域慢环（VLM 专家侧）**：通过文本形式的**力提示（Force Prompt）**标注当前处于哪个子任务阶段，让 VLM 建立具力感知的任务概念并决定何时切换阶段；
2. **短时域快环（动作专家侧）**：让瞬态六维力信号绕过笨重的高层融合，走“直接梯度旁路”送进**跨尺度稀疏 MoE**，与流匹配策略结合，直接联合输出**期望位姿增量 + 期望接触力 + 子任务进度**。

---

### 2. 第 3 节：ForceVLA2 框架（3.1 长时域力提示 + 3.2 短时域力–控闭环）

**① 这一节要解决什么问题？**
解决三个工程与算法难题：① 如何让预训练 VLM（PaliGemma + SigLIP）理解当前接触阶段而不破坏其视觉–语言先验？② 如何把高频变化的六维力喂进动作专家，既结合高层语义又不被图像梯度淹没（防止“模态坍缩”与梯度失真）？③ 如何用端到端连续动作同时控制位姿、接触力，并自主决定何时进入下一子任务？

**② 关键公式逐条大白话拆解（式 1–10）**

#### (a) 第 3.1 节：VLM 侧的视觉–任务–力提示联合编码（式 1）
视觉词元 $\mathbf{E}_v \in \mathbb{R}^{N_v \times D_{\text{model}}}$ 经视觉编码器 $f(\cdot)$ 得 $\mathbf{Z}_v = f(\mathbf{E}_v)$；全局任务描述 $\mathbf{T}_t \in \mathbb{R}^{N_t \times D_{\text{model}}}$ 与当前子任务阶段**力提示** $\mathbf{T}_f \in \mathbb{R}^{N_f \times D_{\text{model}}}$ 拼接后经文本编码器 $g(\cdot)$ 得 $\mathbf{Z}_l = g([\mathbf{T}_t; \mathbf{T}_f])$；两者拼成 $\mathbf{E}_{\text{in}} = [\mathbf{Z}_v; \mathbf{Z}_l]$ 送入 VLM 做自注意力：
$$\mathbf{E} = \texttt{VLM}(\mathbf{E}_{\text{in}}) \in \mathbb{R}^{(N_v + N_t + N_f) \times D_{\text{model}}}. \tag{1}$$
- **大白话理解**：这一步**完全不把原始六维力数字塞进 VLM**（附录 C 表 5 证明塞进 VLM 会直接把成功率砸到 **5.0%**！），而是把“现在正在执行哪个子任务阶段”翻译成一段自然语言短句（力提示），像离散状态机的当前状态标签一样拼在任务指令后面，借 VLM 原生的图文理解能力产出带阶段语义的上下文词元 $\mathbf{E}$。

#### (b) 第 3.2.1 节：本体位姿与六维力的双通路编码（式 2–5）
先用两层独立线性投影把当前末端 7D 位姿 $\mathbf{p} \in \mathbb{R}^7$ 与原始 6D 力旋量 $\mathbf{f}_{\text{raw}} \in \mathbb{R}^6$ 映入模型维度 $D_{\text{model}}$：
$$\mathbf{E}_P = \phi_P(\mathbf{p}) \in \mathbb{R}^{D_{\text{model}}}, \qquad \mathbf{E}_F = \phi_F(\mathbf{f}_{\text{raw}}) \in \mathbb{R}^{D_{\text{model}}}. \tag{2, 3}$$
随后拼接为状态词元 $\mathbf{E}_{\text{state}} = [\mathbf{E}_P; \mathbf{E}_F]$，以它作为 Query、以 VLM 语义序列 $\mathbf{E}$ 作为 Key/Value 做交叉注意力（Cross-Attention）：
$$\mathbf{E}'_{\text{state}} = \texttt{CrossAttn}(\mathbf{E}_{\text{state}}, \mathbf{E}). \tag{4}$$
**最关键的一步（反应式力旁路）**：把未经跨模态注意力稀释的原始力嵌入 $\mathbf{E}_F$ **再复制一份直接拼在后面**：
$$\mathbf{E}_{\text{cond}} = [\mathbf{E};\; \mathbf{E}'_{\text{state}};\; \mathbf{E}_F]. \tag{5}$$
- **大白话理解**：打个比方，$\mathbf{E}'_{\text{state}}$ 像是“经过大脑仔细理解当前在擦花瓶还是按瓶子之后解读出的状态”，反应慢但懂全局；而末尾直接拼上的那份 $\mathbf{E}_F$ 就像是手碰到烫东西时的**脊髓条件反射弧**——绕过高层注意力压缩，给反向传播留出一条短而保真的梯度直通车，确保一碰硬物或阻力突变时策略能立刻作出反应。

#### (c) 第 3.2.2 节：跨尺度稀疏 MoE 与混合力–位流匹配解码（式 6–9）
将三路拼接序列 $\mathbf{E}_{\text{cond}}$ 送入包含三个轻量级 MLP 专家（视觉 $V$、状态 $S$、力 $F$）的稀疏 MoE 层，由动态门控网络为每个词元算出权重 $\mathbf{w} = [w_V, w_S, w_F]$ 加权求和：
$$\mathbf{E}_{\text{MoE}} = \sum_{m \in \{V, S, F\}} w_m \cdot \texttt{Expert}_m(\mathbf{E}_{\text{cond}}). \tag{6}$$
- **大白话理解**：所谓“跨尺度（Cross-Scale）”，指门控路由器同时看到“长时域粗粒度的 VLM 语义 $\mathbf{E}$”、“中尺度的语义条件化状态 $\mathbf{E}'_{\text{state}}$”和“短时域毫秒级的原始力旁路 $\mathbf{E}_F$”——机械臂悬空赶路时路由自动偏重视觉专家 $V$，一旦贴上工件进入刮擦/对孔阶段就瞬间切高力专家 $F$ 与状态专家 $S$ 的权重，从而缓解多模态融合中视觉梯度压死力信号的**模态坍缩**。

接下来，流匹配（Flow Matching）策略头在每个物理时间步 $t$ 从高斯噪声 $\mathbf{a}_t^{(0)} \sim \mathcal{N}(0, I)$ 出发，沿条件速度场 $F_\theta$ 从 $\tau=0$ 积分到 $\tau=1$（连续形式式 7，离散欧拉步式 8），最终解码出混合力–位动作与子任务进度（式 9）：
$$\frac{d\mathbf{a}_t^{(\tau)}}{d\tau} = F_\theta\big(\mathbf{a}_t^{(\tau)}, \mathbf{E}_{\text{MoE}}, \tau\big),\quad \tau \in [0, 1], \tag{7}$$
$$\mathbf{a}_t^{(\tau+1)} = \mathbf{a}_t^{(\tau)} + \Delta_\tau \cdot F_\theta\big(\mathbf{a}_t^{(\tau)}, \mathbf{s}_t, \mathbf{E}_{\text{MoE}}\big), \tag{8}$$
$$\mathbf{a}_t = \mathbf{a}_t^{(1)} = [\Delta \mathbf{p}_t;\; \mathbf{f}_t],\quad \Delta \mathbf{p}_t \in \mathbb{R}^7,\; \mathbf{f}_t \in \mathbb{R}^6,\; s_t \in [0, 1]. \tag{9}$$
- **大白话理解**：相比 $\pi_0$ 只吐出下一步末端往哪移（$\Delta \mathbf{p}_t \in \mathbb{R}^7$），ForceVLA2 一次同步吐出三件东西：① 下一步位姿怎么走 $\Delta \mathbf{p}_t$；② 下一步该顶出多大的六维接触力 $\mathbf{f}_t$；③ 当前这一阶段干完百分之多少了（$s_t \in [0, 1]$）。（*细读勘误*：式 8 中上标写作 $\tau+1$ 应理解为离散第 $k+1$ 步或 $\tau + \Delta_\tau$，且突然出现的粗体 $\mathbf{s}_t$ 在文中未给出明确定义，结合上下文应指当前本体状态或去噪步条件。）

#### (d) 第 3.2.2 节末尾：子任务切换概率真值 $\hat{s}_t$ 的概率建模（式 10）
为了让网络学会预测连续进度条 $s_t$，作者没有用生硬的 0/1 阶跃标签（容易在边界抖动），而是用三个可观测物理量构造平滑的概率真值 $\hat{s}_t$：
- 姿态对齐度 $\Theta = \frac{1}{2}\!\left(\frac{\overrightarrow{E}\cdot\overrightarrow{E_t}}{\|\overrightarrow{E}\|\|\overrightarrow{E_t}\|}+1\right) \in (0, 1)$（$1$ 为完全对齐，$0$ 为反向），假设 $\Theta \sim \texttt{Beta}(\alpha, 1)$；
- 剩余目标距离 $L = \|\overrightarrow{AA_t}\| \in (0, \infty)$，假设 $L \sim \texttt{Exponential}(\lambda)$；
- 瞬时接触力幅值 $F = \|\mathbf{f}\| \in [n, m]$（$n, m$ 为归一化上下界），假设 $F \sim \texttt{Uniform}(n, m)$。

把三者同时达标的联合概率写为独立乘积（论文取 $\alpha=2,\; \lambda=2$）：
$$\hat{s}_t = P(\Theta \le \theta,\; L \ge l,\; F \le f) = \int_0^\theta \frac{\Gamma(\alpha+1)}{\Gamma(\alpha)}\,\theta'^{\,\alpha-1}d\theta' \cdot \int_l^\infty \lambda e^{-\lambda \ell}\,d\ell \cdot \int_n^f \frac{1}{m-n}\,df = \frac{\Gamma(\alpha+1)}{\alpha\Gamma(\alpha)}\,\theta^\alpha e^{-\lambda l}\,\frac{f-n}{m-n}. \tag{10}$$
- **大白话与手算验算**：因为伽马函数恒等式 $\Gamma(\alpha+1) = \alpha\Gamma(\alpha)$，式 (10) 前面的系数 $\frac{\Gamma(\alpha+1)}{\alpha\Gamma(\alpha)} \equiv 1$ 恰好约掉！代入 $\alpha=2,\; \lambda=2$ 后，这个看似唬人的积分式其实就是一个极其清爽的三项乘积：
  $$\hat{s}_t = \theta^2 \cdot e^{-2l} \cdot \frac{f - n}{m - n}.$$
  物理直觉一目了然：**朝向越正（$\theta \to 1$）、离目标越近（$l \to 0 \Rightarrow e^{-2l} \to 1$）、接触力越接近上限（$f \to m$），进度条 $\hat{s}_t$ 就越平滑地爬升向 $1$**；推理时一旦模型预测的 $s_t$ 跨过阈值，状态机就切到下一句 Force Prompt 并把 $s_t$ 清零重来。（*注意此处的潜在缺陷见后文审稿人挑刺第 3 条！*）

---

### 3. 第 4 节与附录 B：ForceVLA2-Dataset（硬件、采集方式与统计画像）

**① 这一节要解决什么问题？**
常规遥操作（如纯视觉 VR 控制器）没有力反馈，操作员“盲按”极易把机械臂压过载或施力不自然；现有数据集也没有按力特征切分的子任务提示。作者需要一套**带真实力手感、高采样率同步力信号、且标注了阶段力提示**的专用数据集。

**② 核心配置与实测统计（来自第 4 节图 3–4 与附录 B 图 7）**
- **硬件栈**：7 自由度 `Flexiv Rizon 4s` 机械臂 + `DH Robotics AG-95` 自适应夹爪 + 末端安装 6D 力/力矩传感器（**300 Hz** 采样）+ **带力反馈的 GELLO 遥操作主臂**（Wu et al. 2023）。
- **相机配置**：3 台 RGB 相机（2 台固定第三人称 `Intel RealSense D455`，`1280×720 @ 30 fps`；1 台腕部第一人称 `Intel RealSense D435`，`640×480 @ 30 fps`），存储前统一缩放至 **`480×640`** 并做归一化与时间戳同步。
- **规模与标注**：覆盖 **5 项富接触任务**（按压瓶子 *Press bottle*、擦拭花瓶 *Clean vase*、擦拭黑板 *Clean board*、寻取盘子 *Retrieve plate*、装配齿轮 *Assemble gears*），共 **1,000 条轨迹**、约 **500K 同步时间步**；每项任务离线结合视频与力曲线突变点人工切分为 **3–5 个带标注子任务**。
- **力/力矩物理范围与五类任务画像（附录 B）**：力归一化范围 **$\pm 100\text{ N}$**，力矩归一化范围 **$\pm 15\text{ N}\cdot\text{m}$**。
  - *Press bottle*：力几乎全集中在负 $z$ 轴竖直下压，三轴力矩均接近 0；
  - *Clean vase / Clean board*：三轴力与力矩均广泛分散（同时包含法向压紧力与切向摩擦滑动力，以及贴合曲面的连续姿态调整）；
  - *Retrieve plate*（沙箱遮挡探查）：各轴力围绕 0 对称、幅值轻柔，力矩展宽反映持续探寻重抓；
  - *Assemble gears*：力分布最宽（尤其 $z$ 轴插入）、$z$ 轴力矩分布最多样（对应精密周向对齿旋拧）。
- **基于规则的 5 类短时域反应技能占比（附录 B 图 7c–d）**：
  - `Wipe`：位移变化 $> 0.05\text{ m}$ 且力幅值 $> 10\text{ N}$；
  - `Push`：$z$ 轴位移 $> 0.05\text{ m}$ 且 $z$ 轴力 $> 5\text{ N}$；
  - `Grasp`：$z$ 轴位移 $> 0.1\text{ m}$ 且力幅值 $> 5\text{ N}$；
  - `Rotate`：三轴力变化均 $> 1\text{ N}$；
  - `Explore`：其余低力快移帧——**占全数据集 45.62%**（第一大技能），其余依次为 Wipe、Push、Grasp、Rotate。

---

### 4. 第 5 节与附录 C：主实验、动态抗扰与三组核心消融

**① 这一节要证明什么？**
围绕三个研究问题展开（每项任务做 **20 次独立真机试验**，训练采用 8×A100、batch size 32、30,000 步、耗时约 10 小时，AdamW + Cosine Decay + EMA 0.99 + Seed 42；部署在单张 RTX 4090 上以 `chunk size = 30` 达 **15 Hz**，见附录 C 表 4）：
- **Q1（表 1 + 图 5–6）**：混合力–位控制 VLA 比纯位姿 VLA、朴素拼力 VLA 和初代 ForceVLA 强多少？
- **Q2（表 2）**：力提示（FP）、多模态编码器（ME）、跨尺度 MoE（CM）谁贡献最大？
- **Q3（表 3 + 附录 C 表 5）**：力信号该插在架构的哪一层？MoE 里视觉与力输入各自贡献多大？

**② 关键定量结果汇总（全部来自原文表 1、表 2、表 3、表 5）**

#### (a) 主基准对比（Table 1，每任务 20 次试验成功率 %）
| 类别 | 方法 | 按压瓶子 | 擦拭花瓶 | 擦拭黑板 | 寻取盘子 | 装配齿轮 | **平均** |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 无力输入 | $\pi_0$ | 35.0 | 20.0 | 35.0 | 0.0 | 0.0 | **18.0** |
| 无力输入 | $\pi_{0.5}$ | 45.0 | 30.0 | 45.0 | 15.0 | 20.0 | **31.0** |
| 有力输入 | ACP（导纳虚拟动作） | 25.0 | 30.0 | 25.0 | 0.0 | 0.0 | **16.0** |
| 有力输入 | $\pi_0$ w/ F（朴素拼力） | 30.0 | 25.0 | 20.0 | 10.0 | 0.0 | **17.0** |
| 有力输入 | ForceVLA（初代，仅力输入） | 70.0 | 25.0 | 55.0 | 15.0 | 10.0 | **35.0** |
| 有力输入 | **ForceVLA2（本文）** | **80.0** | **75.0** | **70.0** | **35.0** | **70.0（↑50）** | **66.0** |

**核心发现**：
1. **朴素拼力反而掉点**：$\pi_0$ w/ F（17.0%）还不如纯视觉 $\pi_0$（18.0%），再次验证直接把低层力向量拼接进预训练 VLA 会充当噪声、破坏预训练表征；
2. **只感知力 vs 主动控力的天壤之别**：初代 `ForceVLA` 在偏简单的一维下压/平面擦拭（Press bottle 70%、Clean board 55%）有效，但一到曲面法向实时变化的 `Clean vase`（25%）和精密多轴力矩对齐的 `Assemble gears`（10%）就立刻崩盘；`ForceVLA2` 在这两项上分别暴涨至 **75.0%** 和 **70.0%**（装配齿轮领先次优 $\pi_{0.5}$ 高达 **50 个百分点**）。
3. **动态抗扰与遮挡重定位（图 5–6 定性实验）**：按压瓶子瞬间突然拉低底座高度，ForceVLA2 快速追上接触完成按压而基线慢追失败；旋转花瓶使法向偏斜时，ForceVLA2 沿表面顺势上滑擦拭而不触发机械臂过载；沙箱寻盘视觉失效时，能靠夹爪力探查自主重试抓取。

#### (b) 模块逐步消融（Table 2）与 MoE 模态消融（Table 3）
- **Table 2（组件贡献拆解）**：基线 $\pi_0$（18.0%） $\xrightarrow{+\text{FP}}$ **27.0%（+9）** $\xrightarrow{+\text{ME}}$ **40.0%（+13）** $\xrightarrow{+\text{CM}}$ **66.0%（+26）**。**跨尺度 MoE（CM）是单一最大增益来源（+26 个百分点）**，尤其让 `Retrieve plate` 从 5.0% 跳到 35.0%、`Assemble gears` 从 30.0% 跳到 70.0%。
- **Table 3（MoE 输入模态 VM/FM 消融）**：均禁用（36.0%） $\xrightarrow{+\text{VM}}$ **50.0%（+14）** $\xrightarrow{+\text{FM}}$ **66.0%（+16）**。视觉与力输入贡献大致相当；但值得注意的是，在较简单的 `Press bottle` 与 `Clean board` 任务上，加力词元反而使成功率从 **85.0% 轻微回落至 80.0% / 70.0%**——作者推测这类任务只需单次位–力切换，多余力词元引入了不必要自由度而微扰稳定策略。

#### (c) 最具工程指导价值的实验：力分支注入位置消融（附录 C 图 8 + Table 5）
| 力分支插入位置 | 按压瓶子 | 擦拭花瓶 | 擦拭黑板 | 寻取盘子 | 装配齿轮 | **平均** |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| (1) 直接注入 VLM 通路（`VLM Pathway`） | 10.0 | 10.0 | 5.0 | 0.0 | 0.0 | **5.0** |
| (2) 注入动作专家多模态编码器（`ME`） | 75.0 | 55.0 | 65.0 | **40.0** | 55.0 | **58.0** |
| (3) 在 ME 基础上与状态融合（`State Fusion`） | **80.0** | **75.0** | **70.0** | 35.0 | **70.0** | **66.0** |

**震撼结论**：把原始连续力信号直接喂进预训练 VLM 通路，平均成功率断崖式暴跌至 **5.0%**（连纯视觉 $\pi_0$ 的 18.0% 都不如！），而把力信号隔离在动作专家侧、并在多模态编码器与本体状态两个层级融合，则飙升至 **66.0%**。

---

### 5. 第 6 节（结论）与重要勘误

第 6 节总结了整体性能与消融单调提升结论。但细读核验发现一处**原文笔误**：作者在结论正文中写的是 *"achieves a success rate of 66%, outperforming $\pi_0$, $\pi_{0.5}$, and ForceVLA, which obtain 48%, 35%, and 31% on average"*——对照 **Table 1 实测均值**（$\pi_0=18.0\%$、$\pi_{0.5}=31.0\%$、$\text{ForceVLA}=35.0\%$），$66-18=48$、$66-31=35$、$66-35=31$，显然作者误把“领先幅度（百分点）”写成了三个基线的“平均成功率”（摘要与引言第 1 节写的是正确的 `outperforming ... by 48.0% and 35.0%`）。引用本文数字时务必以 **Table 1** 为准！

---

### 6. 附录 A（力通路的理论分析，式 11–17）与附录 D（硬件与评测讨论）

**① 这一节试图证明什么？**
作者试图从经典线性控制论的可观性/可控性出发，为“为什么纯位置控制不行、必须输出混合力–位动作 $\mathbf{a}=[\mathbf{a}_p^T, \mathbf{f}_t^T]^T \in \mathbb{R}^{12}$”提供理论背书。

**② 关键公式拆解（式 11–17）**
- 设未知环境本构动力学为 $\mathbf{f} = \boldsymbol{\Phi}(\mathbf{p}_e, \dot{\mathbf{p}}_e, \boldsymbol{\theta}_e)$（**式 11**），在理想纯位置跟踪下：
  $$\mathbf{p}(k+1) = \mathbf{a}_p(k),\qquad \mathbf{f}(k+1) = \boldsymbol{\Phi}(\mathbf{a}_p(k), \dot{\mathbf{a}}_p(k), \boldsymbol{\theta}_e). \tag{12}$$
- 定义 12 维增广状态 $\mathbf{z} = [\mathbf{p}_e^T, \mathbf{f}^T]^T \in \mathbb{R}^{12}$，纯位置控制输入矩阵 $\mathbf{B} = [\mathbf{I}_6;\; \mathbf{0}_{6\times 6}] \in \mathbb{R}^{12\times 6}$（**式 14**），构造可控性矩阵 $\mathcal{C} = [\mathbf{B}, \mathbf{A}\mathbf{B}, \dots, \mathbf{A}^{11}\mathbf{B}]$（**式 13**），作者据此推出：
  $$\text{rank}(\mathcal{C}) \le \text{rank}(\mathbf{B}) = 6 < 12 = \text{dim}(\mathbf{z}). \tag{15}$$
- 由此认为纯位置控制的可达集被锁死在 12 维空间里的一个 6 维流形 $\mathcal{R} = \{(\mathbf{p}_e, \mathbf{f}) : \mathbf{f} = \boldsymbol{\Phi}(\mathbf{p}_e, \dot{\mathbf{p}}_e, \boldsymbol{\theta}_e),\; \mathbf{p}_e \in \mathcal{P}\}$（**式 16**），并定义“有效可控性指标”：
  $$\kappa = \frac{\text{dim}(\mathcal{R})}{\text{dim}(\mathcal{Z})}, \tag{17}$$
  称纯位置控制仅为 $\kappa_{\text{position-only}} = 6/12 = 0.5$，而 ForceVLA2（附录中仍沿用旧名 `Foca-VLA`）输出 12 维动作隐式学习环境逆模型，可使 $\kappa_{\text{FocaVLA}} \to \kappa_{\max}$ 逼近完整 12 维空间。
- **附录 D** 则简要声称通过基于雅可比矩阵（Jacobian）的映射即可把策略与运动学解耦，兼容 Franka（力矩控制）、UR（末端 F/T）与低成本 Feetech 舵机；同时以“仿真接触/摩擦建模不准、缺乏现成力感知 VLA 基准”为由，解释为何全篇只做真机不做仿真。

---

## 三、作者没说的局限（顶会审稿人视角挑刺）

站在 CoRL / RSS / ICRA / CVPR 严苛审稿人及弱刚性构件装配需求的视角，本文虽在实证成功率上亮眼，却存在 **5 处深层漏洞与边界盲区**：

1. **核心黑箱：底层“混合力–位控制执行器”全篇缺席，复现链条断裂**
   - 论文标题叫 *Unleashing Hybrid Force-Position Control*，策略头输出了 13 维混合指令 $[\Delta \mathbf{p}_t \in \mathbb{R}^7;\; \mathbf{f}_t \in \mathbb{R}^6]$（式 9），但**全文没有任何一处给出底层执行控制律**！在机器人控制中（见 [B03 机器人怎么“柔”](../derivations/ch03-compliance-control.md)），要同时追踪期望位姿与期望接触力，必须明确定义正交选择矩阵 $S_{\text{pos}}, S_{\text{frc}}$，或者给出带前馈力的阻抗/导纳控制方程 $\tau_{\text{joint}} = J^\top [K(\Delta p) + D\dot{e} + f_d]$。本文只在附录 D 一笔带过“Jacobian-based mapping”，连 Flexiv Rizon 4s 底层是否调用了厂商内置闭源混合力控 API、刚度阻尼怎么设、以及当模型预测的 $\Delta \mathbf{p}_t$ 与 $\mathbf{f}_t$ 在同一法向轴上互相打架时怎么仲裁，全都秘而不宣。考虑到代码未公开，审稿人几乎无法判断 66% 的成功率究竟多少归功于 VLA 架构、多少归功于 Flexiv 硬件自带的高带宽底层力控器！

2. **附录 A 的“突破 6 维流形、趋近 12 维可控”在控制论与力学上存在硬伤**
   - **力学层面**：当末端与静态环境持续接触时，接触力 $\mathbf{f}$ 与位姿 $\mathbf{p}_e$ 必然满足环境物理本构方程 $\mathbf{f} = \boldsymbol{\Phi}(\mathbf{p}_e, \dot{\mathbf{p}}_e, \boldsymbol{\theta}_e)$（例如对弹性构件满足胡克定律 $f = K_p \Delta x$）。**在同一自由度上，你不可能既命令末端压进 $1\text{ mm}$ 又同时命令产生 $50\text{ N}$ 的力**——物理世界只允许在正交互补子空间里做 6 维分工（例如切向 5 维控位姿 + 法向 1 维控力，总独立维数依然是 6 维而非 12 维！）。神经网络多输出 6 个数字并不能违背牛顿力学去“突破物理本构流形”。
   - **数学层面**：式 (15) 声称仅凭 $\text{rank}(\mathbf{B}) = 6$ 就立刻推出 $\text{rank}(\mathcal{C}) \le \text{rank}(\mathbf{B}) = 6$——这在一般线性系统理论中也是**错误的**（Kalman 可控性判据中，只要矩阵 $\mathbf{A}$ 存在跨块耦合，即便 $\text{rank}(\mathbf{B})=1$，可控性矩阵 $[\mathbf{B}, \mathbf{A}\mathbf{B}, \dots, \mathbf{A}^{n-1}\mathbf{B}]$ 照样可以满秩！只有在 $\mathbf{A}$ 对下半块无耦合或纯静态代数映射时才成立）。把有瑕疵的伪形式化分析塞进附录，反而容易成为顶会审稿人的靶子。

3. **子任务“力提示”强依赖人工离线切分的线性状态机，且式 (10) 存在数学与物理双矛盾**
   - **工程依赖重**：每个任务必须事先人工按力曲线切分出固定顺序的 3–5 个子任务（且推理时只能按顺序单向跳转，无法自然处理装配卡死后的“退回重对准”分支状态机）。
   - **阈值自相矛盾**：式 (10) 把真值 $\hat{s}_t$ 定义为三个累积分布概率的乘积 $\theta^2 e^{-2l} \frac{f-n}{m-n}$，其理论值域严格 $\le 1$；但正文第 3.2.2 节写的是 *“Once $s_t$ exceeds 1 (threshold), the controller transitions...”*——如果训练目标永远 $\le 1$，模型输出要靠什么“超过 1”来触发切换？实际部署必然用了某个小于 1 的经验阈值（正文后半句改口为 `a threshold`，未公开数值）。
   - **对弱刚性构件致命的物理方向错误**：式 (10) 中力因子 $\frac{f-n}{m-n}$ **单调递增**——即接触力越大、越接近上限 $m$，就越被判定为“子任务快完成了”。这对刚体按瓶子或顶墙或许勉强可用，但对于 **1 mm 铝板或碳纤维薄壁件装配**，力越往上限冲往往意味着**卡槽顶死、剧烈弯曲乃至屈曲折损**，而非任务即将成功！

4. **评测维度偏窄、缺乏物理安全指标与因果探针，且统计效力偏弱**
   - **纯任务二值成功率，无力学安全量化**：虽然全文反复强调“避免过载”和“稳定力跟踪”，但 5 张表里**没有任何一张报告接触力峰值、力跟踪误差（RMSE）、过载急停率或工件变形量**，只有图 5–6 的定性截图。
   - **样本量与统计显著性不足**：每项任务仅 20 次试验（单次成败即带来 **5%** 的跳变；Wilson 95% 置信区间宽约 $\pm 18\text{--}21\%$）。例如 Table 3 中 `Press bottle`（85.0% vs 80.0%）只差 1 次试验，Table 5 中 `Retrieve plate`（40.0% vs 35.0%）也只差 1 次试验，难以据此得出过强的细粒度归因结论。
   - **缺少因果消融探针**：未做 `force-off` 推理期关断测试或反事实力探针（见 [B12 实验设计与因果消融](../derivations/ch12-experimental-design-ablation.md)）；而且在视觉遮挡最严峻的 `Retrieve plate` 上即便完整 ForceVLA2 也只有 **35.0%** 成功率。

5. **低频长动作块（15 Hz，chunk=30）与文稿细节隐患**
   - 传感器采样 300 Hz，但策略推理仅 **15 Hz** 且一次吐出 **30 步动作块**（相当于最长覆盖 2 秒的未来轨迹）；在弱刚性薄板接触插槽等毫秒级易发屈曲/双柔顺弹跳的场景中，低频长块若缺乏高频底层闭环或缩短执行步长，极易来不及刹车。
   - 此外，正文 6 节结论的基线均值笔误、附录残留的旧项目名 `Foca-VLA` / `Foca-Dataset`、以及式 (8) 未定义的 $\mathbf{s}_t$，均显示该版本（arXiv v1）在最终排版核对上尚有疏漏。

---

## 四、与 DeformForceVLA 的关系

> 📌 **【已核实的事实】**
> 1. `ForceVLA2` 已证实的实验事实：在 PaliGemma + Flow Matching 架构下，将原始连续 6D 力信号**直接注入 VLM 通路**会导致严重性能坍塌（附录 C 表 5 平均成功率仅 **5.0%**），将力朴素拼接进 $\pi_0$ 也无增益（表 1 仅 **17.0%** vs $\pi_0$ 的 **18.0%**）；而将力隔离在**动作专家侧**、采用“多模态编码器 + 状态融合 + 绕过高层注意力的反应式力旁路 + 跨尺度 MoE”架构，则可使 5 项真机富接触任务平均成功率跃升至 **66.0%**（表 1、表 2、表 5）。
> 2. `ForceVLA2` 的感知输入仅为**当前单帧**原始 6D 力旋量 $\mathbf{f}_{\text{raw}} \in \mathbb{R}^6$（第 3.2.1 节式 3），**未建模力–位移时序历史**，也**未估计或显式表征被操作工件的弹性形变/弯曲刚度/安全裕度**；其 5 项评测任务全部针对刚体/半刚体日常物体（瓶子、花瓶、黑板、盘子、齿轮），且官方代码与数据集均未开源。

> 🧭 **【Gemini 的判断】**（注：本项目创新点尚待任务 04 定稿，以下为面向方案论证的架构借鉴、基线定位与避坑建议）
> 1. **最值得直接复用的“架构避坑铁律”（力信号接入位置）**：
>    - `ForceVLA2` 附录 C 表 5（`VLM Pathway` 5.0% vs `ME + State Fusion` 66.0%）与正文的“反应式力旁路（Direct Bypass）”给了我们极强的实证依据：在基于 `SmolVLA-450M` 搭建 `DeformForceVLA` 时，**千万不要把原始力历史或连续物理量硬塞进冻结/微调的 VLM 视觉语言前缀通路**，而应把“力–位移历史编码”与“显式形变表征 $\hat{z}_t$”注入**动作专家（Flow Matching Action Expert）侧**，并保留短梯度通路防止视觉梯度淹没力与形变信号（可与 `FiLM` 调制或轻量门控 MoE 做对照消融）。
> 2. **作为顶会写作中的“强对照标杆”，凸显我们的差异化不可替代性**：
>    - 在论文 Related Work 与 Motivation 中，`ForceVLA2` 代表了 2026 年刚体富接触力控 VLA 的最新高水位。我们不必也不宜在“刚体日常杂物”上和它拼数据量（况且其代码和 Flexiv 底层控制均闭源），而应清晰划出**三重本质差异**：
>      - **对象物理不同**：ForceVLA2 面对刚体/固定环境，只需关注末端 6D 位姿与接触力；我们面对**弱刚性薄壁构件**（串联双柔顺耦合 $1/K_{\text{eq}} = 1/K_r + 1/K_p$），同一接触力作用在不同厚度/刚度薄板上产生的弯曲挠度 $\delta = FL^3/(3EI)$ 相差数倍，单帧力读数无法唯一辨识未知刚度与形变状态（见 [B07 可辨识性](../derivations/ch07-identifiability-force-history.md)），因此需要**力–位移历史**与**显式形变/安全裕度表征**。
>      - **目标与评测不同**：ForceVLA2 只测二值任务成功率，甚至在式 (10) 里把“力越大”等同于“越接近完成”；我们必须将**形变安全成功率（Safe SR）**、最大挠度/残余应力红线与任务成功率并列评测，证明“既装到位又不压弯压坏”。
>      - **可复现与因果严谨性不同**：我们要公开完整的底层柔顺控制律（阻抗/导纳或正交混合力–位控制显式方程）、在 SOFA 可变形 FEM 仿真 + 真机上补齐**推理期 `force-off` 关断测试、反事实力探针与真值替换 Oracle 上界实验**，直击 ForceVLA2 留下的黑箱与审稿人质疑点。
> 3. **避坑清单（写论文与做实验切记）**：
>    - 绝不照搬其附录 A 有物理漏洞的“12 维独立可控”证明；
>    - 绝不设计“力幅值越大进度越高”的单调子任务切换监督；
>    - 警惕其在简单任务上加力词元反降 5%–15% 的现象（表 3）：在自由空间接近阶段应设计干净的模态门控或安全边界机制，避免空载传感器零漂/噪声扰动策略。
