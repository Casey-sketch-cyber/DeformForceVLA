# B00 符号表

**一句话结论：本页统一全书 B 部分第 1–12 章出现的全部核心数学与物理符号（共 48 条），逐条标明含义、张量形状或物理单位及首次出现章节，防止跨学科符号串台。**

> 📌 **【已核实的事实】** 全书严格执行以下四项防混淆记号约定：① 真实机器人物理时间步一律写作**下标 $t$**（如 $a_t, F_t, \mathbf{A}_t$），Flow Matching 虚拟去噪时间一律写作**上标或括号参数 $\tau \in [0, 1]$**（如 $\mathbf{A}_t^\tau, x^{(\tau)}$，与 $\pi_0$ 原文一致），机械臂关节力矩写作 $\tau_{\text{joint}}$（第 2 章简记为 $\tau$）；② 物理量一律采用国际单位制 SI（米 $\text{m}$、牛顿 $\text{N}$、帕斯卡 $\text{Pa}$、弧度 $\text{rad}$、秒 $\text{s}$），手算与图表展示挠度时换算为毫米 $\text{mm}$；③ 四元数默认标量在前 $[q_w, q_x, q_y, q_z]^\top$；④ **跨章字母复用提醒**：受各学科通行惯例影响，字母 $x$ 在第 3 章指末端位置、第 4–6 章指沿梁坐标、第 7 章带下标 $x_i$ 指第 $i$ 帧压入位移、第 9 章带上标 $x^{(\tau)}$ 指 1D 玩具动作；字母 $q$ 在第 1 章指四元数、第 4 章指分布载荷 $q(x)$、第 5 章指模态坐标 $q_i(t)$、第 9 章指路径条件分布 $q(\mathbf{A}_t^\tau\mid\mathbf{A}_t)$；字母 $\theta$ 在第 2 章指机械臂关节角、在第 8–9 章作下标指神经网络可训练权重（$\pi_\theta, \mathbf{v}_\theta$）；曲率半径已专门改记 $R_\kappa$ 以避开材料密度 $\rho$，高斯噪声改记 $\boldsymbol{\varepsilon}$ 以避开第 8 章出错率 $\epsilon$。

---

### 一、机器人运动学、力觉与柔顺控制（第 1–3 章）

| 符号 | 含义 | 形状 / 单位 | 首次出现章节 |
| --- | --- | --- | --- |
| $\{B\}, \{T\}, \{S\}, \{C\}$ | 基座坐标系、工具/末端坐标系、腕部力传感器坐标系、接触点坐标系 | 右手笛卡尔坐标系 | [B01 位姿与坐标变换](ch01-pose-transforms.md) / [B02 力、力矩与六维力传感器](ch02-wrench-ft-sensor.md) |
| ${}^B p,\; {}^T p$ | 空间点在 $\{B\}$ 系或 $\{T\}$ 系下的三维坐标向量 | $\mathbb{R}^3$，$\text{m}$ | [B01 位姿与坐标变换](ch01-pose-transforms.md) |
| $R_{B,T}$ | 描述 $\{T\}$ 相对 $\{B\}$ 旋转朝向的正交矩阵（$R\in SO(3)$） | $\mathbb{R}^{3\times 3}$，无量纲 | [B01 位姿与坐标变换](ch01-pose-transforms.md) |
| $p_{B,T}$ | $\{T\}$ 原点在 $\{B\}$ 系下的平移位置向量 | $\mathbb{R}^3$，$\text{m}$ | [B01 位姿与坐标变换](ch01-pose-transforms.md) |
| $T_{B,T}$ | 从 $\{T\}$ 到 $\{B\}$ 的齐次变换矩阵（$T \in SE(3)$） | $\mathbb{R}^{4\times 4}$ | [B01 位姿与坐标变换](ch01-pose-transforms.md) |
| $q = [q_w, q_x, q_y, q_z]^\top$ | 单位四元数（标量在前，$\|q\|_2 = 1$） | $\mathbb{R}^4$，无量纲 | [B01 位姿与坐标变换](ch01-pose-transforms.md) |
| $a_t$ | 机器人第 $t$ 步单步笛卡尔位姿动作（3 位置 + 4 四元数；不含夹爪，实际 VLA 常附带 +1 维夹爪宽度） | $\mathbb{R}^7$ | [B01 位姿与坐标变换](ch01-pose-transforms.md) |
| $f,\; m$ | 三维接触力向量与三维力矩向量（$m = r \times f$） | $\mathbb{R}^3$，$\text{N}$ 与 $\text{N}\cdot\text{m}$ | [B02 力、力矩与六维力传感器](ch02-wrench-ft-sensor.md) |
| $F = [f; m]$ | 六维力旋量（Wrench） | $\mathbb{R}^6$ | [B02 力、力矩与六维力传感器](ch02-wrench-ft-sensor.md) |
| $[r]_\times$ | 三维向量 $r$ 对应的反对称叉乘矩阵 | $\mathbb{R}^{3\times 3}$，$\text{m}$ | [B02 力、力矩与六维力传感器](ch02-wrench-ft-sensor.md) |
| $\theta,\; \tau_{\text{joint}}$ | 机械臂关节角度向量与各关节电机力矩向量（第 2 章简记为 $\tau$） | $\mathbb{R}^n$，$\text{rad}$ 与 $\text{N}\cdot\text{m}$ | [B02 力、力矩与六维力传感器](ch02-wrench-ft-sensor.md) |
| $J(\theta)$ | 机械臂几何雅可比矩阵（满足 $\dot{x}=J\dot{\theta}$ 与 $\tau = J^\top F$） | $\mathbb{R}^{6\times n}$（2D 为 $\mathbb{R}^{2\times 2}$） | [B02 力、力矩与六维力传感器](ch02-wrench-ft-sensor.md) |
| $F_{\text{raw}}, F_{\text{contact}}, F_{\text{grav}}, F_0$ | 传感器原始读数、纯净接触外力、工具自重旋量、静态零漂 | $\mathbb{R}^6$ | [B02 力、力矩与六维力传感器](ch02-wrench-ft-sensor.md) |
| $x, x_d,\; \dot{x}, \dot{x}_d$ | 末端当前/期望位置与当前/期望速度 | $\mathbb{R}^3$，$\text{m}$ 与 $\text{m/s}$ | [B03 机器人怎么“柔”](ch03-compliance-control.md) |
| $K,\; D,\; M_a$ | 柔顺控制刚度矩阵、阻尼矩阵与导纳虚拟惯性矩阵 | $\mathbb{R}^{3\times 3}$，$\text{N/m}$、$\text{N}\cdot\text{s/m}$、$\text{kg}$ | [B03 机器人怎么“柔”](ch03-compliance-control.md) |
| $S_{\text{pos}}, S_{\text{frc}}$ | 混合力–位控制正交位置/力选择矩阵（$S_{\text{pos}}+S_{\text{frc}}=I$） | $\mathbb{R}^{3\times 3}$ 对角 $0/1$ 矩阵 | [B03 机器人怎么“柔”](ch03-compliance-control.md) |
| $K_r, K_p, K_{\text{eq}}$ | 机械臂柔顺刚度、构件结构刚度、串联等效刚度（$1/K_{\text{eq}}=1/K_r+1/K_p$） | 标量或矩阵，$\text{N/m}$ | [B03 机器人怎么“柔”](ch03-compliance-control.md) |

---

### 二、结构力学、振动模态、有限元与可辨识性（第 4–7 章）

| 符号 | 含义 | 形状 / 单位 | 首次出现章节 |
| --- | --- | --- | --- |
| $L,\; b,\; h$ | 悬臂薄板/梁的长度、截面宽度、截面厚度 | 标量，$\text{m}$ | [B04 梁为什么会弯](ch04-beam-bending.md) |
| $w(x),\; w(x,t),\; R_\kappa$ | 沿梁长度 $x$ 处的横向弯曲挠度（向下为正）与中性轴曲率半径 | 函数/标量，$\text{m}$ | [B04 梁为什么会弯](ch04-beam-bending.md) / [B05 振动模态与低维形变表征](ch05-vibration-modes.md) |
| $\sigma_{xx},\; \varepsilon_{xx}$ | 梁轴向弯曲正应力与正应变（胡克定律 $\sigma_{xx}=E\varepsilon_{xx}$） | $\text{Pa}$ 与无量纲 | [B04 梁为什么会弯](ch04-beam-bending.md) |
| $E,\; \nu$ | 材料杨氏模量（铝合金 $70\text{ GPa}$）与泊松比（铝合金 $0.33$） | 标量，$\text{Pa}$ 与无量纲 | [B04 梁为什么会弯](ch04-beam-bending.md) |
| $I,\; EI$ | 截面惯性矩（矩形 $bh^3/12$）与弯曲刚度 | $\text{m}^4$ 与 $\text{N}\cdot\text{m}^2$ | [B04 梁为什么会弯](ch04-beam-bending.md) |
| $M(x), V(x), q(x)$ | 截面内弯矩、截面剪力、横向分布载荷 | $\text{N}\cdot\text{m}$、$\text{N}$、$\text{N/m}$ | [B04 梁为什么会弯](ch04-beam-bending.md) |
| $\delta$ | 悬臂梁自由端最大挠度 $\delta = w(L) = FL^3/(3EI)$ | 标量，$\text{m}$ | [B04 梁为什么会弯](ch04-beam-bending.md) |
| $D_{\text{plate}}$ | Kirchhoff–Love 薄板单宽抗弯刚度 $Eh^3/[12(1-\nu^2)]$ | 标量，$\text{N}\cdot\text{m}$ | [B04 梁为什么会弯](ch04-beam-bending.md) |
| $\rho,\; A$ | 材料密度（铝 $2700\text{ kg/m}^3$）与截面积 $A=bh$ | $\text{kg/m}^3$ 与 $\text{m}^2$ | [B05 振动模态与低维形变表征](ch05-vibration-modes.md) |
| $\omega_i, f_i, \beta_i$ | 第 $i$ 阶固有角频率、固有频率、空间波数（悬臂特征方程 $\cos(\beta L)\cosh(\beta L)=-1$） | $\text{rad/s}$、$\text{Hz}$、$\text{m}^{-1}$ | [B05 振动模态与低维形变表征](ch05-vibration-modes.md) |
| $\phi_i(x),\; q_i(t)$ | 第 $i$ 阶标准正交振型与广义模态坐标（$w=\sum_i q_i\phi_i$） | 无量纲函数与 $\text{m}$ | [B05 振动模态与低维形变表征](ch05-vibration-modes.md) |
| $L_e,\; \xi$ | 有限元单个梁单元长度与局部无量纲坐标 $\xi\in[0,1]$ | $\text{m}$ 与无量纲 | [B06 有限元最小例子](ch06-fem-minimal.md) |
| $N_1(\xi)\dots N_4(\xi)$ | 三次 Hermite 梁单元形函数 | 函数（位移无量纲，转角 $\text{m}$） | [B06 有限元最小例子](ch06-fem-minimal.md) |
| $k_e,\; K,\; u,\; f$ | 单元刚度矩阵、全局刚度矩阵、全局节点广义位移向量、载荷向量 | $k_e\in\mathbb{R}^{4\times 4}$，全局 $2(N+1)$ 维 | [B06 有限元最小例子](ch06-fem-minimal.md) |
| $k,\; k_{\text{tip}},\; \hat{k}$ | 未知构件真实等效端部刚度（$3EI/L^3$，第 4 章记 $k_{\text{tip}}$）与最小二乘估计刚度 | 标量，$\text{N/m}$ | [B04 梁为什么会弯](ch04-beam-bending.md) / [B07 可辨识性：什么时候需要力“历史”](ch07-identifiability-force-history.md) |
| $\epsilon_i,\; \sigma_F$ | 第 $i$ 帧力传感器高斯测量噪声及其标准差 | 标量，$\text{N}$ | [B07 可辨识性：什么时候需要力“历史”](ch07-identifiability-force-history.md) |
| $a \in (0, L]$ | 未知外部接触点距夹爪固支端的有效悬臂力臂距离 | 标量，$\text{m}$ | [B07 可辨识性：什么时候需要力“历史”](ch07-identifiability-force-history.md) |

---

### 三、模仿学习、Flow Matching、VLA 与实验统计（第 8–12 章）

| 符号 | 含义 | 形状 / 单位 | 首次出现章节 |
| --- | --- | --- | --- |
| $o_t,\; \mathbf{o}_t$ | 第 $t$ 步原始多模态观测（RGB+语言+状态+力）及 VLM 编码特征 | 多模态字典 / 特征张量 | [B08 模仿学习](ch08-imitation-learning.md) / [B09 扩散策略与 Flow Matching](ch09-diffusion-flow-matching.md) |
| $\pi_\theta,\; \mathcal{L}_{\text{BC}}$ | 参数为 $\theta$ 的策略网络与行为克隆训练损失 | 神经网络 / 标量 | [B08 模仿学习](ch08-imitation-learning.md) |
| $T,\; \epsilon,\; H$ | 回合总步数、专家分布下单步出错率、动作块预测长度（Chunk Size） | 整数 / 标量 / 整数 | [B08 模仿学习](ch08-imitation-learning.md) |
| $\mathbf{A}_t,\; \mathbf{A}_t^\tau,\; x^{(\tau)}$ | 未来 $H$ 步目标干净动作块与流时刻 $\tau$ 处的带噪动作（$d_a$ 为单步动作维度；1D 玩具记 $x^{(\tau)}$） | $\mathbb{R}^{H\times d_a}$ / 标量 | [B09 扩散策略与 Flow Matching](ch09-diffusion-flow-matching.md) |
| $\boldsymbol{\varepsilon} \sim \mathcal{N}(\mathbf{0}, I)$ | Flow Matching 起始标准高斯噪声（区别于第 8 章单步出错率 $\epsilon$） | 同 $\mathbf{A}_t$ 形状 | [B09 扩散策略与 Flow Matching](ch09-diffusion-flow-matching.md) |
| $\tau \in [0, 1],\; \delta_{\text{step}}$ | Flow Matching 虚拟生成时间与前向欧拉积分步长（默认 $0.1$） | 标量，无量纲 | [B09 扩散策略与 Flow Matching](ch09-diffusion-flow-matching.md) |
| $\mathbf{v}_\theta,\; \mathbf{u}$ | 神经网络预测速度场与线性插值条件目标速度场（$\mathbf{A}_t - \boldsymbol{\varepsilon}$） | 同 $\mathbf{A}_t$ 形状 | [B09 扩散策略与 Flow Matching](ch09-diffusion-flow-matching.md) |
| $Q, K, V,\; d_k$ | Transformer 查询/键/值矩阵与单头缩放维度 | $\mathbb{R}^{L_{\text{seq}}\times d_k}$ 与正整数 | [B10 Transformer、VLM 与 VLA](ch10-transformer-vlm-vla.md) |
| $A,\; M_{\text{mask}}$ | Softmax 归一化注意力权重矩阵与注意力掩码（$0$ 或 $-\infty$） | $\mathbb{R}^{L_{\text{seq}}\times L_{\text{seq}}}$ | [B10 Transformer、VLM 与 VLA](ch10-transformer-vlm-vla.md) |
| $z_t,\; \hat{z}_t$ | 真实与估计的显式低维形变/物理状态表征 | 低维向量（如前 $m$ 阶模态+裕度） | [B05 振动模态与低维形变表征](ch05-vibration-modes.md) / [B12 实验设计与因果消融](ch12-experimental-design-ablation.md) |
| $\gamma, \beta, \odot$ | FiLM 仿射调制的逐通道缩放向量、平移偏置与逐元素乘法 | $\mathbb{R}^d$、$\mathbb{R}^d$、运算符 | [B11 力信号怎么接进策略](ch11-force-injection-vla.md) |
| $E_m, w_m$ | MoE 第 $m$ 个子专家网络输出与动态门控路由权重 | $\mathbb{R}^d$ 与 $\in [0, 1]$ | [B11 力信号怎么接进策略](ch11-force-injection-vla.md) |
| $n, k_{\text{succ}}, \hat{p}, z_{\alpha/2}$ | 评测试验总数、成功次数、样本成功率、正态双侧分位数（95% 取 $1.96$） | 整数 / 整数 / 比例 / 标量 | [B12 实验设计与因果消融](ch12-experimental-design-ablation.md) |
| $\text{Task SR},\; \text{Safe SR}$ | 任务几何到位成功率与全程满足形变安全红线的形变安全成功率 | 百分比（%） | [B12 实验设计与因果消融](ch12-experimental-design-ablation.md) |

---

*本符号表与 A 部分 [17 术语表](../17-glossary.md)（74 条专业术语表）互为配套：查概念释义看术语表，查公式字母、形状与单位看本表。*
