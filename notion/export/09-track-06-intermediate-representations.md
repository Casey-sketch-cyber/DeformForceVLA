# 09 脉络六：策略中的显式物理中间表征

**一句话结论：在视觉/力历史与动作之间插入显式物理表征 $z_t$ 不是天然好也不是天然坏——TA-VLA、MetricBridge、RMA 提供了强正面证据，而 FORTH 与 TacInno 给出尖锐反例：只有当 $z_t$ 编码“视觉直读不出的隐藏物理状态”并因果驱动控制或安全筛选时，才真正值回造 FEM 真值的代价。**

### 1. 这条脉络在解决什么问题？
这是最直接拷问 `docs/IDEA.md` 核心架构假设的脉络（共核验 **11 篇**核心文献，外加脉络二/五交叉证据，详见已按 PR #1 审查意见修订后的 `literature/06-intermediate-representations.md`）。审稿人一定会问：**“既然已经把 RGB 图像和接触力历史喂给神经网络了，为什么不让它端到端直接输出动作，非要大费周章先建一个‘显式形变表征 $z_t$’并用 FEM 真值去监督它？”**

### 2. 里程碑时间线（三阶段深化）
1. **特权信息 Teacher–Student 蒸馏（2021–2023）** — [RMA](18-literature-database.md)（2021）[原文](https://doi.org/10.15607/rss.2021.xvii.011) [代码](https://ashish-kmr.github.io/rma-legged-robots/)（RSS 2021）在仿真中把未知地形刚度/摩擦压成低维环境隐码 $z_t$，部署时让网络从近期交互历史在线回归 $\hat{z}_t$，实现零微调跨地形自适应；[Visual Dexterity](18-literature-database.md)（2023）[原文](https://doi.org/10.1126/scirobotics.adc9244)（*Science Robotics* 2023）用仿真特权物理教师蒸馏单深度相机灵巧手。
2. **世界模型 / 未来状态预测 VLA（2024–2025）** — [3D-VLA](18-literature-database.md)（2024）[原文](https://arxiv.org/abs/2403.09631) [代码](https://vis-www.cs.umass.edu/3dvla) → [UP-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2501.18867) [代码](https://github.com/CladernyJorn/UP-VLA)（ICML 2025）→ [WorldVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2506.21539) [代码](https://github.com/alibaba-damo-academy/WorldVLA) → [DreamVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2507.04447) → [GeoVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2508.09071)，证明让 VLA 显式预测未来状态、深度或紧凑动态区域能显著补足 VLM 缺失的低层空间物理细节。
3. **显式物理接口 + 推理期护栏 + 因果反思（2026）** — [MetricBridge](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2612.03290) 插入带真实物理单位的状态接口，实现极低微调参数与逐分量真值替换失败归因；[Visual Predicted Force](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.04741) [代码](https://visual-force.github.io/)、[PhysVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2606.13886)、[ZeroTouch](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.21726) 让中间物理预测在推理期直接筛选或修正动作；与此同时，[FORTH](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26744) [代码](https://github.com/Jordanlllll/FORTH)、[TacInno](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26405) [代码](https://tacinno.github.io) 等敲响了“警惕装饰性辅助损失”的警钟。

### 3. 正反双面实证证据一览（已融入 PR #1 审查修订）

> 📌 **【已核实的事实】** 支持引入显式中间物理表征 $z_t$ 的 **5 项硬核正面证据**（何时真有用？）：
> 1. **物理辅助预测与动作深度耦合显著提效（PR #1 修订补入）**：[TA-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962)（CoRL 2025，Sec. 5 & Table 5）在统一动作–力矩扩散中将**预测未来力矩作为辅助输出目标（`+ obj`）**，仅加该辅助目标就把 5 项真机接触任务总成功数从基线 $\pi_0$ 的 **23/100** 推升至 **64/100**；在已有力矩历史输入（`+ obs`，78/100）上叠加该目标后进一步升至 **86/100**。
> 2. **参数极省且支持逐分量因果归因**：[MetricBridge](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2612.03290) 在冻结 4B VLM 后接显式物理量纲状态接口，仅训练 **17M（0.4%）** 参数就在真机把 5 任务成功率从 57.6% 提至 **78.8%**，并允许逐项替换为真值定位失败根源。
> 3. **原始传感 → 显式形变 → 策略 击败 原始传感直接进策略**：[KineSoft](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2503.01078)（脉络五）在 6 项真机软手任务上直接对照证明，先将应变解码成显式 3D 网格形状再喂给扩散策略，全面击败直接吃原始应变的端到端基线；[ZeroTouch](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.21726) 将触觉形变+6D 力作特权监督，把力敏抓取成功率从视觉 SmolVLA 的 10%–35% 拉升至 **80%–95%**；[UP-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2501.18867) [代码](https://github.com/CladernyJorn/UP-VLA) 引入未来状态预测将 CALVIN 完成长度从 **1.44** 暴涨至 **4.08**。
> 4. **跨未见物理参数的在线系统辨识**：[RMA](18-literature-database.md)（2021）[原文](https://doi.org/10.15607/rss.2021.xvii.011) [代码](https://ashish-kmr.github.io/rma-legged-robots/) 证明面对测试期从未见过的刚度或负载，显式低维物理隐码 $z_t$ + 交互历史在线回归 $\hat{z}_t$ 能赋予策略远超纯行为克隆的外推泛化力。
> 5. **推理期主动参与安全筛选与护栏**：[Visual Predicted Force](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.04741) [代码](https://visual-force.github.io/) 用预测接触力在推理期从多个候选动作中择优避开捏扁易拉罐的动作；[PhysVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2606.13886) 用 <1 ms 推理期动力学门控修正违背物理一致的动作。

> 📌 **【已核实的事实】** 反对与警示显式中间表征的 **4 项尖锐反面证据**（何时没用甚至更差？）：
> 1. **代理损失与控制脱节**：[FORTH](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26744) [代码](https://github.com/Jordanlllll/FORTH) 证明在冻结 VLA 上随便叠加代理辅助监督会出现梯度掩蔽——**代理预测误差下降，但真机物理控制毫无改善**。
> 2. **冗余信息会被策略静默忽略**：[TacInno](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26405) [代码](https://tacinno.github.io) 用推理期 `tactile-off` 证明，凡是能由视觉和动作直接推算出来的接触特征，策略干脆不看它；只有监督“视觉+动作无法解释的物理新息”才有效（若改预测全部触觉变化，抓取掉点 **21 pp**）。
> 3. **误差级联与域偏移排序反转**：[PhysReader](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.34894) 揭露仿真最准的显式 3D 深度表征在真机迁移时最差；[cRVAE Full-Shape Estimation](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.10308) 若无真机标定，4.05 cm 形状偏差会直接误导控制器。
> 4. **多辅助目标打架与任务–安全权衡**：[DreamVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2507.04447) 证明多项辅助表征直接共享全注意力会彼此干扰掉点（需块级注意掩码隔离）；[ManiPhysicsBench](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.02802) [代码](https://github.com/sangwu99/ManiPhysicsBench_Arxiv) 发现硬加物体特定安全监督后安全率升但普通任务完成率下降。

![图 8：从 v0 的 D0/D1/D2 升级为顶会级六维因果消融矩阵，其中第 ⑥ 组专门用于检验显式形变表征 z_t 的因果效力与真值替换归因。](../figures/fig08-ablation-matrix.svg)

*图 8：从 v0 的 D0/D1/D2 升级为顶会级六维因果消融矩阵，其中第 ⑥ 组专门用于检验显式形变表征 z_t 的因果效力与真值替换归因。*

### 4. 和我们的关系
你可以把给冻结大模型随便挂一个形变回归辅助头比作“让一个正在考驾照的学员一边开车一边随口背诵轮胎气压公式，考官只看他背对没有，却不检查他踩刹车时用没用这个数字”。**准确地说**，辅助监督本身并非坏事（`TA-VLA` 已经给出强正面证明），关键在于**信息不可替代性**和**因果参与度**——如果把 1 mm 铝板换成外观一致、刚度未知跨 3–5 倍的多块铝板，视觉根本推不出当前刚度与剩余弯曲安全裕度，再让估计出的低维物理状态 $\hat{z}_t$ 显式调制下游柔顺刚度或参与推理期候选动作筛选，并用 `MetricBridge` 式真值替换实验证明“把 $\hat{z}_t$ 换成真值，安全成功率就会大幅上升”，这个比方里“光背不用”的隐患就被彻底堵死了。*(驾照比方在梯度共享方面略有简化——深度神经网络中即使推理期不用辅助头，联合反向传播的表示学习在非冻结主干下仍可能如 TA-VLA 那样改善隐空间表征。)*

> 🤝 **【Gemini 与 Claude 双方共识】** Gemini 与 Claude 共识：不能把 $z_t$ 做成“训完就扔、且视觉本身就能看出来”的装饰性辅助损失；必须证明 $z_t$ 承载了视觉推不出来的隐藏物理状态（如未知刚度与弯曲模态裕度），并通过 `去掉 z_t`、`z_t 换真值上界` 和 `推理期关断力通道` 给出硬因果证据。

---

## 三句话小结
1. 显式物理中间表征已从 `RMA` 特权蒸馏演进到世界模型 VLA，并在 2026 年走向可解释物理量纲接口（`MetricBridge`）与推理期安全护栏（`PhysVLA`）。
2. `TA-VLA`（+obj 把接触任务总成功数从 23/100 升至 64/100）、`KineSoft` 和 `MetricBridge` 证实其巨大价值，但 `FORTH` 与 `TacInno` 也证明“冗余或梯度隔离的辅助头”毫无意义。
3. 本项目要让 $z_t$ 站稳脚跟，必须把它锚定在“视觉不可直读的隐藏刚度/形变裕度”，并设计真值替换与推理期因果验证实验。

## 读完应该能回答的两个问题
1. 为什么 [TA-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962) 加未来力矩辅助预测能大幅提点，而 [FORTH](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26744) [代码](https://github.com/Jordanlllll/FORTH) 和 [TacInno](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26405) [代码](https://tacinno.github.io) 却发现辅助损失可能与真机控制脱节？两者的关键差别在哪里？
2. 如果审稿人质疑“你的显式形变表征 $z_t$ 只是装饰品，端到端吃力历史也一样”，我们可以用哪两组消融实验正面击破质疑？
