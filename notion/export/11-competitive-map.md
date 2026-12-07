# 11 竞争地图

**一句话结论：把 154 篇已核验文献放进“操作对象柔性 × 力与形变利用深度”二维地图后，格局一目了然——左下到中左的“刚体 + 力觉 VLA”已被检索命中超过 95 篇（未逐篇核验）的工作挤成红海，而右上角的“弱刚性工程结构件 × 力历史驱动显式形变 × 柔顺 VLA 闭环”至今仍是 0 篇的真空白。**

![图 7：竞争地图 — 现有代表性工作在“对象从刚体到弱刚性（横轴）”与“力信号及形变表征深度（纵轴）”两维空间的分布、原方案 v0 落点与真实空白区（定性定位示意，非定量实测值）。](../figures/fig07-competitive-map.svg)

*图 7：竞争地图 — 现有代表性工作在“对象从刚体到弱刚性（横轴）”与“力信号及形变表征深度（纵轴）”两维空间的分布、原方案 v0 落点与真实空白区（定性定位示意，非定量实测值）。*

---

### 1. 如何读懂这张竞争地图？

- **横轴（对象从刚体到弱刚性工程结构件）**：
  - **左侧（刚体构件）**：插头、U 盘、齿轮、白板、刚性轴孔——受力基本不变形，定位偏差全靠机械臂自身吸收；
  - **中间（日常软物 / 易碎品 / 布料绳索）**：蓝莓、鸡蛋、软纸杯、面团、T 恤、线缆——要么弯曲刚度极低（布料），要么只要求“别捏扁”（易碎品），没有工程结构件的弯曲刚度耦合与装配间隙/残余应力公差；
  - **右侧（弱刚性工程结构件）**：1 mm 铝板、弹簧钢片、柔性梁、航空薄壁蒙皮与舱门——具有不可忽略的弯曲刚度，受力产生全局弹性挠曲，既要精准插装/贴合消隙，又严禁屈曲或锁入过大残余应力。
- **纵轴（力信号与显式形变利用深度）**：
  - **底层（无力觉）**：纯 RGB/点云 + 语言 + 本体状态；
  - **第二层（单帧力/触觉）**：只看当前瞬间反力，无法分辨未知刚度或滑动接触点；
  - **第三层（力/触觉历史）**：引入时序窗口捕获接触演变、加载斜率与非马尔可夫进度；
  - **顶层（力历史 + 显式形变表征）**：从力–位移历史在线反演物体三维形变/弯曲模态/应变裕度，并闭环指导安全控制。

### 2. 地图上的四个关键区域（事实核查，来自 `questions.md` 问题 1）

> 📌 **【已核实的事实】** 严格按四项条件——**(a) 弱刚性工程构件、(b) 力/触觉历史输入、(c) 显式构件形变表征/监督、(d) VLA 或大规模预训练策略**——核查全部 154 篇文献：
> 1. **🔥 左侧红海区（仅满足 b+d，arXiv 检索命中超过 95 篇，未逐篇核验，见检索记录 SL-05/SL-06；已核验代表作）**：[ForceVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2505.22159) [代码](https://github.com/ft-robotic/ForceVLA)、[ForceVLA2](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)、[CompVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.23614) [代码](https://compvla.github.io)、[TA-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962)、[FM-VLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2607.18231)、[CC-VLA / CR-VLA-Force](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.05832)、[CoRA-VTLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.23963) [代码](https://cora-vtla.github.io/)、[FiLM-VLA / How Force Enters Matters](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.36786)、[VT-Bridge](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.22606)、[ForceRFT](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.22840)、[MIM-VLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.08425) 等。在这里卷“给 VLA 加力历史”已毫无新意。
> 2. **⚡ “只缺一项（满足 3/4）”的最接近邻居**：
>    - **缺 (a) 弱刚性构件**：[GuidedVTLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2612.05631) [代码](https://github.com/Shengqi77/GuidedVTLA)、[TacInno](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26405) [代码](https://tacinno.github.io)（有触觉历史 + 传感器局部表征/接触新息 + VLA，但对象是刚体）；
>    - **缺 (c) 构件级显式形变表征**：[FORTH](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26744) [代码](https://github.com/Jordanlllll/FORTH)（弹塑性薄壳防压溃抓持，非装配）、[TaF-VLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2601.20321) [代码](https://peilin-666.github.io/projects/TaF-VLA/)、[RT2C](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.38170) [代码](https://jxyjxyw.github.io/RT2C)（日常软物/薄卡片，无构件整体形变场）；
>    - **缺 (d) VLA 策略闭环**：[VIRDO++](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2210.03701) [代码](https://www.mmintlab.com/virdopp)、[NDCF](18-literature-database.md)（2023）[原文](https://doi.org/10.15607/rss.2023.xix.080) [代码](https://www.mmintlab.com/ndcf/)、[Physics-Informed Tactile DLO Shape](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.22990)（独立形变估计器，无 VLA 策略）、[FORM](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.38105) [代码](https://github.com/form-robots/FORM)（显式物理辨识 + MPM 规划，非 VLA）；
>    - **缺 (b) 力觉历史**：[ClothDojo](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.01190)（纯视觉布料 NOCS 纹理 + VLA）。
> 3. **🏭 右下/右中孤岛（航空制造离线 FEM 与经典控制）**：[Guo et al. Aeronautical Thin-Walled Assembly](18-literature-database.md)（2023）[原文](https://doi.org/10.1016/j.rcim.2022.102473)、[Wen et al. Composite Fuselage Virtual Assembly](18-literature-database.md)（2019）[原文](https://doi.org/10.1016/j.jmsy.2019.04.001)、[Manohar et al. PIXI-DUST Shim Gaps](18-literature-database.md)（2018）[原文](https://doi.org/10.1016/j.jmsy.2018.01.011)、[Li et al. Thin-Walled Compliance Grinding](18-literature-database.md)（2026）[原文](https://doi.org/10.1016/j.rcim.2025.103147)——最懂薄壁力学痛点，但停留在离线仿真/激光扫描/固定工装与经典控制。
> 4. **★ 右上角真实空白区（四项全具备）**：截至 **2026 年 12 月 6 日**，**未找到（0 篇）**。

### 3. 原方案 v0 落在哪？为什么必须往右上角移动？
你可以把竞争地图想象成一张“城市地铁换乘图”：表层标签写着“DeformForceVLA”，看似站在右上角，但如果我们把 v0 的实际技术配置放回地图——定刚度单悬臂梁（单帧力就能算完，用不到力历史）、裸位置输出 $a_t \in \mathbb{R}^7$、纯 SOFA 仿真——它实际落在了中间偏左的尴尬位置，既够不着右侧真实工程弱刚性装配的深度，又被左侧 `ForceVLA2`、`TA-VLA`、`CompVLA` 在控制与架构上全面压制。**准确地说**，只有补齐“未知刚度/遮挡物理不可辨识工况 + 低维可解释形变表征因果参与控制 + 柔顺动作输出 + 真机验证”，项目才能真正站进右上角那块无竞争的空白阵地。*(地铁图比方只说明“相对定位关系”，实际研究维度还包括是否带真机、数据效率与硬件成本，无法全部压缩在两根坐标轴里。)*

> 🤝 **【Gemini 与 Claude 双方共识】** Gemini 与 Claude 共识：空白区域是真实存在的，不是生造的伪需求；但它也是一块高门槛阵地——想占住右上角，不能只靠换个名字，必须在问题设定、表征因果性与柔顺控制三处同时过硬。

---

## 三句话小结
1. 二维竞争地图清晰切开了“2026 已饱和的刚体力觉 VLA 红海”与“右上角仍为 0 篇的弱刚性装配闭环 VLA 真实空白”。
2. 地图上最接近的邻居各自缺了一块关键拼图：`TA-VLA`/`ForceVLA2` 缺弱刚性形变，`VIRDO++`/`FORM` 缺高频 VLA 闭环，航空制造文献缺学习型自主策略。
3. 原方案 v0 若不解决定刚度退化、裸位姿输出与纯仿真问题，实际落点会滑回红海边缘而非真正占领右上角空白。

## 读完应该能回答的两个问题
1. 在“只缺一项（满足 3/4）”的近邻论文中，[VIRDO++](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2210.03701) [代码](https://www.mmintlab.com/virdopp)、[FORTH](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26744) [代码](https://github.com/Jordanlllll/FORTH) 和 [TA-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962) 分别缺了哪一块拼图？
2. 为什么说原方案 v0 在标题上瞄准了右上角空白区，但按原实验配置做下来却会被审稿人拉回红海区比较？
