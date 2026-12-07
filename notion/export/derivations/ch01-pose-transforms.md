# B01 位姿与坐标变换

## 1. 这一章要回答的问题

一台机械臂末端在三维空间里的“位置和朝向（位姿）”如何用矩阵和四元数精确表示，为什么原方案里的单步动作写成 $a_t \in \mathbb{R}^7$，以及怎样把铝板尖端在夹爪里的坐标一步步换算到机械臂底座坐标系？

## 2. 前置知识

- 建议先读 [03 基础概念速览](../03-basic-concepts.md) 第 1–2 节（认识机械臂、末端执行器与工具中心点 TCP）；
- 所需数学基础：高中三维向量、三角函数、矩阵乘法；符号总览见 [B00 符号表](00-notation-table.md)。

## 3. 直觉

想象你拿着一块 1 mm 厚的铝板站在房间里：要知道铝板底端尖角现在离桌上的卡槽还有多远，你不能只报“我的手腕在房间哪个位置”，还必须说清“手腕朝哪边拧转了多少度”——因为手腕原地不动，只要转 90°，铝板尖端就会扫出 200 mm 的大弧线。你可以把**齐次变换矩阵 $T$** 想成一张同时记录“搬到哪（平移）”和“怎么转（旋转）”的**搬家指令卡**。

**准确地说**，刚体在三维欧几里得空间中的完整空间状态（称为**位姿，Pose**，数学上属于**特殊欧氏群 $SE(3)$**）包含 3 个平移自由度和 3 个旋转自由度，共 6 个独立自由度；为了把“先旋转、再平移”合写成一次矩阵乘法，我们在三维点末尾补一个 `1` 形成齐次坐标，用 $4\times 4$ 矩阵 $T_{B,T}$ 一次性完成坐标变换。**比方不成立之处**：“搬家指令卡”容易让人误以为“先搬后转”和“先转后搬”结果一样，但三维旋转与平移的矩阵复合**不满足交换律**（$T_1 T_2 \ne T_2 T_1$），顺序写反会把铝板尖端送到完全错误的位置。

## 4. 符号

| 符号 | 含义 | 形状 / 单位 |
| --- | --- | --- |
| $\{B\}, \{T\}, \{P\}$ | 基座坐标系（Base）、工具/末端坐标系（Tool）、零件/板尖坐标系（Part） | 右手笛卡尔坐标系 |
| ${}^B p,\; {}^T p$ | 同一个物理点在 $\{B\}$ 系与 $\{T\}$ 系下的三维坐标 | $\mathbb{R}^3$，单位 $\text{m}$ |
| $R_{B,T}$ | 描述 $\{T\}$ 相对 $\{B\}$ 朝向的 $3\times 3$ 旋转矩阵（属于 $SO(3)$） | $\mathbb{R}^{3\times 3}$，无量纲 |
| $p_{B,T}$ | $\{T\}$ 系原点在 $\{B\}$ 系下的位置向量 | $\mathbb{R}^3$，单位 $\text{m}$ |
| $T_{B,T}$ | 从 $\{T\}$ 到 $\{B\}$ 的 $4\times 4$ 齐次变换矩阵（属于 $SE(3)$） | $\mathbb{R}^{4\times 4}$，上左无量纲、上右 $\text{m}$ |
| $q = [q_w, q_x, q_y, q_z]^\top$ | 单位四元数（本书采用标量在前约定，$\|q\|_2=1$） | $\mathbb{R}^4$，无量纲 |
| $a_t$ | 机器人第 $t$ 步的笛卡尔位姿动作（3 维位置 + 4 维四元数） | $\mathbb{R}^7$（前 3 维 $\text{m}$，后 4 维无量纲） |

## 5. 推导

> 来源声明：旋转矩阵、齐次变换与四元数变换规则依据标准机器人学教材 *John J. Craig, Introduction to Robotics (4th ed., Ch. 2)* 与 *Kevin M. Lynch & Frank C. Park, Modern Robotics (Ch. 3)*；符号与算例步骤为本项目统一整理。

### 5.1 旋转矩阵 $R_{B,T}$ 的物理含义与正交性

设 $\{T\}$ 系的三个单位坐标轴方向向量 $\hat{x}_T, \hat{y}_T, \hat{z}_T$ 在基座系 $\{B\}$ 中表达为三个列向量。把它们按列排成 $3\times 3$ 矩阵，就得到旋转矩阵：

$$
R_{B,T} = \begin{bmatrix} {}^B\hat{x}_T & {}^B\hat{y}_T & {}^B\hat{z}_T \end{bmatrix} \in \mathbb{R}^{3\times 3}
$$

**一步一步验证为什么它能做坐标换算**：空间里有一个向量在 $\{T\}$ 系下的坐标是 ${}^T p = [x_T, y_T, z_T]^\top$，这表示该向量等于 $x_T \hat{x}_T + y_T \hat{y}_T + z_T \hat{z}_T$。把三个基向量都换成 $\{B\}$ 系下的列向量表达，立刻得到：

$$
{}^B p_{\text{rot}} = x_T ({}^B\hat{x}_T) + y_T ({}^B\hat{y}_T) + z_T ({}^B\hat{z}_T) = R_{B,T}\, {}^T p
$$

因为 $\hat{x}_T, \hat{y}_T, \hat{z}_T$ 两两垂直且长度为 1，并且遵守右手定则（$\hat{x}_T \times \hat{y}_T = \hat{z}_T$），所以任何合法旋转矩阵必须同时满足两条约束（构成**特殊正交群 $SO(3)$**）：

$$
R^\top R = I_3 \iff R^{-1} = R^\top, \qquad \det(R) = +1
$$

- **依据**：$R^\top R$ 的第 $(i,j)$ 个元素正好是第 $i$ 列与第 $j$ 列的点积，正交单位向量点积为 $\delta_{ij}$；$\det(R)=+1$ 保证它是纯旋转而非镜像翻转（镜像翻转行列式为 $-1$）。
- **绕 $Z$ 轴逆时针旋转 $\theta$ 的基本旋转矩阵**：$\hat{x}_T = [\cos\theta, \sin\theta, 0]^\top$，$\hat{y}_T = [-\sin\theta, \cos\theta, 0]^\top$，$\hat{z}_T = [0,0,1]^\top$，按列排布即得：

$$
R_z(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

### 5.2 齐次变换矩阵 $T_{B,T}$ 的构造、复合与求逆

如果 $\{T\}$ 系原点相对 $\{B\}$ 系原点还有平移 $p_{B,T}$，那么 $\{T\}$ 中的点 ${}^T p$ 换算到 $\{B\}$ 系的完整公式是：

$$
{}^B p = R_{B,T}\, {}^T p + p_{B,T}
$$

上式包含“一次乘法 + 一次加法”，若要连续经过“基座 $\{B\} \to$ 工具 $\{T\} \to$ 铝板尖端 $\{P\}$”多级坐标变换，展开会非常繁琐。于是我们在三维向量末尾添一个常数 $1$（齐次坐标），把上式写成等价的 $4\times 4$ 矩阵乘法：

$$
\begin{bmatrix} {}^B p \\ 1 \end{bmatrix} = \underbrace{\begin{bmatrix} R_{B,T} & p_{B,T} \\ \mathbf{0}_{1\times 3} & 1 \end{bmatrix}}_{T_{B,T}} \begin{bmatrix} {}^T p \\ 1 \end{bmatrix}
$$

- **复合法则（推导验证）**：若有第三坐标系 $\{P\}$ 满足 $\begin{bmatrix}{}^T p\\1\end{bmatrix} = T_{T,P}\begin{bmatrix}{}^P p\\1\end{bmatrix}$，直接代入上式并用分块矩阵乘法展开：

$$
T_{B,P} = T_{B,T} T_{T,P} = \begin{bmatrix} R_{B,T} & p_{B,T} \\ \mathbf{0}^\top & 1 \end{bmatrix}\begin{bmatrix} R_{T,P} & p_{T,P} \\ \mathbf{0}^\top & 1 \end{bmatrix} = \begin{bmatrix} R_{B,T} R_{T,P} & R_{B,T} p_{T,P} + p_{B,T} \\ \mathbf{0}^\top & 1 \end{bmatrix}
$$

注意下标像多米诺骨牌一样相邻抵消：$(B, T)\cdot(T, P) \to (B, P)$。显然交换顺序会得到 $R_{T,P} p_{B,T} + p_{T,P}$，一般不等于上式。

- **求逆公式（推导验证，无需硬做 $4\times 4$ 高斯消元）**：从 ${}^B p = R_{B,T}{}^T p + p_{B,T}$ 左乘 $R_{B,T}^\top$ 并移项，得 ${}^T p = R_{B,T}^\top {}^B p - R_{B,T}^\top p_{B,T}$，因此：

$$
T_{T,B} = T_{B,T}^{-1} = \begin{bmatrix} R_{B,T}^\top & -R_{B,T}^\top p_{B,T} \\ \mathbf{0}^\top & 1 \end{bmatrix}
$$

### 5.3 为什么不用 3 个欧拉角而用 4 维四元数？四元数与旋转矩阵互换

三维旋转只有 3 个自由度，但任何只用 3 个实数表示全局三维旋转的方案（如 Roll-Pitch-Yaw 欧拉角）在数学拓扑上都必然存在奇异点——当俯仰角达到 $\pm 90^\circ$ 时，偏航轴和滚转轴重合，丢失一个自由度（**万向节死锁，Gimbal Lock**），且神经网络在 $\pm 180^\circ$ 跳变处极难回归连续动作。因此机器人控制器与 VLA 策略常采用**单位四元数** $q = [q_w, q_x, q_y, q_z]^\top$（满足 $q_w^2 + q_x^2 + q_y^2 + q_z^2 = 1$）。

绕单位转轴 $\hat{\omega} = [\omega_x, \omega_y, \omega_z]^\top$ 旋转角度 $\theta$ 对应的单位四元数为（轴–角定义）：

$$
q = \begin{bmatrix} \cos(\theta/2) \\ \hat{\omega}\sin(\theta/2) \end{bmatrix} = \begin{bmatrix} q_w \\ q_x \\ q_y \\ q_z \end{bmatrix}
$$

- **四元数 $\to$ 旋转矩阵**（由 Rodrigues 旋转公式代入半角三角恒等式可得，见 *Modern Robotics* Appendix B）：

$$
R(q) = \begin{bmatrix} 1 - 2(q_y^2 + q_z^2) & 2(q_x q_y - q_z q_w) & 2(q_x q_z + q_y q_w) \\ 2(q_x q_y + q_z q_w) & 1 - 2(q_x^2 + q_z^2) & 2(q_y q_z - q_x q_w) \\ 2(q_x q_z - q_y q_w) & 2(q_y q_z + q_x q_w) & 1 - 2(q_x^2 + q_y^2) \end{bmatrix}
$$

- **旋转矩阵 $\to$ 四元数**（当迹 $\mathrm{tr}(R) = R_{11}+R_{22}+R_{33} > 0$ 时，由上式对角线求和 $\mathrm{tr}(R) = 3 - 4(q_x^2+q_y^2+q_z^2) = 4q_w^2 - 1$，结合非对角线作差即可解出）：

$$
q_w = \frac{1}{2}\sqrt{1 + \mathrm{tr}(R)}, \quad q_x = \frac{R_{32}-R_{23}}{4 q_w}, \quad q_y = \frac{R_{13}-R_{31}}{4 q_w}, \quad q_z = \frac{R_{21}-R_{12}}{4 q_w}
$$

（若 $\mathrm{tr}(R) \le 0$，工程上改用最大对角元素对应的 Shepperd 分支避免除以接近 0 的 $q_w$，见配套 notebook。）

### 5.4 原方案 $a_t \in \mathbb{R}^7$ 的准确含义

在 [01 我们的初步 idea（v0）](../01-initial-idea-v0.md)（`docs/IDEA.md` 第 3 节）中，单步笛卡尔位姿动作写作 $a_t \in \mathbb{R}^7$，其 7 个实数正是把末端工具中心点（TCP）的目标三维位置与目标单位四元数拼在一起：

$$
a_t = \begin{bmatrix} p_x & p_y & p_z & q_w & q_x & q_y & q_z \end{bmatrix}^\top \in \mathbb{R}^7
$$

> **工程细节提醒**：不同代码库对四元数顺序约定不同——PyTorch3D / MuJoCo / 本书推导采用标量在前 `[w, x, y, z]`，而 SciPy / ROS / Isaac Lab 常采用标量在后 `[x, y, z, w]`；写代码前务必核对顺序！另外部分机器人系统若附带 1 维夹爪开合指令，也会出现 7 维（6 维增量位姿 + 1 维夹爪）或 8 维（3 位置 + 4 四元数 + 1 夹爪），阅读论文时务必核对具体定义。

## 6. 手算例子

**题目**：机械臂夹紧 1 mm 铝板准备插入卡槽。工具坐标系 $\{T\}$ 相对基座 $\{B\}$ 绕 $Z$ 轴逆时针旋转 $\theta = 90^\circ$，且工具原点在基座系下的位置为 $p_{B,T} = [0.50, 0.20, 0.30]^\top\text{ m}$。铝板上某参考点在工具坐标系下的坐标为 ${}^T p = [0.10, 0.05, -0.20]^\top\text{ m}$。请手算：（1）该点在基座系下的坐标 ${}^B p$；（2）该姿态的单位四元数 $q_{B,T}$ 与 7 维动作 $a_t$。

**第 1 步：写出旋转矩阵与齐次变换矩阵**
因 $\cos 90^\circ = 0,\; \sin 90^\circ = 1$：

$$
R_{B,T} = R_z(90^\circ) = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad T_{B,T} = \begin{bmatrix} 0 & -1 & 0 & 0.50 \\ 1 & 0 & 0 & 0.20 \\ 0 & 0 & 1 & 0.30 \\ 0 & 0 & 0 & 1 \end{bmatrix}
$$

**第 2 步：逐行矩阵乘法计算 ${}^B p$**

$$
\begin{bmatrix} {}^B p \\ 1 \end{bmatrix} = \begin{bmatrix} 0 & -1 & 0 & 0.50 \\ 1 & 0 & 0 & 0.20 \\ 0 & 0 & 1 & 0.30 \\ 0 & 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 0.10 \\ 0.05 \\ -0.20 \\ 1 \end{bmatrix} = \begin{bmatrix} 0\times 0.10 + (-1)\times 0.05 + 0\times(-0.20) + 0.50 \\ 1\times 0.10 + 0\times 0.05 + 0\times(-0.20) + 0.20 \\ 0\times 0.10 + 0\times 0.05 + 1\times(-0.20) + 0.30 \\ 1 \end{bmatrix} = \begin{bmatrix} 0.45 \\ 0.30 \\ 0.10 \\ 1 \end{bmatrix}
$$

所以该点在基座系下坐标为 ${}^B p = [0.45,\; 0.30,\; 0.10]^\top\text{ m}$。

**第 3 步：手算对应四元数并反算检验**
绕 $\hat{\omega} = [0, 0, 1]^\top$ 转 $\theta = 90^\circ$，半角 $\theta/2 = 45^\circ$，$\cos 45^\circ = \sin 45^\circ = \frac{\sqrt{2}}{2} \approx 0.7071$：

$$
q_{B,T} = \begin{bmatrix} 0.7071 & 0 & 0 & 0.7071 \end{bmatrix}^\top
$$

用迹公式交叉检验：$\mathrm{tr}(R_{B,T}) = 0 + 0 + 1 = 1 > 0 \implies q_w = \frac{1}{2}\sqrt{1+1} = \frac{\sqrt{2}}{2} \approx 0.7071$，$q_z = \frac{R_{21}-R_{12}}{4q_w} = \frac{1 - (-1)}{2\sqrt{2}} = \frac{\sqrt{2}}{2}$，完全吻合！由此得到 7 维笛卡尔动作向量：

$$
a_t = \begin{bmatrix} 0.50 & 0.20 & 0.30 & 0.7071 & 0 & 0 & 0.7071 \end{bmatrix}^\top \in \mathbb{R}^7
$$

## 7. 代码验证

- **配套 Notebook**：[`notion/notebooks/ch01-pose-transforms.ipynb`](../../notebooks/ch01-pose-transforms.ipynb)
- **已核对一致的输出数字**：
  - `p_B = [0.45, 0.30, 0.10] m`（与手算分毫不差）；
  - 正交性误差 $\max|R^\top R - I| = 0.00\times 10^0$，$\det(R) = 1.000000$；
  - `q_BT = [0.707107, 0, 0, 0.707107]`，四元数 $\leftrightarrow$ 旋转矩阵互换误差 $= 1.61\times 10^{-16}$；
  - 复合非交换性验证：`T_BT @ T_TP` 位置为 `[0.50, 0.20, 0.10] m`，而反序 `T_TP @ T_BT` 为 `[0.50, 0.1155, 0.1415] m`。

## 8. 常见误解

1. **误解一：“把四元数和 $-q$ 喂给神经网络当回归目标没关系，反正它们表示同一个旋转。”**
   - **纠正**：$q$ 与 $-q$ 确实映射到完全相同的旋转矩阵 $R(q)=R(-q)$（四元数的**双倍覆盖**性质），但如果一条示教轨迹里相邻两帧符号突然从 $+q$ 翻成 $-q$，均方误差（MSE）或 Flow Matching 插值就会在中间把四元数平均到接近零向量，导致姿态发散。工程上必须对相邻帧强制做符号对齐（若 $q_t^\top q_{t-1} < 0$ 则取 $-q_t$），或在论文中改用 6D 连续旋转表征（如 `Diffusion Policy` Appendix A.2 所推荐）。
2. **误解二：“$T_{B,T}$ 的逆矩阵只要把平移取负 $-p_{B,T}$ 就行。”**
   - **纠正**：错误！由 5.2 节推导，$T_{B,T}^{-1}$ 的右上角是 $-R_{B,T}^\top p_{B,T}$，必须先把平移向量旋转到 $\{T\}$ 系下再取负。只有当 $R_{B,T}=I_3$（两坐标系完全平行）时才等于 $-p_{B,T}$。

## 9. 和本项目 / 论文的关系

> 📌 **【已核实的事实】** 在 `docs/IDEA.md`（见 [01 我们的初步 idea（v0）](../01-initial-idea-v0.md)）第 3 节中，原始方案把装配动作定义为笛卡尔空间 $a_t \in \mathbb{R}^7$。在核心论文里：[Diffusion Policy](../18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2303.04137)（Appendix A.2）专门对比了轴角、四元数与 6D 连续旋转表征对策略精度的影响；[ForceVLA2](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)（Sec. 3.2.1）使用末端 6D 位姿与 6D 腕力联合编码；[CompVLA](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.23614) [代码](https://compvla.github.io)（CoRL）直接在 $SE(3)$ 李群空间定义方向性刚度与虚拟位移；[CC-VLA / CR-VLA-Force](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.05832)（RA-L）对动作块中的姿态做 $SO(3)$ 球面插值以平滑送入高频控制器。

> 🧭 **【Gemini 的判断】** 仅靠裸笛卡尔位姿 $a_t \in \mathbb{R}^7$ 控制弱刚性薄板装配，会在出现毫米级定位误差时强行顶死卡槽并压弯构件（见 [12 审稿人会怎么看 v0](../12-reviewer-perspective-on-v0.md) 弱点 3 与 [B03 机器人怎么“柔”](ch03-compliance-control.md)）。后续无论是真机标定相机–基座外参（手眼标定 $T_{B,C}$），还是把腕部传感器力旋量换算到铝板尖端，都以本章的齐次变换为第一块地基。

## 10. 练习

1. **【手算】逆变换验证**：用第 6 节的 $T_{B,T}$，手算其逆矩阵 $T_{T,B} = T_{B,T}^{-1}$，再把 ${}^B p = [0.45, 0.30, 0.10]^\top$ 乘上去，验证是否能精确还原出 ${}^T p = [0.10, 0.05, -0.20]^\top$。
<details>
<summary>点击查看第 1 题参考答案</summary>

由 5.2 节公式，先求 $R_{B,T}^\top = \begin{bmatrix}0 & 1 & 0\\-1 & 0 & 0\\0 & 0 & 1\end{bmatrix}$，再算 $-R_{B,T}^\top p_{B,T} = -\begin{bmatrix}0.20\\-0.50\\0.30\end{bmatrix} = \begin{bmatrix}-0.20\\0.50\\-0.30\end{bmatrix}$。于是：
$$
T_{T,B} = \begin{bmatrix}0 & 1 & 0 & -0.20\\-1 & 0 & 0 & 0.50\\0 & 0 & 1 & -0.30\\0 & 0 & 0 & 1\end{bmatrix}
$$
乘以 $[0.45, 0.30, 0.10, 1]^\top$ 得：$x_T = 0.30 - 0.20 = 0.10$，$y_T = -0.45 + 0.50 = 0.05$，$z_T = 0.10 - 0.30 = -0.20$，精确还原！
</details>

2. **【手算】四元数归一化与旋转角**：已知某网络预测了未归一化的四元数 $\tilde{q} = [1, 0, 1, 0]^\top$，请把它归一化为单位四元数 $q$，并说明它表示绕哪根轴旋转了多少度。
<details>
<summary>点击查看第 2 题参考答案</summary>

模长 $\|\tilde{q}\|_2 = \sqrt{1^2+0^2+1^2+0^2} = \sqrt{2}$，归一化得 $q = [\frac{\sqrt{2}}{2}, 0, \frac{\sqrt{2}}{2}, 0]^\top$。对照 $q = [\cos(\theta/2), \hat{\omega}\sin(\theta/2)]^\top$：$\cos(\theta/2) = \frac{\sqrt{2}}{2} \implies \theta/2 = 45^\circ \implies \theta = 90^\circ$，单位转轴为 $\hat{\omega} = [0, 1, 0]^\top$，即**绕 $Y$ 轴逆时针旋转 $90^\circ$**。
</details>

3. **【改代码看现象】**：打开 `ch01-pose-transforms.ipynb` 第 2 个代码格，把 `rot_z` 分别改成 `45°` 和 `180°`，观察 `p_B` 如何变化；再把 `q_BT` 取负 `-q_BT` 验证旋转矩阵是否完全相同，并思考：如果把两个四元数 $q$ 和 $-q$ 直接做线性平均 $\frac{1}{2}(q + (-q))$ 会出什么事故？
<details>
<summary>点击查看第 3 题参考答案</summary>

运行结果：`theta_z = 45°` 时 `p_B = [0.5354, 0.3061, 0.10]`，`theta_z = 180°` 时 `p_B = [0.40, 0.15, 0.10]`（$z$ 坐标始终不变因为绕 $Z$ 轴旋转）。`max|R(q) - R(-q)| = 0.0` 验证了双倍覆盖；若直接平均 $q$ 与 $-q$ 会得到零向量 $[0,0,0,0]$，归一化时发生除零崩溃，这就是示教数据必须统一四元数半球符号（或用 6D 旋转表征）的直接原因。
</details>

## 11. 三句话小结

1. 三维刚体位姿由旋转矩阵 $R \in SO(3)$ 和平移向量 $p \in \mathbb{R}^3$ 组成，装入 $4\times 4$ 齐次矩阵 $T$ 后可用矩阵连乘完成多级坐标系换算，但乘法**不可交换**。
2. 单位四元数用 4 个数消除了 3 维欧拉角的万向节死锁，因此机械臂笛卡尔位姿动作常写作 $a_t \in \mathbb{R}^7$（3 维位置 + 4 维四元数），但工程上必须注意符号连续性与标量前后约定。
3. 本章的坐标变换是后续把腕部六维力搬运到接触点（[B02 力、力矩与六维力传感器](ch02-wrench-ft-sensor.md)）与标定相机/真机位姿的基础工具。
