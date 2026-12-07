# 07 脉络四：形变状态估计与形状感知

**一句话结论：用视觉加腕部六维力估计弹性体三维形变已经由 VIRDO → VIRDO++ → NDCF 跑通，但它们一直停留在“独立感知模块”（且 VIRDO++ 推理慢至 1.4 Hz），至今没有任何工作把这类视力形变表征低延迟地接进 VLA 装配控制闭环。**

### 1. 这条脉络在解决什么问题？
当我们把 1 mm 铝板往卡槽里插时，机械手和卡槽壁经常会挡住铝板下端，而且铝板微弯几毫米在普通 RGB 画面里极难量准。这条脉络（共核验 **14 篇**文献，详见 `literature/04-deformation-estimation.md`）专门研究：**如何融合视觉与力/触觉信号，在局部遮挡甚至完全看不见的情况下，实时算出一块弹性构件的三维弯曲形状与外接触位置？以及该用什么低维数学形式来表达“形变状态 $z_t$”？**

### 2. 里程碑时间线（四阶段演进）
1. **解析力学与嵌入式 FEM（2011–2023）** — [Rucker & Webster Cosserat Rod](18-literature-database.md)（2011）[原文](https://doi.org/10.1109/tro.2011.2160469) 用 Cosserat 连续体杆微分方程精确求解外载下细长弹性杆构型（误差仅杆长 1.7%）；[Multi-tap Resistive FEM](18-literature-database.md)（2023）[原文](https://arxiv.org/abs/2311.14566)（含 SOFA 核心团队）在软体内部预埋多段应变片结合 FEM 同时估出形状（误差 3%）与外力（误差 11%）。
2. **视触觉神经隐式场里程碑（2022–2025）** — 密歇根大学 MMintLab 接连推出 [VIRDO](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2202.00868) [代码](https://github.com/MMintLab/VIRDO)（ICRA 2022，静态仿真）→ [VIRDO++](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2210.03701) [代码](https://www.mmintlab.com/virdopp)（CoRL 2022，去掉已知接触点假设，粒子滤波真机重度遮挡感知）→ [NDCF](18-literature-database.md)（2023）[原文](https://doi.org/10.15607/rss.2023.xix.080) [代码](https://www.mmintlab.com/ndcf/)（RSS 2023，联合估计形变与接触面片并零样本真机迁移）→ [ViTaSCOPE](18-literature-database.md)（2025）[原文](https://doi.org/10.15607/rss.2025.xxi.054)（RSS 2025）；同期 *Science Robotics* 的 [NeuralFeels](18-literature-database.md)（2024）[原文](https://doi.org/10.1126/scirobotics.adl0628)（2024）证明重度遮挡下融合触觉可将跟踪精度提升最高 **94%**。
3. **2025–2026 前馈加速与纯触觉/逆物理数字孪生** — [PhysTwin](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2503.17973) [代码](https://jianghanxiao.github.io/phystwin-web/) 从稀疏视频反演弹簧-质点孪生；[cRVAE Full-Shape Estimation](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.10308) 把全形预测提速 350–1500 倍塞入 100 ms MPC；[SOFA Soft Tissue GNN](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2608.20967) 用 SOFA 标定硅胶梁训练跨刚度 GNN（10 ms 推理）；[Physics-Informed Tactile DLO Shape](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.22990) 在完全无视觉下仅凭双帧触觉以 16.26 Hz 重建全局弹性钢缆；[PhysReader](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.34894) 揭露纯仿真验证会错误排序几何输入模态。

![图 2：视觉与力觉互补的核心场景之一——外观相同但刚度不同时，必须靠力–位移历史斜率才能准确估出真实弯曲挠度（理论理想算例，示意）。](../figures/fig02-thickness-stiffness.svg)

*图 2：视觉与力觉互补的核心场景之一——外观相同但刚度不同时，必须靠力–位移历史斜率才能准确估出真实弯曲挠度（理论理想算例，示意）。*

### 3. 核心发现与“五种低维形变表征”选型对比（事实）

> 📌 **【已核实的事实】** 对本方案最关键的四项前向核查结论（详见 `literature/04` 与 `questions.md` 问题 4）：
> 1. **VIRDO / VIRDO++ 至今未被接入策略学习**：对 `VIRDO`（47 条控制相关前向引文）与 `VIRDO++`（24 条）逐一追踪，**未找到任何一篇将其隐式形变编码接入 VLA 或扩散策略闭环**。关键卡点之一是速度：[VIRDO++](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2210.03701) [代码](https://www.mmintlab.com/virdopp) 在 A6000 上用粒子滤波 + 梯度精修单步耗时 **0.7 s（仅 ~1.4 Hz，Appendix A.2.1）**，根本塞不进 10–50 Hz 高频装配闭环。
> 2. **“用接触力历史估计弹性体形变”尚未被系统消融**：[VIRDO](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2202.00868) [代码](https://github.com/MMintLab/VIRDO) 需单帧力 + 已知接触面片；[VIRDO++](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2210.03701) [代码](https://www.mmintlab.com/virdopp) 用递归粒子滤波隐式利用了历史（降误差 33%），但未单独对比“力历史 vs 单帧力”。
> 3. **视觉与力/触觉在四类工况下严格互补**：① 重度遮挡（`VIRDO++` 15% 尖端遮挡下接触线误差 <8 mm、`NeuralFeels` 提精 94%）；② 亚毫米微应变（`Can Visual World Models See Force?` 证明视觉看不出力）；③ 外观相同但内部刚度不同（`FORM`、`ZeroTouch`）；④ 10–50 ms 毫秒级接触瞬变/屈曲（`Delicate Snap-Fit`）。
> 4. **无闭环标定的形变估计器会有 Sim-to-Real 漂移**：[cRVAE Full-Shape Estimation](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.10308) 真机标定前下垂误差高达 **4.05 cm**；[Single-View RGB-D Force-Deformation](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.15650) 只能每次压完退刀拍点云，对卸载即回弹的纯弹性薄板完全失效。

#### 低维形变表征 $z_t$ 该怎么选？（五类方案对比）

| 表征类型 | 代表工作 | 维度规模 | 优点 | 缺点 | 对 VLA 策略适配度 |
| --- | --- | --- | --- | --- | --- |
| **物理模态坐标 / POD / RPCA** | [Manohar et al. PIXI-DUST Shim Gaps](18-literature-database.md)（2018）[原文](https://doi.org/10.1016/j.jmsy.2018.01.011)、[Flexibility-Aware Manipulation](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.41702) | 极低（2–16 维） | 物理意义透明、正交解耦、易设安全红线与真值替换归因 | 强依赖规则几何与小/中等变形 | **极高**（最契合可解释物理接口） |
| **自编码器 / VAE 隐变量** | [cRVAE Full-Shape Estimation](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.10308)、[Zhang et al. C2AE-Tri Deformation Surrogate](18-literature-database.md)（2024）[原文](https://doi.org/10.1016/j.jmsy.2024.10.009) | 低（16–128 维） | 不限线性假设，前向推理 <1 ms | 黑盒隐空间难设显式应力红线、易漂移 | **高** |
| **神经隐式场隐码（SDF+位移）** | [VIRDO](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2202.00868) [代码](https://github.com/MMintLab/VIRDO)、[VIRDO++](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2210.03701) [代码](https://www.mmintlab.com/virdopp)、[NDCF](18-literature-database.md)（2023）[原文](https://doi.org/10.15607/rss.2023.xix.080) [代码](https://www.mmintlab.com/ndcf/) | 64–256 维 + 解码器 | 无分辨率限制、兼容稀疏点云与跨物体泛化 | 在线优化极慢（0.7 s/步），须改前馈预测 | **中**（改前馈编码后可用） |
| **稀疏控制点 / 网格图 GNN** | [Physics-Informed Tactile DLO Shape](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.22990)、[SOFA Soft Tissue GNN](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2608.20967) | 中高（10–3000 点） | 几何直观，GNN 支持等变跨几何泛化 | 节点多时难直接喂给 VLA | **中高**（稀疏 9–16 点较佳） |
| **双三次 Hermite 壳 / Cosserat** | [HermiteTwin](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.27282)、[Rucker & Webster Cosserat Rod](18-literature-database.md)（2011）[原文](https://doi.org/10.1109/tro.2011.2160469) | 中（数十至数千自由度） | $C^1$ 曲率连续，精确刻画弯曲刚度 | 导数自由度标定复杂 | **中**（更适合做仿真真值底座） |

### 4. 留下的空白与和我们的关系
你可以把 `VIRDO++` 想成“一位视力手艺都极佳、但每看一眼都要拿笔在草稿纸上算 0.7 秒的力学测量员”，他把铝板弯了多少量得清清楚楚，却从来没有真正伸手去扶着铝板把它插进卡槽。**准确地说**，从独立感知（1.4 Hz 粒子滤波）走向高频闭环控制（20–50 Hz 前馈形变编码 + VLA 柔顺装配）之间存在一道巨大的系统与算法断层；上述“测量员”比方在**输出形式**上略有简化——现代前馈网络（如 `cRVAE`、`SOFA Soft Tissue GNN`）已证明只要放弃在线迭代优化、改为端到端前馈推断，形变估计速度完全可以压到 10 ms 以内，剩下的关键挑战是如何把它与未知刚度辨识和下游柔顺动作真正因果打通。

> 🧭 **【Claude 的判断】** Claude 的判断（引自 `docs/REVIEW-01-claude.md`）：相比原方案 v0 设想的“高维逐节点形变场”，把 $z_t$ 设计成低维可解释的**物理模态坐标 + 刚度估计 + 剩余应变裕度**（即结合脉络四的模态降阶与脉络六的物理接口），更容易压缩维度、接入 VLA 并做真值替换归因实验。

---

## 三句话小结
1. 视力融合形变估计已由 `VIRDO` → `VIRDO++` → `NDCF` 证明在重度遮挡和零样本真机迁移上切实可行，但一直停留在独立感知，未闭环接入 VLA。
2. 视觉与力/触觉在遮挡、微应变、外观相同但刚度未知、毫秒级接触瞬变四类工况下严格互补，纯视觉退刀观测对弹性薄板失效。
3. 将形变表征 $z_t$ 设计为前馈低维物理模态/应变裕度（而非 0.7 s 粒子滤波或千级逐节点预测），是兼顾 20–50 Hz 控制实时性与安全约束的关键。

## 读完应该能回答的两个问题
1. 为什么 [VIRDO++](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2210.03701) [代码](https://www.mmintlab.com/virdopp) 已经能用局部点云和腕部 6D 力在重度遮挡下估出弹性锅铲形变，却依然不能直接塞进 20–50 Hz 的装配策略闭环？
2. 在上述五种低维形变表征中，为什么“物理模态坐标”和“稀疏控制点”比“千级 FEM 逐节点坐标”更适合作为 VLA 的中间状态输入？
