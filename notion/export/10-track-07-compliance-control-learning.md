# 10 脉络七：学习与柔顺控制结合

**一句话结论：2026 年整个接触操作学习社区已经形成压倒性共识——光在输入端喂力信号、输出端却依然发裸位置指令，在紧公差接触任务中几乎必败；但现有所有“学习 + 变柔顺控制”工作仍默认刚体工件，尚未把机械臂柔顺 $K_r$ 与薄板自身刚度 $K_p$ 耦合求解。**

### 1. 这条脉络在解决什么问题？
这条脉络（共核验 **12 篇**核心文献，并与脉络二的变柔顺 VLA 交叉对照，详见 `literature/07-learning-compliance-control.md`）专门研究：**策略网络的“动作输出端”到底应该输出什么物理量（纯位置？纯力旋量？还是位置 + 方向刚度/虚拟平衡点），以及高层慢速学习策略（10–20 Hz）如何与底层高速阻抗/导纳控制器（100–1000 Hz）和平共处？**

### 2. 里程碑时间线
1. **动作空间奠基（2019–2020）** — [VICES](18-literature-database.md)（2019）[原文](https://arxiv.org/abs/1906.08880)（IROS 2019）与 [Bogdanovic VIC](18-literature-database.md)（2020）[原文](https://doi.org/10.1109/lra.2020.3011379)（RA-L 2020）系统对比位置、速度、力矩与变阻抗动作空间，奠定“接触敏感学习应输出末端变阻抗参数”的共识；[NIST ATB](18-literature-database.md)（2020）[原文](https://doi.org/10.1109/lra.2020.2965869)（2020）发布全球公认的工业装配实体基准板。
2. **仿真迁移与真机在线 RL 工程支柱（2022–2024）** — [Factory](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2205.03532)（RSS 2022）→ [IndustReal](18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2305.17110)（RSS 2023）打通刚体工业紧公差装配的纯仿真到真机零样本迁移（底层靠任务空间阻抗 TSI）；[SERL](18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2401.16013)（ICRA 2024）→ [HIL-SERL](18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2410.21845)（2024）证明优良底层柔顺控制 + 1–2.5 小时真机人在回路 RL 即可将精密接触任务拉至近 100%。
3. **2025–2026 与 VLA 全面合流：输出端全面走向主动柔顺** — [Wrench-ACT](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.37552)、[LeCo](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.31439) [代码](https://rtnow.github.io/leco/)、[Impedance Cloning](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.30842)、[Compliance for Free](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.19976) [代码](https://icra2027.github.io/free-compliance/)、[Residual Compliant Policy](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.14035) 连同脉络二的 [ForceVLA2](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)（CVPR 2026）、[CompVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.23614) [代码](https://compvla.github.io)（CoRL 2026）、[CC-VLA / CR-VLA-Force](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.05832)（RA-L 2026），全面把力/柔顺推进到动作输出端。

![图 3：当 1 mm 铝板错位碰上卡槽倒角时，裸位姿输出会硬顶压屈，而柔顺控制能沿横向低刚度顺势滑入（示意，非真实数据）。](../figures/fig03-position-vs-compliance.svg)

*图 3：当 1 mm 铝板错位碰上卡槽倒角时，裸位姿输出会硬顶压屈，而柔顺控制能沿横向低刚度顺势滑入（示意，非真实数据）。*

### 3. 最颠覆直觉的 5 项实证结论（事实）

> 📌 **【已核实的事实】** 原方案 v0 把动作空间设成裸笛卡尔位姿 $a_t \in \mathbb{R}^7$，脉络七以下 5 项硬数据直接暴露了这一设计的致命脆弱性：
> 1. **紧公差插装中裸位姿几乎全军覆没**：[Wrench-ACT](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.37552) 在 50 次真机高难轴孔插装 2×2 交叉消融（Table II）中，**位姿动作成功率仅 2%–6%**，而双边遥操作 + 直接 6D 力旋量动作高达 **74%**！
> 2. **输出升级为混合力位，成功率直接翻倍**：[ForceVLA2](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)（CVPR 2026）把 [ForceVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2505.22159) [代码](https://github.com/ft-robotic/ForceVLA) 的裸位置输出升级为混合力–位控制，5 项任务平均成功率从 **35.0%** 跃升至 **66.0%**（齿轮装配达 70.0%）。
> 3. **随便在位控策略下面垫个固定导纳控制器也不行！**：[LeCo](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.31439) [代码](https://rtnow.github.io/leco/)（2026）揭露了**“策略硬顶 vs 导纳退让”的对抗冲突**——10 Hz 策略没感知到底层 100 Hz 导纳在泄力退让，反而不断加大推进增量硬对抗！加入多速率冲突惩罚后，4 项真实连接器插装达 **94%** 成功率且峰值力矩大降 **64%**。
> 4. **如何零成本拿到变刚度监督标签？**：[Compliance for Free](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.19976) [代码](https://icra2027.github.io/free-compliance/) 从数学上证明普通 VR / SpaceMouse 遥操作无法辨识操作员刚度，改用双边遥操作零成本获得分轴刚度标签，并在冻结 VLA 后注入 1 个力 token + **Force dropout + 随机偏置注入**防止视觉淹没力模态；[Residual Compliant Policy](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.14035) 仅用 **7 条**真机示范 + 导纳残差 RL 实现 40/40 OOD 泛化。
> 5. **工厂薄壳碰撞仿真隐患早有预警**：[Factory](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2205.03532)（Sec. Limitations）早已明确指出 SDF 碰撞在**薄壳网格（thin-shell meshes）**上存在穿透短板。

### 4. 留下的空白与和我们的关系
你可以把刚体柔顺控制想象成“手腕戴着软护腕去插一根硬钢棒”，所有弹性缓冲全靠手腕决定；而把 1 mm 铝板插进卡槽，相当于“戴着软护腕去插一根本身也很软的细竹片”。**准确地说**，现有 `VICES`、`Wrench-ACT`、`LeCo`、`CompVLA`、`ForceVLA2`、`Compliance for Free` 全部默认刚体工件（仅把定位误差转给机械臂刚度 $K_r$ 吸收）；而在弱刚性构件装配中，机械臂柔顺 $K_r$ 与薄板结构刚度 $K_p$ 构成**串联双柔顺耦合系统**（等效刚度 $1/K = 1/K_r + 1/K_p$，B 部分第 3 章将推导）。若仍像 v0 那样只输出裸位姿，撞偏瞬间就会压屈薄板；若只垫固定导纳而不感知薄板形变，又会触发 `LeCo` 揭露的策略-导纳对抗冲突。*(“软护腕+细竹片”比方在多维耦合上作了简化——真实薄板不仅有拉压柔顺，还有弯曲与扭转耦合，需要分方向各向异性刚度控制。)*

> 🤝 **【Gemini 与 Claude 双方共识】** Gemini 与 Claude 共识：无论最终创新点选哪条路线，动作控制层都必须从 v0 的裸笛卡尔位姿 $a_t \in \mathbb{R}^7$ 升级为带柔顺/力控机制的输出（例如目标位姿 + 方向刚度/混合力位，或策略感知的底层柔顺安全层），绝不能在紧公差弱刚性接触任务上硬顶。

---

## 三句话小结
1. 脉络七的大量真机消融证明，紧公差接触装配中只把力作输入、动作端仍发裸位置指令极易卡死或过载（`Wrench-ACT` 2–6% vs 74%，`ForceVLA2` 35% vs 66%）。
2. 即使底面垫固定导纳，慢策略不感知导纳退让也会发生“硬顶对抗”（`LeCo`），且普通 VR 遥操作采不到可辨识刚度标签（`Compliance for Free`）。
3. 现有柔顺学习全部默认刚体工件，将“机械臂变柔顺控制”与“弱刚性构件自身弹性形变约束”耦合求解仍是一块明显空白。

## 读完应该能回答的两个问题
1. 为什么在策略输出下面简单套一个“固定参数导纳控制器”往往解决不了接触过载问题（提示：结合 [LeCo](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.31439) [代码](https://rtnow.github.io/leco/) 的发现）？
2. 为什么操作 1 mm 铝板时的柔顺控制，比 [ForceVLA2](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169) 或 [CompVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.23614) [代码](https://compvla.github.io) 操作刚体插头/齿轮多了一层“串联刚度耦合”的物理难题？
