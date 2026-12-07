# B03 机器人怎么“柔”

## 1. 这一章要回答的问题

位置控制、阻抗控制、导纳控制和混合力–位控制各自怎么算、有什么区别？当“柔顺机械臂（刚度 $K_r$）”去推“易弯铝板（刚度 $K_p$）”形成**串联弹簧**时，为什么会让“同样一个力读数对应多大形变”变得不再唯一？

## 2. 前置知识

- 必须先读 [B01 位姿与坐标变换](ch01-pose-transforms.md)（末端位姿）与 [B02 力、力矩与六维力传感器](ch02-wrench-ft-sensor.md)（六维力旋量与 $\tau = J^\top F$）；
- 所需数学基础：胡克定律 $F = kx$、一阶/二阶常微分方程基本概念；符号见 [B00 符号表](00-notation-table.md)。

## 3. 直觉

把 1 mm 铝板插进卡槽时，如果位置偏了 2 mm，用**位置控制**就像用一根焊死的铁棍猛捅锁孔——只要没到目标坐标，电机就把电流拉满硬顶，结果把铝板压弯甚至折坏；而**柔顺控制**则像你手腕放松、心里想着把钥匙往里送，一旦侧面蹭到锁孔边缘斜坡（倒角），手腕顺势向侧面让开一点，钥匙就滑进去了。

**准确地说**，柔顺控制并非让机械臂“软绵绵没力气”，而是用算法在机械臂末端构造一套**可编程的虚拟弹簧（刚度 $K$）与虚拟减震器（阻尼 $D$）**，并且可以在不同方向独立设定软硬（例如横向低刚度让位、插入方向控力推进）。**比方不成立之处**：人插钥匙时钥匙是几乎不变形的**刚体**，所有退让都由人手腕完成；而我们装 1 mm 铝板时，**机械臂手腕和铝板自己都会像两根首尾串在一起的弹簧同时弯曲**——机械臂到底让开了多少、铝板自己又弯了多少，单看一个力读数是分不清的！

## 4. 符号

| 符号 | 含义 | 形状 / 单位 |
| --- | --- | --- |
| $x, x_d$ | 末端当前实际位置与期望参考位置（平衡点） | $\mathbb{R}^3$（或 $SE(3)$），单位 $\text{m}$ |
| $\dot{x}, \dot{x}_d$ | 末端当前速度与期望速度 | $\mathbb{R}^3$，单位 $\text{m/s}$ |
| $K, D, M_a$ | 虚拟刚度矩阵、虚拟阻尼矩阵、导纳虚拟惯性矩阵 | $\mathbb{R}^{3\times 3}$（或 $6\times 6$），单位 $\text{N/m}$、$\text{N}\cdot\text{s/m}$、$\text{kg}$ |
| $S_{\text{pos}}, S_{\text{frc}}$ | 混合力–位控制的正交位置/力选择矩阵（$S_{\text{pos}}+S_{\text{frc}}=I$） | $\mathbb{R}^{3\times 3}$ 对角 $0/1$ 矩阵 |
| $K_r, K_p, K_{\text{eq}}$ | 机械臂控制柔顺刚度、构件自身结构刚度、串联等效总刚度 | 标量或矩阵，单位 $\text{N/m}$ |
| $\Delta x_r, \Delta x_p, \Delta x_{\text{tot}}$ | 机械臂让位位移、构件自身弹性形变、串联总位移 | 单位 $\text{m}$ |

## 5. 推导

> 来源声明：阻抗控制、导纳控制与混合力–位控制依据 *N. Hogan (1985), Impedance Control*、*Craig (Ch. 11)* 与 *Lynch & Park, Modern Robotics (Ch. 11)*；串联双柔顺耦合分析结合 *Li et al. (RCIM 2026)* 与本项目弱刚性装配场景整理，具体不可唯一性推导标为“推导（非原文）”。

### 5.1 位置控制 vs 阻抗控制 vs 导纳控制

1. **纯位置控制（Position Control）**：目标是让位置误差 $e = x_d - x \to 0$，控制器采用极高比例增益 $K_{\text{high}}$（等效刚度可达 $10^4\text{–}10^5\text{ N/m}$）。在自由空间轨迹极准，但一旦接触刚性卡槽（位置受环境锁死，$x$ 动不了），只要 $x_d - x$ 残留 2 mm，输出接触力就会飙升至几十到上百牛顿。

2. **阻抗控制（Impedance Control）**：核心逻辑是 “**输入位置/速度偏差 $\to$ 输出控制力/关节力矩**”。忽略惯性塑形（或用重力补偿后的准静态弹簧–阻尼模型），期望的末端交互力律为：

$$
F_{\text{cmd}} = K(x_d - x) + D(\dot{x}_d - \dot{x})
$$

再利用 [B02 力、力矩与六维力传感器](ch02-wrench-ft-sensor.md) 的 $\tau = J(\theta)^\top F_{\text{cmd}}$（加上机械臂自身重力补偿项 $g(\theta)$）直接下发给力矩可控的关节电机：

$$
\tau_{\text{cmd}} = J(\theta)^\top \bigl[K(x_d - x) + D(\dot{x}_d - \dot{x})\bigr] + g(\theta)
$$

- **物理依据**：当末端没碰到障碍时，$K(x_d - x)$ 把末端拉向 $x_d$，$D(\dot{x}_d - \dot{x})$ 消耗震荡动能防抖动（通常取临界阻尼 $D_i \approx 2\sqrt{M_i K_i}$）；一旦被卡槽挡住，末端不会无限加力，而是乖乖维持有限的弹簧力 $K(x_d - x)$。前提是机械臂必须开放**底层关节力矩控制接口**（如 Franka FR3、KUKA iiwa）。

3. **导纳控制（Admittance Control）**：许多工业机械臂（如传统位置伺服臂）不开放底层力矩接口，只接受位置指令。导纳控制把因果方向反过来——“**测外部六维力传感器读数 $F_{\text{ext}}$ $\to$ 实时算出目标位置该主动退让多少 $\Delta x$**”，再交给内置高精度位置环去跟踪 $x_{\text{ref}} = x_d + \Delta x$：

$$
M_a \ddot{\Delta x} + D_a \dot{\Delta x} + K_a \Delta x = F_{\text{ext}} - F_d
$$

当遇到恒定接触阻力 $F_{\text{ext}}$ 且达到稳态（$\ddot{\Delta x} = \dot{\Delta x} = 0$）时，退让量为 $\Delta x_{\infty} = K_a^{-1}(F_{\text{ext}} - F_d)$。

### 5.2 混合力–位控制（Hybrid Force–Position Control）

在插铝板入槽的接触阶段，不同坐标轴的物理约束完全不同：沿**贴紧卡槽壁或顶着槽底的法向**，位置被墙面锁死，强行控位置会硬顶，必须**专门控力**；而沿**顺着槽壁滑动的切向**，没有法向顶死，需要**专门控位置**。混合力–位控制用一对互补的对角选择矩阵 $S_{\text{pos}}$ 与 $S_{\text{frc}} = I - S_{\text{pos}}$ 把空间正交劈开：

$$
F_{\text{cmd}} = S_{\text{pos}}\bigl[K_p(x_d - x) + D_p(\dot{x}_d - \dot{x})\bigr] + S_{\text{frc}}\bigl[F_d + K_f(F_d - F_{\text{ext}})\bigr]
$$

因为 $S_{\text{pos}} S_{\text{frc}} = \mathbf{0}$，控力方向和控位方向在数学上彼此正交、互不打架（`ForceVLA2` CVPR 2026 的核心突破正是让 VLA 端到端输出混合力–位控制指令）。

### 5.3 串联弹簧模型：机械臂柔顺 $K_r$ 与构件刚度 $K_p$ 耦合（推导（非原文））

现在把视线放回一块 1 mm 铝板：当柔顺机械臂（虚拟弹簧刚度 $K_r$）夹着弹性铝板（板尖等效弯曲刚度 $K_p$）抵住刚性卡槽壁，并向卡槽方向给出偏心推进指令 $\Delta x_{\text{tot}}$ 时，机械臂柔顺环节和铝板弯曲环节处于**物理串联**状态：

1. **力的相等性**（准静态牛顿第三定律）：流过机械臂末端虚拟弹簧和铝板的接触力大小完全相等，都是腕部传感器测到的力 $F$：

$$
F = K_r \Delta x_r = K_p \Delta x_p
$$

2. **位移的可加性**：总推进指令（名义偏心量）等于机械臂自己退让的位移 $\Delta x_r$ 加上铝板自己弯掉的挠度 $\Delta x_p$：

$$
\Delta x_{\text{tot}} = \Delta x_r + \Delta x_p = \frac{F}{K_r} + \frac{F}{K_p} = F\left(\frac{1}{K_r} + \frac{1}{K_p}\right)
$$

3. **定义串联等效刚度 $K_{\text{eq}} \triangleq F / \Delta x_{\text{tot}}$**，立刻得到串联弹簧定律：

$$
\frac{1}{K_{\text{eq}}} = \frac{1}{K_r} + \frac{1}{K_p} \iff K_{\text{eq}} = \frac{K_r K_p}{K_r + K_p}
$$

4. **为什么串联会让“力读数对应多大形变”不唯一？（推导（非原文））**
   从上面三式解出铝板真实弯曲量 $\Delta x_p$ 占总位移的比例：

$$
\Delta x_p = \frac{F}{K_p} = \frac{K_r}{K_r + K_p}\,\Delta x_{\text{tot}}
$$

观察这个公式的致命后果：
- 即使**测到了完全一样的接触力 $F$**，甚至**测到了完全一样的总位移 $\Delta x_{\text{tot}}$（即等效刚度 $K_{\text{eq}}$ 完全相同）**，只要构件刚度 $K_p$ 未知（或机器人刚度 $K_r$ 同步在变），我们依然无法唯一确定铝板到底弯了多少 $\Delta x_p$！
- **刚体近似 vs 弱刚性现实**：在刚体装配里 $K_p \to \infty$，所以 $K_{\text{eq}} \approx K_r$、$\Delta x_p \approx 0$；但在 1 mm 铝板（$K_p \approx 109\text{ N/m}$）装配里，$K_p$ 和典型协作臂柔顺刚度 $K_r$（$50\text{–}400\text{ N/m}$）处于**同一数量级**！调硬 $K_r$ 会把几乎全部定位误差强塞进铝板使其过弯；反之调软 $K_r$ 虽保护了铝板，但如果 $K_r$ 已知且用末端实测位移与指令位移之差算出了 $\Delta x_r = F/K_r$，依然需要知道 $K_p$ 才能算出铝板另一端的弯曲形变——这就直接引出了 [B07 可辨识性：什么时候需要力“历史”](ch07-identifiability-force-history.md) 的核心命题。

## 6. 手算例子

### 算例 A：三轴阻抗控制输出力手算

设机械臂三轴阻抗参数为 $K = \mathrm{diag}(200, 50, 400)\text{ N/m}$（$Y$ 轴侧向特意设柔，仅 $50\text{ N/m}$）、$D = \mathrm{diag}(28, 14, 40)\text{ N}\cdot\text{s/m}$。某瞬间位置误差 $x_d - x = [0.002,\; 0.010,\; 0.005]^\top\text{ m}$（$Y$ 轴偏了 10 mm），速度误差 $\dot{x}_d - \dot{x} = [0,\; -0.05,\; 0]^\top\text{ m/s}$（正以 0.05 m/s 沿 $+Y$ 滑开）。逐轴手算输出力：

- $F_x = 200 \times 0.002 + 28 \times 0 = \mathbf{0.40\text{ N}}$
- $F_y = 50 \times 0.010 + 14 \times (-0.05) = 0.50 - 0.70 = \mathbf{-0.20\text{ N}}$（阻尼项及时刹住了横向滑移速度！）
- $F_z = 400 \times 0.005 + 40 \times 0 = \mathbf{2.00\text{ N}}$

即 $F_{\text{cmd}} = [0.40,\; -0.20,\; 2.00]^\top\text{ N}$。

### 算例 B：串联弹簧不可唯一性手算（$F = 2.0\text{ N}$）

比较两种截然不同的“臂–板组合”：
- **工况 A（较硬臂 + 软板）**：$K_r = 200\text{ N/m},\; K_p = 100\text{ N/m}$
  - $K_{\text{eq}} = \frac{200\times 100}{200+100} = \mathbf{66.6667\text{ N/m}}$
  - 总位移 $\Delta x_{\text{tot}} = 2.0 / 66.6667 = \mathbf{30.00\text{ mm}}$，其中臂让位 $\Delta x_r = 2.0/200 = \mathbf{10.00\text{ mm}}$，**板真实弯曲 $\Delta x_p = 2.0/100 = \mathbf{20.00\text{ mm}}$**！
- **工况 B（较软臂 + 硬板）**：$K_r = 100\text{ N/m},\; K_p = 200\text{ N/m}$
  - $K_{\text{eq}} = \frac{100\times 200}{100+200} = \mathbf{66.6667\text{ N/m}}$（完全一样！）
  - 总位移 $\Delta x_{\text{tot}} = \mathbf{30.00\text{ mm}}$（完全一样！），但臂让位 $\Delta x_r = \mathbf{20.00\text{ mm}}$，**板真实弯曲 $\Delta x_p = \mathbf{10.00\text{ mm}}$（仅为工况 A 的一半！）**。

再对照本项目贯穿算例（$K_r = 200\text{ N/m}$）：
- 配 1 mm 铝板（$K_{p,1}=109.375\text{ N/m}$）：$K_{\text{eq}} = \frac{200\times 109.375}{309.375} = \mathbf{70.7071\text{ N/m}}$，在 $F=2.0\text{ N}$ 时板弯 **$18.29\text{ mm}$**；
- 配 2 mm 铝板（$K_{p,2}=875.0\text{ N/m}$）：$K_{\text{eq}} = \frac{200\times 875}{1075} = \mathbf{162.7907\text{ N/m}}$，在 $F=2.0\text{ N}$ 时板仅弯 **$2.29\text{ mm}$**。

## 7. 代码验证

- **配套 Notebook**：[`notion/notebooks/ch03-compliance-control.ipynb`](../../notebooks/ch03-compliance-control.ipynb)
- **已核对一致的输出数字**：
  - 阻抗力：`F = [0.40, -0.20, 2.00] N`；
  - 串联弹簧工况 A/B：`K_eq = 66.6667 N/m`，总位移 `30.00 mm`，板弯曲 `20.00 mm` vs `10.00 mm`；
  - 1 mm vs 2 mm 铝板（$K_r=200$）：`K_eq = 70.7071 N/m` vs `162.7907 N/m`；
  - 导纳阶跃仿真（$F=-2\text{ N}, K_a=100\text{ N/m}$）：1 秒后稳态退让 `-19.9890 mm`（理论 `-20.0000 mm`）；
  - 5 mm 横向偏心撞槽扫描：刚性位控把 **100%（5.00 mm）** 偏差全压成铝板弯曲，而将 $K_r$ 降到 $50\text{ N/m}$ 后，铝板弯曲暴降至 **1.57 mm（仅占 31.4%）**，接触力从 0.5468 N 降至 0.1716 N！

## 8. 常见误解

1. **误解一：“给纯位置 VLA 下面垫一个固定导纳控制器，就自动解决了接触硬顶问题。”**
   - **纠正**：[LeCo](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.31439) [代码](https://rtnow.github.io/leco/)（2026，脉络七）已经用真机实证击碎了这个幻觉——当慢速上层策略不感知底层导纳的退让时，导纳一遇阻退后，策略看到“末端怎么还没到达目标位姿”，就会在下一拍拼命加大推进指令，形成**“策略硬顶 vs 导纳退让”的恶性对抗冲突**！在弱刚性薄板上这种对抗会持续累积弹性能直至薄板压屈。
2. **误解二：“串联等效刚度大约等于两个刚度的平均值。”**
   - **纠正**：串联刚度永远**小于较软的那一根弹簧**（$K_{\text{eq}} < \min(K_r, K_p)$）！就像一根粗钢筋和一根细橡皮筋接在一起拉，整体表现出的软硬几乎完全由细橡皮筋决定。

## 9. 和本项目 / 论文的关系

> 📌 **【已核实的事实】** [ForceVLA2](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)（CVPR，Table 1）把动作空间从裸位控升级为混合力–位控制，5 项任务平均成功率从 `ForceVLA` 的 35.0% 跃升至 66.0%；[Wrench-ACT](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.37552)（2026，Table II）在紧公差插装中裸位姿动作仅 2–6%，直接力旋量动作达 74%；[CompVLA](../18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.23614) [代码](https://compvla.github.io)（CoRL）与 [Adaptive Compliance Policy / ACP](../18-literature-database.md)（2024 / 2025）[原文](https://arxiv.org/abs/2410.09309) [代码](https://adaptive-compliance.github.io)（RSS）通过变刚度输出大幅超越定刚度基线；[Delicate Snap-Fit Dual-Arm](../18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2511.18153)在弹性卡扣任务中纯位控仅 40%，事件变阻抗达 100%。

> 🤝 **【Gemini 与 Claude 双方共识】** Gemini 与 Claude 一致指出，`docs/IDEA.md` v0 的核心硬伤之一是动作空间仅为裸笛卡尔位姿 $a_t \in \mathbb{R}^7$（见 [12 审稿人会怎么看 v0](../12-reviewer-perspective-on-v0.md) 弱点 3 与 [10 脉络七：学习与柔顺控制结合](../10-track-07-compliance-control-learning.md) 脉络七）。更深一层，2025–2026 所有柔顺 VLA（`ForceVLA2`、`CompVLA`、`PaCo-VLA`、`CC-VLA`）都默认刚体工件（$K_p \to \infty$），尚未处理“机械臂柔顺 $K_r$ 与薄壁结构刚度 $K_p$ 串联耦合”的弱刚性装配控制问题。

## 10. 练习

1. **【手算】串联弹簧与刚度反推**：假设机械臂工作在已知的阻抗刚度 $K_r = 150\text{ N/m}$ 下，推送一块未知厚度的铝板抵住卡槽壁。实测名义指令推进量 $\Delta x_{\text{tot}} = 10\text{ mm}$，同时腕部传感器测得稳定侧向力 $F = 0.60\text{ N}$。请手算：（a）系统等效刚度 $K_{\text{eq}}$；（b）机械臂自己让开了多少 $\Delta x_r$；（c）铝板真实弯曲了多少 $\Delta x_p$，以及铝板的未知刚度 $K_p$ 是多少？
<details>
<summary>点击查看第 1 题参考答案</summary>

（a）$K_{\text{eq}} = F / \Delta x_{\text{tot}} = 0.60 / 0.010 = \mathbf{60.0\text{ N/m}}$；
（b）机械臂让位 $\Delta x_r = F / K_r = 0.60 / 150 = \mathbf{0.004\text{ m} = 4.0\text{ mm}}$；
（c）铝板弯曲 $\Delta x_p = \Delta x_{\text{tot}} - \Delta x_r = 10.0 - 4.0 = \mathbf{6.0\text{ mm}}$，由此反推出铝板自身刚度 $K_p = F / \Delta x_p = 0.60 / 0.006 = \mathbf{100.0\text{ N/m}}$（用串联公式校核：$\frac{1}{150}+\frac{1}{100} = \frac{1}{60}$，完全一致！）。注意：如果不知道指令推进量 $\Delta x_{\text{tot}}$（只看单帧力 $F=0.60\text{ N}$），就无法算出 $K_p$！
</details>

2. **【手算】混合力–位选择矩阵**：在把铝板沿 $-Z$ 方向竖直插入卡槽、同时允许铝板沿 $X$ 轴侧向贴紧槽壁保持 $2.0\text{ N}$ 轻靠力、沿 $Y$ 轴精准居中对位的场景里，请写出 $3\times 3$ 对角矩阵 $S_{\text{pos}}$ 和 $S_{\text{frc}}$。
<details>
<summary>点击查看第 2 题参考答案</summary>

$X$ 轴控力，$Y$ 和 $Z$ 轴控位置，因此：
$$
S_{\text{pos}} = \mathrm{diag}(0, 1, 1), \qquad S_{\text{frc}} = \mathrm{diag}(1, 0, 0)
$$
满足 $S_{\text{pos}} + S_{\text{frc}} = I_3$ 且 $S_{\text{pos}} S_{\text{frc}} = \mathbf{0}$。
</details>

3. **【改代码看现象】**：打开 `ch03-compliance-control.ipynb`，在第 1 格把导纳控制的阻尼系数 `D_a` 从 `20.0`（临界阻尼）改成 `2.0`（欠阻尼），打印前 1 秒内的最大过冲位移 `min(traj_x)*1000`，观察阻尼太小在接触瞬间会造成什么后果。
<details>
<summary>点击查看第 3 题参考答案</summary>

当 `D_a = 2.0` 时，系统严重欠阻尼，面对 `-2 N` 阶跃接触力时，导纳位置会猛烈过冲到约 `-34.5 mm`（远超 `-20 mm` 稳态值）并来回剧烈反弹震荡——在真实装配里这表现为机械臂一碰薄板就发生“高频打颤弹跳（chattering）”，可能瞬间激起铝板的 20.6 Hz 基频共振！
</details>

## 11. 三句话小结

1. 阻抗控制“测位置差出软力”、导纳控制“测外力让位置”、混合力–位控制则用正交矩阵把法向控力与切向控位解耦，它们是避免弱刚性装配硬顶的核心控制地基。
2. 当柔顺机械臂 $K_r$ 与弹性构件 $K_p$ 串联时，等效刚度满足 $1/K_{\text{eq}} = 1/K_r + 1/K_p$，比两者中更软的那个还要软。
3. 只要 $K_p$（或 $K_r$）未知，单帧接触力就无法唯一确定构件自身弯了多少，这直接呼应了审稿人弱点 3 与弱点 4。
