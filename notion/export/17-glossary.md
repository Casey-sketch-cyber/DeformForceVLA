# 17 术语表

**一句话结论：本页汇总了全套学习材料（00–16 页、B 部分推导与 C 部分核心论文精读）中出现的全部核心专业词汇（共 84 个），一词一行，按“硬件与力学 → 控制与仿真 → 机器人学习与 VLA → 评测、实验设计与学术名词”四大板块排列，用大白话讲清，随时可查。**

> 📌 **【已核实的事实】** 本术语表覆盖第 1 批总览页、第 2 批第一性原理推导及第 3 批 A 层核心论文精读中的全部高频专业词，并保持全项目唯一统一译法。特别提醒四处极易串台的跨学科重名词：① **“模态”**在 AI 里指“视觉/力觉等传感器通道（Modality）”，在力学里指“薄板的基本弯曲振型（Mode）”；② **“Oracle”**在论文评测中指“开上帝视角直接输入真值的理论天花板”，不是甲骨文数据库；③ **“倒角”**在机械装配里指“卡槽入口削出的引导斜坡面（Chamfer）”，而在 3D 视觉里**“倒角距离（Chamfer Distance, CD）”**指衡量两团点云几何贴合度的距离误差指标；④ **“本体”**在“本体状态（Proprioception）”中指机器人自身内部关节/位姿传感器读数，而在“跨本体（Cross-Embodiment）”中指不同型号/形态的机器人硬件本体。

---

### 一、硬件、感知与结构力学

| 中文术语 | 英文原名 | 一句话解释 | 讲解所在章节 |
| --- | --- | --- | --- |
| **弱刚性构件** | Weakly-Rigid / Thin-Walled Compliant Component | 如 1 mm 铝板、细长梁、薄壁舱门等一压就会弯、但仍具结构弹性与装配公差要求的工程零件 | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[06 脉络三：可变形与弱刚性构件装配](06-track-03-deformable-assembly.md) |
| **机械臂** | Robotic Arm / Manipulator | 由多段刚性连杆与旋转电机关节串联而成（常见 6/7 自由度）、将末端移到目标位姿的机器人本体 | [03 基础概念速览](03-basic-concepts.md)、B-第 1 章 |
| **协作机械臂** | Collaborative Robot (Cobot) | 带碰撞保护、质量较轻、适合实验室或人机共融环境（如 Franka FR3、UR5e、Flexiv）的机械臂 | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[15 待项目所有者回答的问题](15-questions-for-owner.md) |
| **末端执行器** | End-Effector (EE) | 安装在机械臂最前端、直接抓持或接触零件的工具（如平行二指夹爪、真空吸盘） | [03 基础概念速览](03-basic-concepts.md)、B-第 1 章 |
| **工具中心点** | Tool Center Point (TCP) | 预先标定在夹爪两指尖正中心、用于下发位置和姿态指令的参考点 | [03 基础概念速览](03-basic-concepts.md)、B-第 1 章 |
| **位姿（笛卡尔位姿）** | Pose (Cartesian Pose) | 末端在三维直角坐标系中的位置 $(x,y,z)$ 与朝向姿态（常以 4 维四元数表达，共 7 个数 $a_t \in \mathbb{R}^7$） | [03 基础概念速览](03-basic-concepts.md)、B-第 1 章 |
| **四元数与万向节死锁** | Quaternion & Gimbal Lock | 用 4 个实数表达三维旋转朝向，避免三个欧拉旋转角在特定角度转轴重合而丢掉一个旋转自由度（万向节死锁） | [03 基础概念速览](03-basic-concepts.md)、B-第 1 章 |
| **本体状态** | Proprioception / Proprioceptive State | 机器人自身内部传感器测得的关节角度、速度或末端位姿（SmolVLA 中记为 `OBS_STATE`） | [01 我们的初步 idea（v0）](01-initial-idea-v0.md)、[04 脉络一：VLA 与通用机器人策略底座](04-track-01-vla-foundations.md) |
| **关节力矩** | Joint Torque ($\tau_{\text{joint}}$) | 机械臂各旋转关节电机输出的扭转力矩（常由电机电流 $\tau=k_t i$ 估算），可免外置力传感器反映末端外力，但易受自重与减速箱静摩擦污染 | B-第 2 章、C-`TA-VLA` 精读 |
| **雅可比矩阵与虚功原理** | Jacobian Matrix ($J(\theta)$) & Virtual Work | 几何雅可比 $J$ 把关节转速映射到末端速度（$\dot{x}=J\dot{\theta}$）；由能量守恒（虚功原理）推出其转置 $J^\top$ 把末端外力映射到各关节力矩（$\tau=J^\top F$） | B-第 2 章、C-`TA-VLA` 精读 |
| **点云与 RGB-D** | Point Cloud & RGB-D | RGB-D 是彩色图加像素深度图；点云是把物体三维表面离散成成千上万个 $(x,y,z)$ 空间坐标点的集合（如 `VIRDO++` 的 3D 视觉输入） | [07 脉络四：形变状态估计与形状感知](07-track-04-deformation-estimation.md)、C-`VIRDO++` 精读 |
| **六维力传感器** | 6-Axis Force/Torque Sensor (6D F/T) | 装在手腕处、内部靠微变形变阻的应变片同时测三轴推拉力与三轴拧转力矩的传感器 | [03 基础概念速览](03-basic-concepts.md)、B-第 2 章 |
| **力旋量** | Wrench | 把三维力向量 $f$ 与三维力矩向量 $m = r \times f$（力臂与力的叉乘）拼在一起的六维广义力 $F = [f; m] \in \mathbb{R}^6$ | [03 基础概念速览](03-basic-concepts.md)、B-第 2 章 |
| **重力补偿与零漂** | Gravity Compensation & Zero-Drift | 从六维力读数中扣掉夹爪/零件自重与传感器温漂，还原纯接触外力的预处理步骤 | [03 基础概念速览](03-basic-concepts.md)、B-第 2 章 |
| **力–位移历史** | Force–Displacement History | 过去一小段时间窗口内“机械臂每多推一点、手腕反推力涨了多少”的配对时序记录，其斜率可反推未知刚度 | [00 一页读懂](00-one-page-overview.md)、[02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、B-第 7 章 |
| **视触觉传感器** | Visuotactile / Optical Tactile Sensor | 如 GelSight / DIGIT，用微型相机拍弹性凝胶表面压印变形来感知局部接触几何与剪切滑移 | [05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、[07 脉络四：形变状态估计与形状感知](07-track-04-deformation-estimation.md) |
| **惯性测量单元** | Inertial Measurement Unit (IMU) | 测量加速度与角速度/倾角的微型芯片传感器（文献中贴在柔性连杆上，不同于腕部力传感器） | [06 脉络三：可变形与弱刚性构件装配](06-track-03-deformable-assembly.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md) |
| **ArUco 视觉标记与动捕** | ArUco Fiducial & Optical Motion Capture | 贴在薄板上的黑白二维码定位贴片或红外反光球，用于在真机上毫米级测量真实弯曲挠度（真值） | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[15 待项目所有者回答的问题](15-questions-for-owner.md) |
| **弹性挠度** | Elastic Deflection ($\delta$) | 薄板或悬臂梁在受力作用下偏离未变形直线位置的弯曲位移量 | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、B-第 4 章 |
| **杨氏模量** | Young's Modulus ($E$) | 衡量材料本身固有软硬程度的物理常数（如铝合金 $E \approx 70\text{ GPa}$，塑料远小于金属） | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md)、B-第 4 章 |
| **截面惯性矩** | Area Moment of Inertia ($I$) | 衡量构件截面几何形状抗弯能力的系数，矩形薄板满足 $I = b h^3 / 12$（$b$ 板宽，$h$ 板厚） | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、B-第 4 章 |
| **弯曲刚度** | Bending Stiffness ($EI$) | 材料软硬 $E$ 与截面抗弯几何系数 $I$ 的乘积；矩形板厚度翻倍，弯曲刚度变 $2^3 = 8$ 倍 | [00 一页读懂](00-one-page-overview.md)、[02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、B-第 4 章 |
| **悬臂梁与 Euler–Bernoulli 梁方程** | Cantilever Beam & Euler–Bernoulli Beam Equation | 一端固定、另一端自由受力的经典梁模型，小变形下端部集中力挠度解析解为 $\delta = FL^3/(3EI)$ | [01 我们的初步 idea（v0）](01-initial-idea-v0.md)、[02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、B-第 4 章 |
| **屈曲（压屈）** | Buckling | 薄板或细长梁受压达到临界载荷时，突然侧向大幅弓起失稳甚至折损的力学现象 | [00 一页读懂](00-one-page-overview.md)、[02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md) |
| **残余应力与回弹** | Residual Stress & Spring-Back | 强行压合构件后锁在结构内部像“拧紧橡皮筋”一样的隐蔽内力（易引发疲劳裂纹或复材分层），及卸载后弹回偏差 | [00 一页读懂](00-one-page-overview.md)、[02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[06 脉络三：可变形与弱刚性构件装配](06-track-03-deformable-assembly.md) |
| **安全裕度** | Safety Margin | 当前弯曲挠度或内应力距离允许红线（发生屈曲或永久损伤的阈值）还剩多少安全余量 | [00 一页读懂](00-one-page-overview.md)、[09 脉络六：策略中的显式物理中间表征](09-track-06-intermediate-representations.md) |
| **工程公差与垫片间隙** | Engineering Tolerance & Shim Gap | 装配允许的尺寸误差范围，以及薄壁壁板对合时因翘曲产生、传统需塞垫片消除的缝隙 | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[06 脉络三：可变形与弱刚性构件装配](06-track-03-deformable-assembly.md) |
| **弯曲/振动模态（Mode）** | Vibration / Bending Modes ($q_i$) | 力学概念：把复杂弯曲形状拆成前几阶基本正交弯曲振型的加权和以压缩维度（**区别于 AI 多模态 Modality**） | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[07 脉络四：形变状态估计与形状感知](07-track-04-deformation-estimation.md)、B-第 5 章 |
| **准静态** | Quasi-Static | 运动非常缓慢、可以忽略惯性加速与剧烈震动，任一瞬间都近似受力平衡的理想状态 | [12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md)、B-第 7 章 |
| **本构模型** | Constitutive Model | 描述某种具体材料“受到多大应力就会产生多大应变”的底层物理规律方程 | [03 基础概念速览](03-basic-concepts.md)、[08 脉络五：可变形体仿真与 Sim-to-Real](08-track-05-deformable-simulation.md) |
| **可辨识性与可观性** | Identifiability & Observability | 仅凭现有传感器读数（单帧力 vs 力–位移历史），理论上能不能唯一反推出未知刚度、接触点与真实弯曲状态 | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md)、B-第 7 章 |

---

### 二、机器人控制与物理仿真

| 中文术语 | 英文原名 | 一句话解释 | 讲解所在章节 |
| --- | --- | --- | --- |
| **闭环控制与开环执行** | Closed-Loop Control vs. Open-Loop Execution | **闭环**是在运行中实时边看边感力、随时纠偏的反馈回路（非“联网”）；**开环**是一口气闷头执行预设动作序列、中途不看新反馈（如一次播完 50 步动作块） | [00 一页读懂](00-one-page-overview.md)、[03 基础概念速览](03-basic-concepts.md)、B-第 8 章 |
| **富接触操作** | Contact-Rich Manipulation | 机器人与物体/环境持续发生推压、滑动、卡合、插拔等复杂物理接触的操作任务总称（如插接、擦拭、削皮、薄板装卡槽） | [05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、C-`ForceVLA` / `TA-VLA` 精读 |
| **位置控制** | Position Control | 强迫机械臂末端严格追踪目标坐标、不管阻力多大都不主动让步的刚性控制模式 | [03 基础概念速览](03-basic-concepts.md)、[10 脉络七：学习与柔顺控制结合](10-track-07-compliance-control-learning.md) |
| **柔顺控制** | Compliance Control | 通过算法给机械臂装上虚拟弹簧和减震器（阻尼），遇卡槽边缘倒角时顺势让位防过载的控制总称 | [03 基础概念速览](03-basic-concepts.md)、[10 脉络七：学习与柔顺控制结合](10-track-07-compliance-control-learning.md)、B-第 3 章 |
| **阻抗控制** | Impedance Control | “测位置与速度偏差 → 算电机该出多大力”的柔顺控制：$F = K(x_d - x) + D(\dot{x}_d - \dot{x})$ | [03 基础概念速览](03-basic-concepts.md)、[10 脉络七：学习与柔顺控制结合](10-track-07-compliance-control-learning.md)、B-第 3 章 |
| **导纳控制** | Admittance Control | 与阻抗相反：“测外部力传感器读数 → 算目标位置该让开多少”交给底层位置环执行的柔顺控制 | [03 基础概念速览](03-basic-concepts.md)、[10 脉络七：学习与柔顺控制结合](10-track-07-compliance-control-learning.md)、B-第 3 章 |
| **阻尼与机械倒角** | Damping ($D$) & Mechanical Chamfer | 阻尼像汽车减震器一样消耗动能防抖动；机械倒角是卡槽入口故意削出的引导斜坡面（**区别于 3D 视觉的“倒角距离 CD”**） | [03 基础概念速览](03-basic-concepts.md)、B-第 3 章 |
| **变阻抗 / 变柔顺控制** | Variable Impedance / Compliance Control (VIC) | 随接触阶段和空间方向实时切换机械臂软硬度（如卡扣扣合瞬间骤降轴向刚度防过冲） | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、[10 脉络七：学习与柔顺控制结合](10-track-07-compliance-control-learning.md) |
| **混合力–位控制** | Hybrid Force-Position Control | 不同方向分工控制：顶住卡槽壁或底面的方向专门控接触力大小，能自由滑动的方向专门控位置 | [03 基础概念速览](03-basic-concepts.md)、[05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、[10 脉络七：学习与柔顺控制结合](10-track-07-compliance-control-learning.md) |
| **双柔顺串联耦合** | Dual-Compliance Series Coupling | 机械臂虚拟弹簧 $K_r$ 与薄板自身弹性 $K_p$ 首尾串联，总刚度满足 $1/K = 1/K_r + 1/K_p$，两头同时储能易失稳 | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[10 脉络七：学习与柔顺控制结合](10-track-07-compliance-control-learning.md)、B-第 3 章 |
| **有限元方法与形函数** | Finite Element Method (FEM) & Shape Function | 把连续薄板切成有限个小网格单元（每个单元内部用多项式形函数连续插值弯形）拼出方程 $Ku=F$ 算全场形变真值 | [03 基础概念速览](03-basic-concepts.md)、[08 脉络五：可变形体仿真与 Sim-to-Real](08-track-05-deformable-simulation.md)、B-第 6 章 |
| **SOFA** | Simulation Open Framework Architecture | 源自法国 Inria 的开源实时 FEM 框架，用力学、碰撞与视觉三模型映射，精准但缺 GPU 批量并发与逼真渲染 | [03 基础概念速览](03-basic-concepts.md)、[08 脉络五：可变形体仿真与 Sim-to-Real](08-track-05-deformable-simulation.md) |
| **位置动力学** | Position-Based Dynamics (PBD / XPBD) | 直接挪动粒子位置满足几何约束的快速动画/布料仿真法，难以精确输出真实接触反力 | [06 脉络三：可变形与弱刚性构件装配](06-track-03-deformable-assembly.md)、[08 脉络五：可变形体仿真与 Sim-to-Real](08-track-05-deformable-simulation.md) |
| **非线性互补问题求解器** | Nonlinear Complementarity Problem (NCP) | 严格保证接触无穿透与真实摩擦一致性的高精度接触求解数学方法（如 `FLASH`） | [08 脉络五：可变形体仿真与 Sim-to-Real](08-track-05-deformable-simulation.md) |
| **接触伪影** | Contact Artifacts | 仿真器因碰撞阈值或步长失配造成的非物理误穿透、异常弹飞或假反力（如 `SimuGuard` 揭露的 PhysX 薄壁漏洞） | [08 脉络五：可变形体仿真与 Sim-to-Real](08-track-05-deformable-simulation.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md) |
| **仿真到真机迁移** | Sim-to-Real Transfer | 将仿真训练的感知器或策略部署到真实物理机器人上，克服画面与力学差异的过程 | [07 脉络四：形变状态估计与形状感知](07-track-04-deformation-estimation.md)、[08 脉络五：可变形体仿真与 Sim-to-Real](08-track-05-deformable-simulation.md) |

---

### 三、机器人学习、VLA 与多模态融合

| 中文术语 | 英文原名 | 一句话解释 | 讲解所在章节 |
| --- | --- | --- | --- |
| **遥操作与双边遥操作** | Teleoperation & Bilateral Teleoperation | 人用手柄/主臂远程控制机械臂录示范；“双边”指从臂碰到的真实反力会实时传回人手上形成力反馈 | [03 基础概念速览](03-basic-concepts.md)、[05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、[10 脉络七：学习与柔顺控制结合](10-track-07-compliance-control-learning.md) |
| **模仿学习 / 行为克隆** | Imitation Learning (IL) / Behavior Cloning (BC) | 采集人类示教的“传感器观测→专家动作”数据，让神经网络监督模仿该映射的范式 | [03 基础概念速览](03-basic-concepts.md)、B-第 8 章 |
| **端到端** | End-to-End | 不人为拆分中间模块，让一个神经网络直接从原始传感器输入一路算出最终动作输出 | [09 脉络六：策略中的显式物理中间表征](09-track-06-intermediate-representations.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md) |
| **复合误差 / 分布偏移** | Compounding Error / Covariate Shift | 单步模仿中微小误差滚雪球，把机械臂带到示教集里从未见过的撞偏状态导致失控 | [03 基础概念速览](03-basic-concepts.md)、B-第 8 章 |
| **动作块** | Action Chunking | 策略一次预测未来连续 $H$ 步（如 50 步）平滑轨迹缓解跑偏，但中途突发撞槽时来不及立刻刹车 | [03 基础概念速览](03-basic-concepts.md)、[04 脉络一：VLA 与通用机器人策略底座](04-track-01-vla-foundations.md)、B-第 8 章 |
| **扩散策略与多峰动作分布** | Diffusion Policy & Multimodal Action Distribution | 从随机噪声分步去噪生成动作，善解“向左绕和向右绕都行”的多峰示范分布（区别于多传感器融合） | [03 基础概念速览](03-basic-concepts.md)、[04 脉络一：VLA 与通用机器人策略底座](04-track-01-vla-foundations.md)、B-第 9 章 |
| **流匹配** | Flow Matching | 从一团高斯随机噪声出发，沿着指向目标动作的直线速度场分几步擦改（去噪）快速生成连续动作块（SmolVLA、$\pi_0$ 采用） | [03 基础概念速览](03-basic-concepts.md)、[04 脉络一：VLA 与通用机器人策略底座](04-track-01-vla-foundations.md)、B-第 9 章 |
| **视觉–语言模型与世界模型** | VLM & World Model | VLM 是在海量图文上预训练的看图读字大模型；世界模型是能根据动作推演未来画面或状态演变的生成大模型 | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[03 基础概念速览](03-basic-concepts.md)、[04 脉络一：VLA 与通用机器人策略底座](04-track-01-vla-foundations.md) |
| **视觉–语言–动作模型** | Vision-Language-Action Model (VLA) | 在预训练 VLM 上接入动作生成头，端到端根据画面、文字指令与状态输出机器人动作的大模型策略 | [00 一页读懂](00-one-page-overview.md)、[03 基础概念速览](03-basic-concepts.md)、[04 脉络一：VLA 与通用机器人策略底座](04-track-01-vla-foundations.md) |
| **多层感知机** | Multilayer Perceptron (MLP) | 最基础的全连接前馈神经网络（由多层“线性矩阵乘法 + 非线性激活函数”串联构成），常用于把低维力/状态向量映射到高维特征空间 | B-第 9–11 章、C-`ForceVLA` / `TA-VLA` 精读 |
| **超网络与自解码器** | HyperNetwork & Auto-Decoder | 超网络是用一个小网络根据条件向量直接输出另一个主网络的全部权重；自解码器不设编码器，训练时把物体隐向量当变量一起学，测试时靠梯度下降反推 | C-`VIRDO` / `VIRDO++` 精读 |
| **粒子滤波与重采样** | Particle Filtering & Resampling | 贝叶斯状态估计方法：同时维护一群猜测候选（粒子），每步用新观测打分权重，按得分优胜劣汰复制高分粒子（重采样）以在线追踪隐藏状态 | C-`VIRDO++` 精读 |
| **词元与交叉注意力** | Token & Cross-Attention | Token 是 Transformer 处理的标准化向量切片；交叉注意力让动作模块按需查阅画面与语言特征 | [03 基础概念速览](03-basic-concepts.md)、[04 脉络一：VLA 与通用机器人策略底座](04-track-01-vla-foundations.md)、B-第 10 章 |
| **编码器 / 解码器 / 动作专家** | Encoder / Decoder / Action Expert | 编码器负责把图像文字转成理解特征，解码器（如 SmolVLA 里的独立 Flow Matching 动作专家）负责生成连续动作 | [04 脉络一：VLA 与通用机器人策略底座](04-track-01-vla-foundations.md)、[05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md) |
| **冻结与解冻微调** | Frozen vs. Unfrozen Fine-Tuning | 微调时把视觉或 VLM 主干权重锁死不动叫“冻结”，放开一起更新叫“解冻”（SmolVLA 解冻视觉可防噪声坍塌） | [03 基础概念速览](03-basic-concepts.md)、[04 脉络一：VLA 与通用机器人策略底座](04-track-01-vla-foundations.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md) |
| **FiLM 仿射调制** | Feature-wise Linear Modulation (FiLM) | 用力特征算出缩放系数 $\gamma$ 和平移 $\beta$，按 $h' = \gamma \odot h + \beta$ 强力调制隐藏特征，防力信号被视觉淹没 | [05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、B-第 11 章 |
| **混合专家模型** | Mixture of Experts (MoE) | 由路由器按当前是否接触或受力状态，动态把任务分派给不同子专家网络处理的稀疏架构（如 `ForceVLA`） | [05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md)、B-第 11 章 |
| **模态坍缩 / 视觉压制** | Modality Collapse / Visual Dominance | 训练时高维图像信号霸占梯度更新，导致策略默默学会“只看图、无视力传感器”的常见失败现象 | [05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、[10 脉络七：学习与柔顺控制结合](10-track-07-compliance-control-learning.md) |
| **显式形变表征** | Explicit Deformation Representation ($z_t$) | 让模型在中间显式算出并携带“铝板弯了多少、弯曲模态或安全裕度”等物理量，而非黑箱隐层 | [00 一页读懂](00-one-page-overview.md)、[07 脉络四：形变状态估计与形状感知](07-track-04-deformation-estimation.md)、[09 脉络六：策略中的显式物理中间表征](09-track-06-intermediate-representations.md) |
| **代理监督 / 代理损失** | Proxy Supervision / Auxiliary Loss | 在主动作损失之外附加一个辅助预测目标（如预测形变或未来力矩），须防止预测变准但控制没变好的脱节 | [09 脉络六：策略中的显式物理中间表征](09-track-06-intermediate-representations.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md) |
| **神经隐式场 / 有符号距离场** | Neural Implicit Field / Signed Distance Field (SDF) | 用神经网络连续函数表示任意三维点到物体表面的距离及变形位移（如 `VIRDO` / `VIRDO++` / `NDCF`） | [07 脉络四：形变状态估计与形状感知](07-track-04-deformation-estimation.md) |
| **特权信息蒸馏** | Privileged Teacher–Student Distillation | 训练期用仿真才有的精确真值（刚度/形变）教教师，部署期让学生仅靠传感器历史在线推断（如 `RMA`） | [09 脉络六：策略中的显式物理中间表征](09-track-06-intermediate-representations.md) |
| **残差强化学习** | Residual Reinforcement Learning | 锁死预训练基础 VLA 不动，在外面挂一个极轻量 RL 网络专门输出接触阶段的高频动作微调补丁 | [05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、[10 脉络七：学习与柔顺控制结合](10-track-07-compliance-control-learning.md) |

---

### 四、评测指标、因果消融与顶会常识

| 中文术语 | 英文原名 | 一句话解释 | 讲解所在章节 |
| --- | --- | --- | --- |
| **CoRL / RSS / ICRA** | Robot Learning & Robotics Top Venues | 机器人学习（CoRL）、机器人科学与系统（RSS）及 IEEE 机器人与自动化顶会（ICRA），本项目核心目标期刊/会议 | [12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md)、[16 投稿时间线](16-submission-timeline.md) |
| **NIST ATB** | NIST Assembly Task Boards | 美国国家标准与技术研究院发布的全球公认工业小零件机器人装配标准化实体测试板 | [10 脉络七：学习与柔顺控制结合](10-track-07-compliance-control-learning.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md) |
| **真值** | Ground Truth | 评测模型猜得准不准时用作“标准答案”的真实物理测量值（仿真由 FEM 直接给出，真机靠动捕/ArUco 测得） | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[03 基础概念速览](03-basic-concepts.md) |
| **决定系数 $R^2$** | Coefficient of Determination ($R^2$) | 衡量回归预测好坏的指标：1 为完美预测，0 相当于闭眼全猜平均值，小于 0 代表比直接猜平均值还差 | [02 场景：弱刚性构件装配为什么难](02-why-weakly-rigid-assembly-is-hard.md)、[04 脉络一：VLA 与通用机器人策略底座](04-track-01-vla-foundations.md) |
| **基线与消融实验** | Baseline & Ablation Study | 基线是用来当横向参照尺子的代表性已有方法；消融是拆掉或替换自家系统的单个组件检验它到底有没有用 | [12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md)、B-第 12 章 |
| **倒角距离** | Chamfer Distance (CD) | 3D 视觉中衡量两团点云有多贴合的几何误差指标：对第一团每个点找第二团最近点算平方距离求平均，再反向算一遍相加（数值越小越准；**区别于机械卡槽倒角**） | [06 脉络三：可变形与弱刚性构件装配](06-track-03-deformable-assembly.md)、C-`VIRDO++` / `NDCF` 精读 |
| **零样本 / 少样本泛化** | Zero-Shot / Few-Shot Generalization | **零样本**指不重新微调网络参数就直接泛化到全新物体或环境；**少样本**指仅补充几条新示范微调即能适应新工况 | [04 脉络一：VLA 与通用机器人策略底座](04-track-01-vla-foundations.md)、C-`VIRDO++` 精读 |
| **分布外泛化** | Out-of-Distribution (OOD) Generalization | 模型在训练时从未见过的新厚度、新刚度、新零件或遮挡干扰条件下依然保持高成功率的能力 | [04 脉络一：VLA 与通用机器人策略底座](04-track-01-vla-foundations.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md) |
| **形变安全成功率** | Deformation-Safe Success Rate | 不仅要求零件装到位，还要求全过程最大挠度、接触力与残余应变都不超安全红线的严格指标（呼应 `ManiPhysicsBench`） | [06 脉络三：可变形与弱刚性构件装配](06-track-03-deformable-assembly.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md)、B-第 12 章 |
| **历史长度捷径** | Length Shortcut | 策略不读力波形本身，而是偷看变长力历史序列的长度来猜“任务做到第几步了”的作弊捷径（`FM-VLA` 揭露） | [05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md) |
| **推理期关断测试** | Inference-Time `force-off` / `tactile-off` Probe | 训好模型后在测试时强制拔掉/置零力输入，若成功率不降就说明模型其实根本没用力（`TacInno` 提出） | [05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、[09 脉络六：策略中的显式物理中间表征](09-track-06-intermediate-representations.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md) |
| **反事实力探针** | Counterfactual Force Probe | 测试时人为连续调大输入力读数，检验策略输出动作是否出现单调增强的刹车或退让（`FiLM-VLA` 提出） | [05 脉络二：力觉与触觉增强 VLA 及模仿学习](05-track-02-force-tactile-policies.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md) |
| **真值替换与上界 Oracle** | Ground-Truth Substitution & Oracle Upper Bound | 测试时把模型猜的中间物理量 $\hat{z}_t$ 换成真实答案（开上帝视角 Oracle 测理论天花板），精准定位误差来源（`MetricBridge`） | [09 脉络六：策略中的显式物理中间表征](09-track-06-intermediate-representations.md)、[12 审稿人会怎么看 v0](12-reviewer-perspective-on-v0.md)、B-第 12 章 |

---

## 三句话小结
1. 术语表统一规范了本项目跨越机械工程、连续体力学、机器人控制、大模型 VLA 与实验评测的 84 个核心术语，全部配白话解释。
2. 特别区分了四处极易混淆的跨学科重名词：“模态”（AI 传感通道 vs 力学弯曲振型）、“Oracle”（理论真值天花板）、“倒角”（卡槽斜坡面 vs 3D 倒角距离 CD）与“本体”（内部传感本体状态 vs 跨机型硬件本体）。
3. 后续第 2–4 批推导章节与核心论文中英对照将严格沿用本表译名，确保团队沟通零歧义。

## 读完应该能回答的两个问题
1. “阻抗控制”和“导纳控制”在输入输出方向上有什么核心区别？
2. “推理期 `force-off` 测试”“反事实力探针”和“真值替换 Oracle”分别用来验证策略的什么性质？
