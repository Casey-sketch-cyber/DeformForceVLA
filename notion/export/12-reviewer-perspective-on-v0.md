# 12 审稿人会怎么看 v0

**一句话结论：按 2026 年 12 月机器人与机器人学习三大顶会（CoRL、RSS、ICRA）的审稿标准，原始方案 v0（[01 我们的初步 idea（v0）](01-initial-idea-v0.md)）存在 4 处致命弱点、5 处重要弱点和 1 处赛道定位隐患——若不重构而直接照原计划开工，大概率会被直接拒稿；但这 10 条质疑恰恰为我们画出了升级成顶会论文的精确路线图。**

> 🧭 **【Gemini 的判断】** Gemini 的判断（依据审稿人视角审计，其中弱点 4 已结合 [14 Gemini 与 Claude 的判断对照](14-gemini-vs-claude.md) 的复核结论修正）：下表逐项拆解 v0 面临的 10 条审稿人炮火。最致命的 4 条是“无真机、任务像压弯测试不像装配、输出裸位姿缺柔顺控制、定刚度单梁让力历史退化为单帧力”。*(注：原方案里的三组实验简称 `D0` = 只看图、`D1` = 看图 + 力历史、`D2` = 看图 + 把力全换成固定训练平均数 $\bar{F}$。)*

---

### 10 条弱点全景一览

| 编号 | 弱点一句话说清 | 严重程度 | 为什么审稿人会这样问（核心文献依据） |
| --- | --- | --- | --- |
| **弱点 1** | **纯 SOFA 仿真、没有真机实验** | **致命** | 近两年顶会力/触觉策略方法论文几乎全员带真机；[PhysReader](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.34894) 证明纯仿真会给不同传感器方案排错名次（仿真里第一的输入上了真机反而垫底），[SimuGuard](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.41857) [代码](https://github.com/ALEXander22568/simuguard) 证明仿真薄壁接触常出现误穿透弹飞伪影。*（好消息：项目所有者已确认有真机，见 [15 待项目所有者回答的问题](15-questions-for-owner.md)）* |
| **弱点 2** | **装配任务定义模糊，停留在“压弯测试”** | **致命** | v0 只写了“加载轨迹→节点形变”，未定义具体配合几何、间隙公差、失败模式与**形变安全成功率**（到位且全程不超挠度/应力红线）。压弯悬臂梁像力学课实验，离 [NIST ATB](18-literature-database.md)（2020）[原文](https://doi.org/10.1109/lra.2020.2965869)（工业标准装配任务板）与 [ForceVLA2](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169) 要求的多阶段接触装配差一个数量级。 |
| **弱点 3** | **动作空间是裸位姿 $a_t \in \mathbb{R}^7$，缺柔顺控制** | **致命** | 2026 社区已共识“只把力作输入、输出仍发硬位置指令必卡死过载”：[Wrench-ACT](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.37552) 位姿动作仅 2%–6% vs 力旋量 74%，[ForceVLA2](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169) 改混合力位成功率翻倍至 66%，[Delicate Snap-Fit Dual-Arm](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2511.18153) 位控仅 40% vs 变阻抗 100%。 |
| **弱点 4** | **定刚度悬臂梁会让“力历史”退化为“单帧力”** | **致命** | 当材料软硬（**杨氏模量** $E$）、截面惯性矩 $I$、长度 $L$ 与加载点全固定且缓慢准静态受力时，$\delta = FL^3/(3EI)$ 让单帧力 $F_t$ 与形变一一对应，根本不需要力历史！且多点接触下仅靠手腕单个 6D F/T 能否唯一反推弯曲（可观性边界）仍须论证（作为理论旁证，[Flexibility-Aware Manipulation](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.41702) 是在**机械臂自身柔性连杆**上贴了多个加速度计芯片 IMU 才凑够模态观测信息，不能直接替手腕单传感器背书）。 |
| **弱点 5** | **显式形变表征 $z_t$ 可能是无因果效力的装饰头** | **重要 → 可升级为致命** | [FORTH](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26744) [代码](https://github.com/Jordanlllll/FORTH) 证明在冻结 VLA 上随便附加中间预测目标（代理监督）会出现“预测误差降了、但真机控制毫无改善”的脱节；[TacInno](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26405) [代码](https://tacinno.github.io) 用测试时直接关掉触觉（`tactile-off`）证明，凡是看图就能推出来的中间特征都会被策略静默忽略。必须证明 $z_t$ 承载视觉看不出的隐藏物理信息并真正因果改变动作（对照正面案例 [TA-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962)、[MetricBridge](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2612.03290)）。 |
| **弱点 6** | **D0 / D1 / D2 实验对照偏弱，因果论证不够硬** | **重要** | 2026 年 `D1 > D0`（有力比无力好）已是常识；`D2` 每次喂的都是同一个不变的死数字（常数均值 $\bar{F}$），神经网络第一层自带的常数偏移项（bias）随手就能把它抵消掉，既没证明“历史强于单帧力”，也防不住模型偷懒靠数序列长度猜进度（[FM-VLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2607.18231) 揭露的**历史长度捷径**）。 |
| **弱点 7** | **对象只有单一简单梁/薄板，场景说服力单薄** | **重要** | 只测一根简单梁无法支撑标题里“薄板、梁、舱门”的叙事，更无法检验在未见过的新厚度/新刚度下的**分布外泛化（OOD）**；同领域工作通常覆盖 3–6 个递进零件族或工况（如 [VIRDO++](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2210.03701) [代码](https://www.mmintlab.com/virdopp)、[FORM](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.38105) [代码](https://github.com/form-robots/FORM)、[ForceVLA2](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)）。 |
| **弱点 8** | **选 SmolVLA-450M 理由不充分，且有默认配方陷阱** | **重要** | “显卡小”不算顶会科学理由；[When Does a Small VLA Pay Off?](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2612.05650) [代码](https://github.com/nellopai/pusht-vla) 证明等算力单一窄域任务下，默认锁死（冻结）视觉的 SmolVLA 一遇画面噪声就崩盘且打不过 [Diffusion Policy](18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2303.04137)；[From 12 to 200 Demonstrations](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.37170) 揭露其真机 47% 回合干脆一动不动。 |
| **弱点 9** | **仿真引擎仅选 SOFA，面临渲染与并发三重阻力** | **重要** | SOFA 在顶会 VLA/IL 论文中零命中；[LapGym / sofa_env](18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2302.09606) [代码](https://github.com/ScheiklP/lap_gym) Sec. 7.1 与 [FLASH](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2604.17513) [代码](https://siyuanluo.com/flash) Table I 均指出其缺 GPU 批量并发、缺 PyTorch 张量接口且原生画面失真，直接喂给预训练 VLM 视觉鸿沟极大。 |
| **弱点 10** | **未区分“方法赛道”与“基准赛道”的真机门槛** | **次要 → 选错赛道即致命** | 投 CoRL/RSS/ICRA 提出新控制算法（方法赛道）时真机是硬门槛；纯仿真论文只有在主打“多任务高并发标准测试平台与物理审计”（基准赛道，如 [Factory](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2205.03532)、[DaXBench](18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2210.13066) [代码](https://github.com/AdaCompNUS/DaXBench)、[ManiPhysicsBench](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.02802) [代码](https://github.com/sangwu99/ManiPhysicsBench_Arxiv)）时才可能过审。 |

---

### 重点图解：最容易被审稿人一刀击穿的三处物理与实验漏洞

#### 1. 弱点 4（可辨识性）：为什么定刚度悬臂梁会让“力历史”失去意义？
你可以把定刚度悬臂梁比作“一把刻度标得清清楚楚、弹簧永远不变的弹簧秤”：只要看一眼指针此刻指在 1 N，马上就知道它拉长了 9.14 mm，根本不用翻看过去两秒钟的拉扯录像。**准确地说**，当一块铝板的材料软硬 $E$、厚度 $h$、长度 $L$ 和受力点全都固定时，单帧瞬时力 $F_t$ 和挠度 $\delta$ 是严格的一一函数关系，加再长的“力历史 $F_{t-k:t}$”理论上都不比单帧力 $F_t$ 多提供新信息！只有当**外观相同但弯曲刚度未知（例如 1 mm 和 2 mm 喷成同色）**或**接触位置沿卡槽滑动切换**时，单帧力才产生一力多解的歧义，必须靠一段力–位移历史斜率 $\Delta F / \Delta x$ 才能在线解耦刚度与形变（见下图）。*(弹簧秤比方在高速动态和摩擦卡滞上不成立——如果撞击速度很快、存在明显摩擦卡滞或来回震颤，即便刚度已知，过去一段力的波动波形依然携带额外信息。)*

![图 2（对应弱点 4）：刚度未知时单帧力 F = 1 N 无法区分 1 mm 与 2 mm 铝板，必须依赖力–位移历史斜率在线辨识（理论理想算例，示意）。](../figures/fig02-thickness-stiffness.svg)

*图 2（对应弱点 4）：刚度未知时单帧力 F = 1 N 无法区分 1 mm 与 2 mm 铝板，必须依赖力–位移历史斜率在线辨识（理论理想算例，示意）。*

#### 2. 弱点 3（动作空间）：为什么把力当输入、输出仍发裸位置还是会压弯薄板？
很多初学者的直觉是：“既然我已经把六维力传感器接进神经网络当输入了，模型看见力太大，自己往回撤一点不就行了吗？”现实中恰恰会在这里翻车：神经网络每秒只输出 10–20 次目标坐标，而且底层的纯位置控制器会死死执行上一个坐标命令；一旦 1 mm 铝板带着哪怕 2 mm 的偏差碰上卡槽边缘，在下一帧大脑反应过来之前，僵硬的机械臂已经把铝板硬顶到弯曲失稳。这就是为什么必须让输出端带上**柔顺控制**（横向低刚度顺势让位、轴向限力轻推），把保护薄板的反应速度交由 100–1000 Hz 底层物理规律瞬间完成（见下图）。

![图 3（对应弱点 3）：错位接触瞬间裸位姿控制硬顶压屈薄板 vs 柔顺控制顺势滑入卡槽（示意，非真实数据）。](../figures/fig03-position-vs-compliance.svg)

*图 3（对应弱点 3）：错位接触瞬间裸位姿控制硬顶压屈薄板 vs 柔顺控制顺势滑入卡槽（示意，非真实数据）。*

#### 3. 弱点 6（实验对照）：如何把 D0 / D1 / D2 升级成“逐个抓作弊”的六维因果消融？
学术评审中，专门拆掉或替换系统里某一个组件来验证它到底有没有用的对照实验叫**消融实验（Ablation Study）**。原方案只有 D0/D1/D2 三组，挡不住审稿人连环追问；升级后的六维矩阵就像“破案”一样逐一堵住漏洞：
- 用 **`D1-single`（只给这一帧的力）** 对照 **`D1-hist`（给完整力历史）**：堵住“单看一帧就够了，历史没用”的质疑；
- 用 **`D2-shuffle`（把历史力按时间随机打乱）**：保留一模一样的力幅值分布却破坏加载斜率，堵住“模型只是多吃了一堆力平均值，并没读懂变化趋势”的质疑；
- 用 **`D2-noise` + 推理期 `force-off`（测试时拔掉力传感器）与反事实探针（人为调大输入力看动作退不退让）**：堵住“模型只是参数变多了或偷看序列长度作弊，真机其实根本没用力”的质疑；
- 用 **去掉 $z_t$ 监督 vs `Oracle`（开“上帝视角”把仿真真实弯曲量直接喂给策略，测理论天花板——注意不是甲骨文数据库！）**：堵住“显式形变表征 $z_t$ 只是装饰品”的质疑，并精准算出失败到底怪“弯没猜准”还是怪“动作没学好”。

![图 8（对应弱点 6）：将原始 D0/D1/D2 升级为六维因果消融矩阵，分别检验视觉解冻、单帧力 vs 历史、时序打乱、噪声/推理期关断与 z_t 真值替换归因。](../figures/fig08-ablation-matrix.svg)

*图 8（对应弱点 6）：将原始 D0/D1/D2 升级为六维因果消融矩阵，分别检验视觉解冻、单帧力 vs 历史、时序打乱、噪声/推理期关断与 z_t 真值替换归因。*

---

> 📌 **【已核实的事实】** 审稿人一定会要求放进主实验表里做横向对比的**必比基线（Baseline，即用于当参照尺子的代表性已有方法）**（每组都在堵审稿人的一张嘴）：
> 1. **回应“为什么非要用 450M 大模型 VLA？”**：纯视觉 [SmolVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2506.01844) [代码](https://github.com/huggingface/lerobot)（分别测锁死视觉 vs 解冻视觉）+ 加力历史的轻量化 [Diffusion Policy](18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2303.04137) / [Reactive Diffusion Policy / RDP](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2503.02881)；
> 2. **回应“比 2025–2026 最强力觉 VLA 到底强在哪？”**：[ForceVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2505.22159) [代码](https://github.com/ft-robotic/ForceVLA)（单帧力 + 混合专家 MoE）、[TA-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962) 风格（力历史压成单个 token 进动作解码器，无形变表征）、[ForceVLA2](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169) / [CompVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.23614) [代码](https://compvla.github.io) / [Adaptive Compliance Policy / ACP](18-literature-database.md)（2024 / 2025）[原文](https://arxiv.org/abs/2410.09309) [代码](https://adaptive-compliance.github.io) 风格（变柔顺输出，无形变表征）；
> 3. **回应“你们的力历史和 $z_t$ 是真的起了因果作用吗？”**：不加 $z_t$ 直接输入到输出的**端到端**对照组 + 上述 `D1-single`、`D2-shuffle`、`D2-noise`、推理期 `force-off`/反事实探针（[TacInno](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26405) [代码](https://tacinno.github.io)、[FiLM-VLA / How Force Enters Matters](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.36786)）以及特权真值替换理论天花板 **Oracle**（[MetricBridge](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2612.03290)）。

---

## 三句话小结
1. 原方案 v0 面临四处致命弱点：缺真机、任务停留在压弯而非装配、动作空间为裸位姿缺少柔顺输出、定刚度梁导致力历史退化为单帧力。
2. 审稿人还会质疑 $z_t$ 是否只是装饰头、D2 死数字对照是否太弱、为何非用 SmolVLA 以及为何只用 SOFA 仿真。
3. 针对这 10 条弱点逐项补齐（未知刚度可辨识设定、柔顺输出、六维“抓作弊”消融与真机闭环），就能把 v0 系统性抬升到顶会门槛。

## 读完应该能回答的两个问题
1. 为什么在定刚度悬臂梁设定下，“接触力历史”相比“单帧当前力”会失去物理必要性？
2. 升级后的六维消融实验里，`D2-shuffle`（打乱时间顺序）、`force-off`（测试期关掉力输入）和 `Oracle`（替换真值上界）各自在堵审稿人的什么质疑？
