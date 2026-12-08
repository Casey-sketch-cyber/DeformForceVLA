# 05 脉络二：力觉与触觉增强 VLA 及模仿学习

**一句话结论：这是本项目最拥挤的直接竞争区——2025 下半年至 2026 年 12 月检索命中超过 95 篇力/触觉 VLA 预印本（未逐篇核验，本脉络精选核验 45 篇代表作含多篇顶会），但几乎全员聚焦刚体插装或易碎品抓持，尚未攻克弱刚性弹性构件的全局形变装配。**

### 1. 这条脉络在解决什么问题？
这条脉络（共核验 **45 篇**核心文献，详见 `literature/02-force-tactile-policies.md`）专门研究：**怎么把腕部六维力（F/T）、关节力矩或光学触觉信号接进 VLA 和模仿学习策略，才能既不被高维视觉淹没，又在接触瞬间跑得足够快、不压坏物体？**

### 2. 里程碑时间线（2024–2026 三代极速演进）
1. **第一代（2024–2025 上半）：打通采数、慢快架构与 VLM 后融合** — [Adaptive Compliance Policy / ACP](18-literature-database.md)（2024 / 2025）[原文](https://arxiv.org/abs/2410.09309) [代码](https://adaptive-compliance.github.io)、[ForceMimic](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2410.07554) [代码](https://forcemimic.github.io)、[DexForce](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2501.10356) [代码](https://clairelc.github.io/dexforce.github.io/) 探索动作端力/柔顺输出；[Reactive Diffusion Policy / RDP](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2503.02881) 提出慢扩散（12 Hz）+ 快触觉修正（24 Hz）；[FACTR](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2502.17432) [代码](https://jasonjzliu.com/factr/) 与 [FuSe](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2501.04693) [代码](https://github.com/kylestach/bigvision-palivla) 揭露策略会“看着图、无视力”；[ForceVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2505.22159) [代码](https://github.com/ft-robotic/ForceVLA)（NeurIPS 2025）率先用 VLM 后 FVLMoE 把单帧 6D 腕力接入 $\pi_0$。
2. **第二代（2025 下半–2026 上半）：全面转向“力历史记忆 + 输出变柔顺”** — [TA-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962)（CoRL 2025）系统剖析力矩历史设计空间；[FM-VLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2607.18231)、[CoRA-VTLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.23963) [代码](https://cora-vtla.github.io/)、[CC-VLA / CR-VLA-Force](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.05832)、[TaF-VLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2601.20321) [代码](https://peilin-666.github.io/projects/TaF-VLA/) 把多步力/触觉历史接进 VLA；[ForceVLA2](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)（CVPR 2026）和 [CompVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.23614) [代码](https://compvla.github.io)（CoRL 2026）把输出端从裸位姿升级为混合力–位控制与变柔顺刚度；[CRAFT](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2602.12532)、[TacVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.12665)、[DEFT-VLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.14854) 用课程与接触门控对抗非接触噪声与视觉压制。
3. **第三代（2026 下半）：SmolVLA 轻量改造扎堆 + 严苛因果审计兴起** — 出现 **4 篇直接改造 SmolVLA 接力/触觉**的公开工作（[HapticVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15257) [代码](https://github.com/huggingface/lerobot)、[VT-Bridge](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.22606)、[ForceRFT](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.22840)、[MIM-VLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.08425)）；同时 [FiLM-VLA / How Force Enters Matters](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.36786)、[FORTH](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26744) [代码](https://github.com/Jordanlllll/FORTH)、[TacInno](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26405) [代码](https://tacinno.github.io) 用反事实探针与推理关断测试无情揭露“假用力的 VLA”。

![图 5：把接触力信号接进 VLA 的四种主流方式（状态拼接、VLM 后单 Token、FiLM 仿射调制、VLM 后稀疏 MoE）位置与机制对比。](../figures/fig05-force-injection-modes.svg)

*图 5：把接触力信号接进 VLA 的四种主流方式（状态拼接、VLM 后单 Token、FiLM 仿射调制、VLM 后稀疏 MoE）位置与机制对比。*

### 3. 最关键的竞争工作与六大负面实证教训（事实）

> 📌 **【已核实的事实】** 如果直接去投 2027 顶会，下面这几组工作会被审稿人摆在最前面和我们逐项对比：
> - **单帧力 + 混合力位/变柔顺标杆**：[ForceVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2505.22159) [代码](https://github.com/ft-robotic/ForceVLA)（NeurIPS 2025，5 任务平均 60.5%，证明 MoE 放在 VLM 前直接跌至 **0%**，放在 VLM 后达 **80%**）及其升级版 [ForceVLA2](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169)（CVPR 2026，加入 Force Prompt、Cross-Scale MoE 与混合力位输出，在更难 5 任务上把成功率从 ForceVLA 的 **35.0%** 翻倍至 **66.0%**）；[CompVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.23614) [代码](https://compvla.github.io)（CoRL 2026，独立 Compliance Expert 输出方向刚度，平均 67.1% 领先 ForceVLA/TA-VLA 12.7 pp）。
> - **力历史进 VLA 的直接先例**：[TA-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962)（CoRL 2025）证明在有限数据下把整段力矩历史用轻量 MLP 压成**单个 token 注入动作解码器（Decoder）**最优，并叠加预测未来力矩作为辅助目标将 5 项接触任务总成功数推至 **86/100**（Table 5）；[FM-VLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2607.18231) 揭露直接输变长力历史会让策略偷看**“历史长度捷径”**猜任务进度，须拼随机长度噪声前缀打断。
> - **SmolVLA 底座直接改造四先例**：[HapticVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15257) [代码](https://github.com/huggingface/lerobot)（训练期触觉对齐蒸馏，3 任务 86.7%）、[VT-Bridge](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.22606)（冻结 SmolVLA 外挂仅 0.98M 残差力适配器，4 任务均值从 11.7% 升至 62.9%）、[ForceRFT](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.22840)（冻结 SmolVLA + 力引导残差 RL）、[MIM-VLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.08425)（夹爪电机电流历史注入 SmolVLA，13 对物体阻力判别从 48.8% 升至 75.0%）。
> - **六条必须避开的负面实证雷区**（详见 `literature/02` 第三节）：① 朴素拼力常掉点（`ForceVLA` 给 $\pi_0$-fast 拼力从 31.0% 跌至 **14.2%**，`RDP` 给 DP 拼触觉削黄瓜从 0.44 跌至 **0.39**）；② 六篇独立工作证实视觉压制引发**模态坍缩**；③ [FiLM-VLA / How Force Enters Matters](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.36786) 证明离线误差相同但真机拼力仍撞破力限，须用 FiLM 赋予因果控制权；④ [TacInno](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26405) [代码](https://tacinno.github.io) 用推理期 `tactile-off` 暴露策略静默忽略冗余触觉；⑤ [FORTH](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26744) [代码](https://github.com/Jordanlllll/FORTH) 暴露冻结主干上代理损失下降≠真机力控落地；⑥ [DexForce](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2501.10356) [代码](https://clairelc.github.io/dexforce.github.io/) 证明 0/1 二值接触信号常不如纯视觉，必须用连续六维力。

### 4. 留下的空白与和我们的关系
你可以把当前脉络二的繁荣想象成“几十家车企都在把 ABS 防抱死和力反馈方向盘卷到极致，但测试场地全都是平整水泥地（刚体），几乎没人在会塌陷弯曲的薄冰或弹性吊桥（弱刚性薄板）上开过车”。**准确地说**，即便部分工作（如 [FORTH](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26744) [代码](https://github.com/Jordanlllll/FORTH) 的薄壳防压溃抓持、[Reactive Diffusion Policy / RDP](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2503.02881) 的夹软纸杯、[Tactile-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2507.09160) 的抓蓝莓、[FACTR](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2502.17432) [代码](https://jasonjzliu.com/factr/) 的擀面团）触及了易碎品或软物，也全都停留在“局部防捏坏”或“塑性揉压”，**没有任何一篇在 VLA 中建模了薄板/梁/舱门在接触装配中的全局弹性弯曲变形场、未知结构刚度辨识与整件形变安全红线**。车企与路面的比方在“技术复用性”上不成立——脉络二已经打磨成熟的 VLM 后单 token 注入、FiLM 调制、反事实探针与变柔顺输出，恰恰是我们可以直接站上去的巨人肩膀，而不是要推倒重来的敌人。

> 🧭 **【Gemini 的判断】** Gemini 的判断：v0 原方案中“把接触力历史接入 SmolVLA 验证比纯视觉 D0 好”的命题已彻底失去新意；我们必须把增量锚定在脉络二尚未触及的物理工况——用**力–位移历史**解决**弱刚性构件未知刚度/遮挡下的显式形变感知与形变安全柔顺装配**，同时直接复用 `TA-VLA` / `FiLM-VLA` / `TacInno` 的注入与因果检验最佳实践。

> ❓ **【未知 / 需实验或待补充回答】** 在弱刚性薄板装配中，“VLM 后单 token + FiLM 调制”与“冻结 SmolVLA + 高频残差力适配器（类似 VT-Bridge/RT2C）”哪一种更能兼顾 20–50 Hz 形变防屈曲响应与多任务泛化？需在确定场景后通过受控实验验证。

---

## 三句话小结
1. 脉络二在 2025 下半年至 2026 年检索命中超过 95 篇力/触觉 VLA 工作（本脉络核验 45 篇代表作），覆盖了力历史编码、混合力位输出、变柔顺刚度及 4 篇 SmolVLA 直接改造。
2. 文献总结出六条硬教训：不要在 VLM 前粗暴拼力、要防视觉压制和历史长度捷径、必须用推理期关断或反事实探针验明策略真的在用力。
3. 整条红海赛道的共同盲区在于默认刚体或局部防捏扁，几乎没人把力历史 VLA 推进到弱刚性结构构件的全局形变感知与约束装配。

## 读完应该能回答的两个问题
1. 为什么 [ForceVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2505.22159) [代码](https://github.com/ft-robotic/ForceVLA) 在 VLM 之前放 MoE 会让成功率直接掉到 0%，而 [TA-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962) 认为把整段力矩历史压成单 token 放进动作解码器最好？
2. 离线模仿损失一样低，为什么 [FiLM-VLA / How Force Enters Matters](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.36786) 与 [TacInno](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26405) [代码](https://tacinno.github.io) 却发现很多力/触觉 VLA 在真机上根本没在用力？
