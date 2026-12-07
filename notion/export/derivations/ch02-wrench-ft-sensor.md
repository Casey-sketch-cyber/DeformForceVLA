# B02 力、力矩与六维力传感器

## 1. 这一章要回答的问题

手腕上那块六维力传感器（6D F/T）测到的六个数字到底代表什么、如何换算到不同坐标系与机械臂各关节力矩（$\tau = J^\top F$），以及为什么铝板还没碰到卡槽时读数也不是 0？

## 2. 前置知识

- 必须先读 [B01 位姿与坐标变换](ch01-pose-transforms.md)（掌握旋转矩阵 $R$、坐标系换算与矩阵转置）；
- 所需数学基础：三维向量叉乘、多元函数偏导数（雅可比矩阵）；符号见 [B00 符号表](00-notation-table.md)。

## 3. 直觉

把六维力传感器想象成夹在机械臂手腕和夹爪之间的一块“超级精密三维电子秤”。当你握着一根 200 mm 长的 1 mm 铝板、用板尖轻轻碰了一下卡槽侧壁时，你的手腕不仅感觉到一股水平推力（**力 $f$**），还会立刻感到手腕被别着往一边拧转（**力矩 $m$**）——铝板越长，同样的推力让手腕感到的拧转劲儿越大。

**准确地说**，刚体空间受力由三维力向量 $f = [f_x, f_y, f_z]^\top$ 和三维力矩向量 $m = [m_x, m_y, m_z]^\top$ 共同构成六维**力旋量（Wrench）** $F = [f; m] \in \mathbb{R}^6$；力传感器内部的金属弹性体上贴有多组**应变片**（微小变形改变电阻），实际测得的是**穿过传感器横截面的全部合力与合力矩**。**比方不成立之处**：普通电子秤只测竖直向下的标量重量，而 6D F/T 不仅同时测六个方向，还会在手腕倾斜时把夹爪和铝板自身的重量按姿态投影到 $x, y, z$ 三个轴上，因此**就算根本没碰到任何物体，读数也绝不是 0**，而且随姿态不停变化！

## 4. 符号

| 符号 | 含义 | 形状 / 单位 |
| --- | --- | --- |
| $f = [f_x, f_y, f_z]^\top$ | 三维力向量 | $\mathbb{R}^3$，单位 $\text{N}$ |
| $m = [m_x, m_y, m_z]^\top$ | 三维力矩向量（$m = r \times f$） | $\mathbb{R}^3$，单位 $\text{N}\cdot\text{m}$ |
| $F = [f^\top, m^\top]^\top$ | 六维力旋量（Wrench） | $\mathbb{R}^6$（前 3 维 $\text{N}$，后 3 维 $\text{N}\cdot\text{m}$） |
| $[r]_\times$ | 向量 $r = [r_x, r_y, r_z]^\top$ 对应的 $3\times 3$ 反对称叉乘矩阵 | $\mathbb{R}^{3\times 3}$，单位 $\text{m}$ |
| $\theta \in \mathbb{R}^n,\; \tau \in \mathbb{R}^n$ | 机械臂关节角度向量与各关节电机力矩向量 | $\mathbb{R}^n$，$\text{rad}$ 与 $\text{N}\cdot\text{m}$ |
| $J(\theta)$ | 机械臂几何雅可比矩阵（$\dot{x} = J(\theta)\dot{\theta}$） | $\mathbb{R}^{6\times n}$（平面 2D 为 $\mathbb{R}^{2\times 2}$） |
| $F_{\text{raw}}, F_{\text{contact}}, F_{\text{grav}}, F_0$ | 传感器原始读数、真实接触力、工具重力旋量、传感器零漂 | $\mathbb{R}^6$ |

## 5. 推导

> 来源声明：力旋量坐标变换与虚功原理推导 $\tau = J^\top F$ 依据 *Craig, Introduction to Robotics (Ch. 5)* 与 *Lynch & Park, Modern Robotics (Ch. 3 & Ch. 5)*；重力补偿模型为机器人力控标准工程形式（见 `TA-VLA` Appendix A.2 与 *Siciliano et al., Robotics*）。

### 5.1 反对称矩阵与力旋量在不同坐标系间的变换

设坐标系 $\{C\}$（如铝板底部接触点）相对腕部传感器坐标系 $\{S\}$ 的姿态为 $R_{S,C}$、原点位置向量（从 $\{S\}$ 原点指向 $\{C\}$ 原点、在 $\{S\}$ 系下表达）为 $p_{S,C}$。如果在 $\{C\}$ 系下作用着力旋量 ${}^C F = [{}^C f;\; {}^C m]$，求等价搬运到腕部传感器 $\{S\}$ 处的力旋量 ${}^S F = [{}^S f;\; {}^S m]$：

1. **力的旋转**：自由向量只需旋转坐标系，因此 ${}^S f = R_{S,C}\, {}^C f$。
2. **力矩的平移与叠加**：根据刚体静力学“力线平移定理”，把作用在 $\{C\}$ 点的力平移到 $\{S\}$ 点，除了原有纯力偶矩旋转过来得到 $R_{S,C}\,{}^C m$ 外，还会多出一个附加力矩 $p_{S,C} \times {}^S f$：

$$
{}^S m = R_{S,C}\, {}^C m + p_{S,C} \times (R_{S,C}\, {}^C f)
$$

把三维叉乘 $r \times v$ 改写为矩阵乘法 $[r]_\times v$，其中反对称矩阵定义为：

$$
[r]_\times = \begin{bmatrix} 0 & -r_z & r_y \\ r_z & 0 & -r_x \\ -r_y & r_x & 0 \end{bmatrix}
$$

于是力旋量从 $\{C\}$ 系到 $\{S\}$ 系的完整 $6\times 6$ 变换矩阵（即伴随变换矩阵的转置逆形式，工程上常直接称为**力旋量伴随变换**）写为：

$$
\begin{bmatrix} {}^S f \\ {}^S m \end{bmatrix} = \begin{bmatrix} R_{S,C} & \mathbf{0}_{3\times 3} \\ [p_{S,C}]_\times R_{S,C} & R_{S,C} \end{bmatrix} \begin{bmatrix} {}^C f \\ {}^C m \end{bmatrix}
$$

> **物理洞察（直通第 7 章）**：如果只知道手腕上的力矩 ${}^S m$ 和力 ${}^S f$，当板尖处为纯点接触（${}^C m = \mathbf{0}$）且方向垂直于力臂时，$|{}^S m| = \|p_{S,C}\| \cdot \|{}^S f\|$，因此腕部力矩和力的比值携带了**接触点离手腕多远（力臂长度）**的宝贵信息！

### 5.2 用虚功原理三步推出 $\tau = J^\top F$

为什么关节力矩和末端力旋量之间恰好隔着雅可比矩阵的**转置 $J^\top$**，而不是 $J$ 或 $J^{-1}$？用静力学**虚功原理（Principle of Virtual Work）**三步即证：

1. **定义雅可比矩阵 $J(\theta)$**：机械臂正运动学给出末端位姿 $x = \mathrm{FK}(\theta)$。两边对时间求导（链式法则），速度满足 $\dot{x} = J(\theta)\dot{\theta}$，等价地，任意极小虚拟关节位移 $\delta\theta$ 引起的末端虚位移为：

$$
\delta x = J(\theta)\,\delta\theta
$$

2. **准静态功率 / 虚功守恒**：在准静态平衡（忽略加速度与关节摩擦）下，关节电机对抗外界所做的虚功必须严格等于末端向外施加力旋量 $F$ 所做的虚功：

$$
\tau^\top \delta\theta = F^\top \delta x
$$

3. **代入 $\delta x = J\,\delta\theta$ 并整理**：

$$
\tau^\top \delta\theta = F^\top (J\,\delta\theta) = (J^\top F)^\top \delta\theta
$$

因为上式对**任意**极小虚位移 $\delta\theta \in \mathbb{R}^n$ 都必须成立，两边向量系数必相等，立刻得到机器人力控最著名的关系式：

$$
\tau = J(\theta)^\top F
$$

> **符号方向提醒**：若 $F$ 是**末端向外施加的力**，则平衡该外力所需的电机力矩为 $\tau = +J^\top F$；若传感器测到的是**环境反推末端的力 $F_{\text{ext}} = -F$**，则对应关系带负号 $\tau_{\text{ext}} = -J^\top F_{\text{ext}}$。具体代码里务必统一正方向！

### 5.3 六维力传感器的读数构成与重力补偿

在准静态低速装配（加速度极小、惯性力可忽略）下，腕部六维力传感器的原始读数 $F_{\text{raw}}$ 永远由三部分叠加而成：

$$
F_{\text{raw}} = F_{\text{contact}} + F_{\text{grav}}(R_{B,S}) + F_0
$$

其中：
- $F_{\text{contact}}$：我们真正关心的铝板与卡槽之间的接触外力；
- $F_0 \in \mathbb{R}^6$：传感器的静态**零漂（Zero-Drift / Bias）**，受温度、安装预紧力和电路漂移影响；
- $F_{\text{grav}}(R_{B,S})$：夹爪 + 铝板自身重力在**当前传感器姿态 $\{S\}$** 下的投影。设工具总质量为 $m_{\text{tool}}$，基座系下重力向量为 ${}^B f_g = [0, 0, -m_{\text{tool}} g]^\top$，工具质心在传感器系下的固定坐标为 ${}^S r_{\text{com}}$，则根据 [B01 位姿与坐标变换](ch01-pose-transforms.md) 旋转矩阵变换：

$$
{}^S f_g = R_{B,S}^\top \,{}^B f_g, \qquad {}^S m_g = {}^S r_{\text{com}} \times {}^S f_g, \qquad F_{\text{grav}} = \begin{bmatrix} {}^S f_g \\ {}^S m_g \end{bmatrix}
$$

**工程重力补偿标准做法**（离线标定 + 在线扣除）：先在自由空间（不碰任何东西）让机械臂摆出至少 3–6 个不同倾斜姿态记录 $(R_{B,S}^{(i)}, F_{\text{raw}}^{(i)})$，用线性最小二乘一次性标定出 $m_{\text{tool}}, {}^S r_{\text{com}}, F_0$ 共 10 个参数；运行时每帧读取机械臂实时姿态 $R_{B,S}(t)$，实时相减即得纯净接触力：

$$
\hat{F}_{\text{contact}}(t) = F_{\text{raw}}(t) - F_{\text{grav}}(R_{B,S}(t)) - F_0
$$

## 6. 手算例子

### 算例 A：铝板尖端受力换算到腕部传感器

1 mm 铝板长 $200\text{ mm}$ 竖直下垂，板尖接触点 $\{C\}$ 位于腕部传感器 $\{S\}$ 正下方 $p_{S,C} = [0, 0, -0.20]^\top\text{ m}$，坐标系方向一致（$R_{S,C} = I_3$）。板尖被卡槽侧壁向右推了 ${}^C f = [5.0, 0, 0]^\top\text{ N}$（纯点接触 ${}^C m = \mathbf{0}$）。

- 腕部测得力：${}^S f = I_3\, {}^C f = [5.0, 0, 0]^\top\text{ N}$；
- 腕部测得力矩：

$$
{}^S m = p_{S,C} \times {}^S f = \begin{bmatrix} 0 \\ 0 \\ -0.20 \end{bmatrix} \times \begin{bmatrix} 5.0 \\ 0 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ (-0.20)\times 5.0 - 0 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ -1.0 \\ 0 \end{bmatrix}\text{ N}\cdot\text{m}
$$

故腕部传感器读到的六维接触力旋量为 ${}^S F = [5.0, 0, 0, 0, -1.0, 0]^\top$。

### 算例 B：平面两连杆机械臂雅可比与 $\tau = J^\top F$

设平面两连杆机械臂连杆长 $l_1 = 0.5\text{ m},\; l_2 = 0.4\text{ m}$。正运动学为：

$$
x = l_1 \cos\theta_1 + l_2 \cos(\theta_1+\theta_2), \qquad y = l_1 \sin\theta_1 + l_2 \sin(\theta_1+\theta_2)
$$

对 $\theta_1, \theta_2$ 逐项求偏导得 $2\times 2$ 雅可比矩阵：

$$
J(\theta) = \begin{bmatrix} \frac{\partial x}{\partial \theta_1} & \frac{\partial x}{\partial \theta_2} \\ \frac{\partial y}{\partial \theta_1} & \frac{\partial y}{\partial \theta_2} \end{bmatrix} = \begin{bmatrix} -l_1 \sin\theta_1 - l_2 \sin(\theta_1+\theta_2) & -l_2 \sin(\theta_1+\theta_2) \\ l_1 \cos\theta_1 + l_2 \cos(\theta_1+\theta_2) & l_2 \cos(\theta_1+\theta_2) \end{bmatrix}
$$

取当前构型 $\theta_1 = 0^\circ,\; \theta_2 = 90^\circ$（大臂水平向右伸出 0.5 m，小臂竖直向上伸出 0.4 m），代入 $\sin 0^\circ=0,\cos 0^\circ=1,\sin 90^\circ=1,\cos 90^\circ=0$：

$$
J = \begin{bmatrix} -0.4 & -0.4 \\ 0.5 & 0 \end{bmatrix}, \qquad J^\top = \begin{bmatrix} -0.4 & 0.5 \\ -0.4 & 0 \end{bmatrix}
$$

1. 当末端向 $+y$（正上方）施加力 $f = [0, 10]^\top\text{ N}$ 时：

$$
\tau = J^\top f = \begin{bmatrix} -0.4 & 0.5 \\ -0.4 & 0 \end{bmatrix}\begin{bmatrix} 0 \\ 10 \end{bmatrix} = \begin{bmatrix} 5.0 \\ 0.0 \end{bmatrix}\text{ N}\cdot\text{m}
$$

**物理直觉核对**：此时小臂本身竖直向上，沿 $+y$ 推力恰好穿过肘关节 2（力臂为 0，所以 $\tau_2 = 0$！），相对肩关节 1 的水平力臂正好是大臂长 $0.5\text{ m}$（所以 $\tau_1 = 0.5 \times 10 = 5.0\text{ N}\cdot\text{m}$！）。

2. 当末端向 $+x$（正右方）施加力 $f = [10, 0]^\top\text{ N}$ 时：$\tau = [-4.0, -4.0]^\top\text{ N}\cdot\text{m}$（相对两个关节的竖直力臂都是小臂长 $0.4\text{ m}$！）。

### 算例 C：手腕倾斜 $30^\circ$ 时的重力补偿

设夹爪 + 铝板总重 $m_{\text{tool}} = 0.50\text{ kg}$（重力 $m_{\text{tool}} g = 4.90\text{ N}$），质心在传感器下方 ${}^S r_{\text{com}} = [0, 0, -0.08]^\top\text{ m}$，传感器零漂 $F_0 = [0.20, -0.10, 0.30, 0.01, -0.02, 0.005]^\top$。当手腕绕 $Y$ 轴倾斜 $\phi = 30^\circ$ 时，${}^S f_g = R_y(30^\circ)^\top [0,0,-4.9]^\top = [4.9\sin 30^\circ, 0, -4.9\cos 30^\circ]^\top = [2.45, 0, -4.2435]^\top\text{ N}$，重力附加力矩 ${}^S m_g = [0,0,-0.08]^\top \times [2.45, 0, -4.2435]^\top = [0, -0.1960, 0]^\top\text{ N}\cdot\text{m}$。因此即便铝板**悬在半空没碰任何东西**，传感器原始读数也高达 $[2.65, -0.10, -3.9435, 0.01, -0.2160, 0.005]^\top$！只有精确扣除 $F_{\text{grav}}(R_{B,S}) + F_0$ 后，才能从接触读数 $[7.65, -0.10, -3.9435, 0.01, -1.2160, 0.005]^\top$ 干净还原出真实接触力 $[5.0, 0, 0, 0, -1.0, 0]^\top$。

## 7. 代码验证

- **配套 Notebook**：[`notion/notebooks/ch02-wrench-ft-sensor.ipynb`](../../notebooks/ch02-wrench-ft-sensor.ipynb)
- **已核对一致的输出数字**：
  - 腕部力旋量变换：`F_S = [5.0, 0.0, 0.0, 0.0, -1.0, 0.0]`；
  - 平面两连杆：`tau = [5.0, 0.0]`（$f=[0,10]$）与 `[-4.0, -4.0]`（$f=[10,0]$），均通过虚功恒等式 $\tau^\top\delta\theta = f^\top\delta x$ 校验；
  - 重力补偿还原误差：$\max|\hat{F}_{\text{contact}} - F_{\text{contact}}| = 8.88\times 10^{-16}$；同时验证若仅做静态“竖直去皮”而不做姿态重力补偿，倾斜 $30^\circ$ 就会平白冒出 **$2.45\text{ N}$ 的假侧向力**！

## 8. 常见误解

1. **误解一：“开机没碰东西时按一下‘去零（Tare）’，后面作业中六维力读数就是纯接触力了。”**
   - **纠正**：大错特错！按一下去零只能扣掉**当前单一姿态**下的重力分量。只要机械臂手腕一转角度（如上面算例仅倾斜 $30^\circ$），夹爪+铝板自重就会重新投影出 $2.45\text{ N}$ 的假水平力——对 1 mm 铝板而言，这已经足以让策略误以为薄板弯了 22 mm 而乱退让！必须做随姿态实时更新的**动态重力补偿**。
2. **误解二：“如果机械臂没有外置六维力传感器，就用各关节电机力矩反算 $F = (J^\top)^{-1}\tau$ 效果一样。”**
   - **纠正**：仅在低减速比、低摩擦的力控臂（如 Franka FR3）上能近似估计，且存在两大硬伤：（a）工业臂高减速比齿轮箱摩擦和滞回远大于弱刚性薄板 0.5–2 N 的微小接触力（`IndustReal` Sec. IV 甚至因此直接弃用 Franka 关节力矩观测）；（b）接近奇异构型时 $J^\top$ 接近不可逆，微小力矩噪声会被无限放大。这也是为什么精细装配通常仍配备腕部 6D F/T（或用 `FACTR 2` 的 LSTM 滞回补偿模型缓解）。

## 9. 和本项目 / 论文的关系

> 📌 **【已核实的事实】** [TA-VLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962)（CoRL，Appendix A.2）专门整节推导了 7-DoF 机械臂的 $\tau = J^\top F$ 空间雅可比力矩映射，用以论证关节力矩能有效反映末端接触状态；[ForceVLA](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2505.22159) [代码](https://github.com/ft-robotic/ForceVLA)（NeurIPS）、[ForceVLA2](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)（CVPR）与 [FM-VLA](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2607.18231)均采用腕部 6D 力旋量作为输入；[VIRDO](../18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2202.00868) [代码](https://github.com/MMintLab/VIRDO)（ICRA）与 [VIRDO++](../18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2210.03701) [代码](https://www.mmintlab.com/virdopp)（CoRL）直接利用腕部 6D 反作用力旋量（reaction wrench）结合局部点云反演弹性工具的三维形变场与外接触线。

> 🧭 **【Gemini 的判断】** 在弱刚性薄板装配中，腕部 6D F/T 的**力矩分量 $m$** 与**力分量 $f$** 同样关键：两者比值能为单点接触提供力臂线索（见 [B07 可辨识性：什么时候需要力“历史”](ch07-identifiability-force-history.md)），但因为 1 mm 铝板的典型接触力可能只有 0.5–5 N，如果真机实验不做高精度动态重力补偿与温漂校准，传感器噪声和假重力分量就会彻底淹没真实形变信号。

## 10. 练习

1. **【手算】雅可比构型变化**：在算例 B 中，把平面两连杆的肘关节改为完全伸直 $\theta_1 = 0^\circ, \theta_2 = 0^\circ$（大臂和小臂共线向右）。请手算新的雅可比矩阵 $J$，并解释为什么此时末端沿 $+x$ 方向施加 $10\text{ N}$ 拉力时两个关节所需力矩居然都是 $0$（机械臂处于什么状态）？
<details>
<summary>点击查看第 1 题参考答案</summary>

代入 $\theta_1=0^\circ, \theta_2=0^\circ$：$\sin 0=0, \cos 0=1$，得 $J = \begin{bmatrix}0 & 0\\0.9 & 0.4\end{bmatrix}$。此时 $\tau = J^\top [10, 0]^\top = [0, 0]^\top$！物理原因：手臂完全打直处于**运动学奇异构型（Singularity）**，沿手臂连线的拉力完全由连杆结构自身刚性骨架扛住，电机不需要出力，但同时机械臂也失去了沿 $x$ 方向主动运动的能力（$J$ 的秩从 2 降为 1，不可逆）。
</details>

2. **【手算】反推接触力臂**：若铝板竖直夹持在手腕正下方，重力补偿后腕部六维力传感器测得侧向力 $f_x = 2.0\text{ N}$、绕 $Y$ 轴力矩 $m_y = -0.30\text{ N}\cdot\text{m}$（其余分量为 0），假设为单点纯侧向接触（无局部接触力偶），求接触点距离手腕传感器正下方多远？
<details>
<summary>点击查看第 2 题参考答案</summary>

设接触点坐标 $p_{S,C} = [0, 0, -a]^\top$，由 $m_y = (-a)\cdot f_x \implies -0.30 = -a \times 2.0 \implies a = 0.15\text{ m} = 150\text{ mm}$。这说明接触发生在距手腕 150 mm 处（未到 200 mm 板尖）。
</details>

3. **【改代码看现象】**：打开 `ch02-wrench-ft-sensor.ipynb`，把倾斜角 `phi` 从 `30°` 改成 `60°` 或把工具质量 `m_tool` 改成 `1.2 kg`（典型工业夹爪重量），观察仅做固定去皮时会产生多大的假接触力与假力矩。
<details>
<summary>点击查看第 3 题参考答案</summary>

当 `m_tool = 1.2 kg` 且 `phi = 60°` 时，假侧向力达 $1.2 \times 9.8 \times \sin 60^\circ \approx 10.18\text{ N}$！对 1 mm 铝板（刚度 109.375 N/m），10 N 的假力对应超过 93 mm 的荒谬假挠度，足见动态重力补偿在真机力觉系统中的绝对必要性。
</details>

## 11. 三句话小结

1. 六维力传感器测的是穿过腕部截面的六维力旋量 $F=[f;m]\in\mathbb{R}^6$，跨坐标系搬运时力只需旋转，而力矩还会叠加力臂叉乘项 $p_{S,C}\times f$。
2. 由虚功原理直接导出 $\tau = J(\theta)^\top F$，它架起了笛卡尔空间末端接触力与机械臂各关节电机力矩之间的静态桥梁。
3. 原始力读数恒混有工具自重投影与温漂，必须按实时姿态做动态重力补偿才能提取弱刚性构件的真实微接触力。
