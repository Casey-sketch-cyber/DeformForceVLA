# 06 脉络三：可变形与弱刚性构件装配

**一句话结论：这个领域长期分裂成“互不说话的两个世界”——机器人学习界大多在折衣服、拉绳索，航空与制造顶刊界做了三十年薄壁装配变形与残余应力分析却几乎不用 VLA，两条线之间的断层正是我们的真实切入点。**

### 1. 这条脉络在解决什么问题？
这条脉络（共核验 **30 篇**文献，其中包含 **14 篇**航空/先进制造顶刊论文，详见 `literature/03-deformable-assembly.md`）回答两个问题：**第一，机器人学习界对会变形的物体（DOM，Deformable Object Manipulation）做到哪一步了？第二，航空和汽车工业面对真正会弯曲、有装配公差与残余应力约束的薄板、梁、舱门时，痛点和现行方法是什么？**

### 2. 两条平行演进的时间线
- **分支 A：机器人学习界的 DOM 主线（偏布料/绳索，2025–2026 刚触及薄壳与局部柔性件）**
  - 早期里程碑：[She et al. Tactile Cable](18-literature-database.md)（2021）[原文](https://doi.org/10.1177/02783649211027233) [代码](http://gelsight.csail.mit.edu/cable/)（用 GelSight 触觉实时捋线插耳机）与综述 [Yin et al. DOM Survey](18-literature-database.md)（2021）[原文](https://doi.org/10.1126/scirobotics.abd8803)、[Challenges and Outlook in DOM](18-literature-database.md)（2022）[原文](https://doi.org/10.1109/mra.2022.3147415)；[DeformerNet](18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2305.04449) 做 3D 弹性体纯点云视觉伺服。
  - 2025–2026 跃迁：接触驱动布料基准 [FabricBench](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.31577) [代码](https://fabricbench.github.io/)（Newton+Style3D，10k 资产）与特权纹理数据生成 [ClothDojo](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.01190) 出现；面向弹性杆/薄壳/卡扣的先锋工作涌现，包括 [FORM](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.38105) [代码](https://github.com/form-robots/FORM)（2–5 秒线性辨识未知材料刚度并规划弹性杆插入）、[HermiteTwin](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.27282)（双三次 Hermite $C^1$ 壳单元重建薄板孪生）、[Delicate Snap-Fit Dual-Arm](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2511.18153)（弹性卡扣事件触发变阻抗）和 [RL-FFC Insertion](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.13731)（柔性扁平排线亚毫米插装）。
- **分支 B：航空与先进制造顶刊主线（深耕薄壁装配 30 年，但未接入 VLA）**
  - 经典力学奠基：[Liu & Hu MIC Sheet Metal](18-literature-database.md)（1997）[原文](https://doi.org/10.1115/1.2831115)（1997 影响系数法 MIC）→ [Camelio et al. Multi-Station Variation](18-literature-database.md)（2003）[原文](https://doi.org/10.1115/1.1631574)（2003 多工位偏差流）→ [Hu & Camelio Compliant Assembly](18-literature-database.md)（2006）[原文](https://doi.org/10.1016/s0007-8506(07)60357-6)（2006 柔顺装配系统）。
  - 稀疏感知与复材应力：[Manohar et al. PIXI-DUST Shim Gaps](18-literature-database.md)（2018）[原文](https://doi.org/10.1016/j.jmsy.2018.01.011)（2018 波音 54 架飞机数据 RPCA 降阶）→ [Wen et al. Composite Fuselage Virtual Assembly](18-literature-database.md)（2019）[原文](https://doi.org/10.1016/j.jmsy.2019.04.001)（2019 复材机身残余应力分析）→ [Guo et al. Aeronautical Thin-Walled Assembly](18-literature-database.md)（2023）[原文](https://doi.org/10.1016/j.rcim.2022.102473)（2023 可量化可控薄壁装配）。
  - 2024–2026 深度学习代理与薄壁柔顺加工：[Zhang et al. C2AE-Tri Deformation Surrogate](18-literature-database.md)（2024）[原文](https://doi.org/10.1016/j.jmsy.2024.10.009)、[Sun et al. CGAN Gap Surrogate](18-literature-database.md)（2026）[原文](https://doi.org/10.1016/j.jmsy.2025.12.018) 用深度网络替代耗时 FEM 预测间隙；[Xu et al. Dual-Robot Stiffness Matching](18-literature-database.md)（2024）[原文](https://doi.org/10.1016/j.rcim.2024.102726)、[Liu et al. Flexible Fixture Optimization](18-literature-database.md)（2025）[原文](https://doi.org/10.1016/j.rcim.2024.102929)、[Li et al. Thin-Walled Compliance Grinding](18-literature-database.md)（2026）[原文](https://doi.org/10.1016/j.rcim.2025.103147) 解决薄壁刚度耦合与柔性工装优化。

### 3. 核心代表工作与关键发现（事实）

> 📌 **【已核实的事实】** 本脉络最直接影响项目定位的 6 项已核实发现：
> 1. **弹性材料刚度的在线快速辨识**：[FORM](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.38105) [代码](https://github.com/form-robots/FORM) 用弱形式动量守恒把单次交互的位移与接触力化为线性最小二乘方程，将材料辨识从 10–25 分钟压至 **2–5 秒**（弹性参数误差 $\le 3.4\%$），并完成弹性杆插入——证明**力–位移交互历史足以在线反演未知刚度**。
> 2. **薄壳弯曲与精细接触解耦**：[HermiteTwin](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.27282) 指出弹簧-质点模型（如 PhysTwin）无法刻画硬薄板弯曲刚度，用粗双三次 Hermite 壳刻画 Kirchhoff–Love 弯曲，使重仿真 Chamfer 距离优于 PhysTwin（$42.05$ vs $61.89\text{ mm}^2$）。
> 3. **弹性卡扣突跳的柔顺防冲击**：[Delicate Snap-Fit Dual-Arm](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2511.18153) 针对卡扣“储能 → 临界释放过冲”现象，在检测到扣合瞬变时骤降沿插入轴刚度，使眼镜片压入镜框成功率从纯位控 **40%**、定阻抗 **73%** 跃升至 **100%**，峰值冲击力降约 **30%**。
> 4. **纯视觉柔性排线插装的极限**：[RL-FFC Insertion](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.13731) 靠 SAM2 掩码在 PyBullet 训纯视觉 SAC 实现零样本真机插入，但无力觉保护且遇低对比度棕排线成功率跌至 **60%**。
> 5. **薄壁件大变形高度集中在低维子空间**：[Manohar et al. PIXI-DUST Shim Gaps](18-literature-database.md)（2018）[原文](https://doi.org/10.1016/j.jmsy.2018.01.011) 在波音 54 架真实飞机数据上仅用 **3%** 测点即在公差内预测 **99%** 间隙；[Wen et al. Composite Fuselage Virtual Assembly](18-literature-database.md)（2019）[原文](https://doi.org/10.1016/j.jmsy.2019.04.001) 证实强行合拢会锁入致命残余应力。
> 6. **机械臂柔性连杆模态可观性（理论旁证）**：[Flexibility-Aware Manipulation](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.41702) 在 4.5 m 液压柔性臂连杆上用分布式 IMU 证明 2 阶主导弯曲模态即可将末端形变误差从 46.59 mm 降至 14.00 mm（注：该工作测的是机械臂自身连杆而非被夹持工件，仅作模态截断旁证）。

### 4. 留下的空白与和我们的关系
你可以把两条平行线比作“建筑结构工程师很懂大桥受压会怎么变形，但只用离线计算和大型千斤顶；而机器人学习学者训练了身手敏捷的机械手，却大多在叠手帕”。**准确地说**，航空制造界几乎清一色采用“离线 FEM/深度代理 + 激光扫描 + 多点柔性工装/经典柔顺控制”，没有面向非结构化接触偏差的端到端 VLA 策略；而机器人学习界至今**既没有公认的“弱刚性薄板/梁/舱门接触装配”公开基准，也没有把薄板形变与应力安全红线接进 VLA 控制闭环**。这个比方在“知识壁垒不可逾越”上不成立——航空制造界关于“间隙 + 残余应力双指标”和“低维模态降阶”的成熟思想，恰好能直接给我们的任务定义、指标设计和低维形变表征 $z_t$ 提供坚实物理根基。

> 🤝 **【Gemini 与 Claude 双方共识】** Gemini 与 Claude 共识：弱刚性构件装配场景（而不是“给 SmolVLA 加力”）才是本项目最稀缺的锚点；评测指标必须拆成**普通任务成功率（装到位）**与**形变安全成功率（装到位且全程不超挠度/应变/残余应力红线）**。

> ❓ **【未知 / 需实验或待补充回答】** 具体选取哪几种弱刚性构件（如悬臂耳片插槽、薄板贴合曲框消隙、薄壁舱门卡扣合拢）作为最终核心基准，需等待项目所有者补充实际工程场景后再拍板（见 [15 待项目所有者回答的问题](15-questions-for-owner.md)）。

---

## 三句话小结
1. 机器人学习界的可变形操作长期偏向布料与绳索，2025–2026 年才在弹性杆、薄壳孪生与局部卡扣上出现零星突破。
2. 航空与制造顶刊积累了三十年薄壁装配力学与低维模态代理经验，明确指出“消除间隙 + 防止过变形与残余应力”是核心痛点，但尚未涉足 VLA。
3. 跨越这两个社区断层、建立“弱刚性工程结构件接触装配 + 闭环 VLA”正是本项目最真实的差异化阵地。

## 读完应该能回答的两个问题
1. 同样操作会变形的物体，把 1 mm 铝板插进卡槽与折一件 T 恤（如 [FabricBench](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.31577) [代码](https://fabricbench.github.io/)）在物理约束和成功判据上有什么根本区别？
2. [FORM](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.38105) [代码](https://github.com/form-robots/FORM) 和 [Manohar et al. PIXI-DUST Shim Gaps](18-literature-database.md)（2018）[原文](https://doi.org/10.1016/j.jmsy.2018.01.011) 各自为“力–位移历史在线辨识刚度”和“低维形变表征”提供了什么关键依据？
