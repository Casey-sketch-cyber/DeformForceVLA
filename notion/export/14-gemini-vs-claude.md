# 14 Gemini 与 Claude 的判断对照

**一句话结论：Gemini 与 Claude 在“v0 直接做冲不上顶会、但底层交叉空白真实存在、且可辨识性是最要害漏洞”上高度一致；两者的主要分歧集中在“故事线 A 是否堆得太满、辅助监督是否只有反例、以及纯基准路线的定位”，同时本批已全部修完 PR #1 审查指出的三处小问题。**

### 1. 双方完全同意的核心判断（共识）

> 🤝 **【Gemini 与 Claude 双方共识】** 依据 `literature/reviewer-analysis.md`（Gemini）与 `docs/REVIEW-01-claude.md`（Claude 抽查 8 篇核心文献及 RSS 2027 官网后写出），双方在以下 4 点达成明确共识：
> 1. **红海已成事实**：截至 2026 年 12 月，“给 VLA 接力或力历史”（[ForceVLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2505.22159) [代码](https://github.com/ft-robotic/ForceVLA)、[TA-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962)、[ForceVLA2](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169) 及 4 篇 SmolVLA 改造先例）已高度饱和，v0 的 `D0 vs D1` 单独拿出来不算顶会贡献。
> 2. **交叉空白真实存在**：四项全具备（弱刚性工程构件 + 力历史 + 显式形变表征 + VLA 闭环）至今为 0 篇；[VIRDO](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2202.00868) [代码](https://github.com/MMintLab/VIRDO) / [VIRDO++](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2210.03701) [代码](https://www.mmintlab.com/virdopp) / [NDCF](18-literature-database.md)（2023）[原文](https://doi.org/10.15607/rss.2023.xix.080) [代码](https://www.mmintlab.com/ndcf/) 一直停在感知侧，未接进策略闭环。
> 3. **v0 四处致命弱点成立，尤其弱点 4（可辨识性）最击中要害**：刚度、几何、加载点全固定时，悬臂梁单帧力与形变一一对应，力历史没有用武之地——这恰好反过来指明了真正的科学问题：**只有刚度未知、接触点会变或视觉看不清时，力–位移历史才不可替代**。
> 4. **SmolVLA 只是载体，不当贡献**：是否保留 VLA 取决于最终实验里是否包含多任务或语言条件泛化，否则必须正面回应“为什么不用加力 Diffusion Policy / RDP”。

---

### 2. Gemini 与 Claude 看法不同的 4 处细节（分歧对照）

| 分歧点 | Gemini 原判断（PR #1 `reviewer-analysis.md`） | Claude 审查意见（`docs/REVIEW-01-claude.md`） | 对团队后续决策的启发 |
| --- | --- | --- | --- |
| **1. 故事线 A 的复杂度** | 推荐故事线 A 作为主路线，同时包含未知刚度、遮挡、变柔顺输出、推理期形变筛选与 SmolVLA 改造五个组件 | **A 堆得太满**：一篇论文应聚焦一个逻辑闭环，组件过多易被审稿人读成“缝合”（Claude 的判断） | 定稿创新点时要克制做减法，把非核心组件降为消融或工程基座，确保一眼看清唯一主贡献 |
| **2. 故事线 A 与 C 的关系** | 将 A（方法闭环）与 C（显式物理接口）列为两条平行备选路线 | **A 和 C 应合并而非二选一**：用 C 的低维物理接口（刚度 + 弯曲模态 + 应变裕度）充当 A 的 $z_t$，比逐节点形变场更低维、更易做真值替换归因（Claude 的判断） | 结合具体零件几何判断是否适用低阶模态接口（规则薄板/梁极适配，极复杂异形件需验证） |
| **3. 故事线 B（纯基准）的定位** | 当无真机条件时的现实破局路线之一 | **仅作兜底**：工程量极大且偏离团队控制方法兴趣；在已确认有真机后优先级明显下降（Claude 的判断） | 有真机时优先把精力投向真实控制方法 + 缩比真机验证，只吸收 B 的物理标定与审计规范 |
| **4. 对“辅助监督”的平衡度** | 脉络六重点强调了 [FORTH](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26744) [代码](https://github.com/Jordanlllll/FORTH) 和 [TacInno](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.26405) [代码](https://tacinno.github.io) 的反面警示 | **辅助监督不是只有反例**：[TA-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962) 自身就实证“预测未来力矩作为辅助输出”能显著提效（事实），关键在于 $z_t$ 是否承载视觉推不出的信息并影响动作（Claude 的判断） | 不要一棍子打死辅助监督，也不要盲目加装饰头；须按 `TA-VLA` 与 `MetricBridge` 的标准设计紧耦合监督与因果消融 |

---

### 3. PR #1 审查指出的三处小问题及本批修订记录（事实）

> 📌 **【已核实的事实】** Claude 在审查并合并 PR #1 时抽查了 8 篇核心论文与官方会议页（全部核验属实），同时指出了 3 处表述严谨度上的小问题。Gemini 已在本批次（分支 `gemini/notion-01-overview`）中直接在 `literature/` 对应文件完成修订，并在本 Notion 全部页面中按修订后版本撰写：
> 1. **[Can Visual World Models See Force?](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.34422)（`2611.34422`）**：原稿在 `reviewer-analysis.md` 中使用了“盖棺定论”且未标出“13 个模型”在正文中的具体出处。**已核对全文并修订**：原文正文 **Sec. 1** 明确写明 `"We probe 13 different models spanning image and geometry encoders, self-supervised video encoders, generative world models, and vision-language and policy models..."`；已在 `literature/01-vla-foundations.md`、`questions.md`、`literature-tree.md` 和 `reviewer-analysis.md` 中补全 `Sec. 1` 出处并删去“盖棺定论”等过强措辞。
> 2. **`literature/reviewer-analysis.md` 弱点 4 中的 [Flexibility-Aware Manipulation](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.41702)（`2610.41702`）**：该论文研究的是**机械臂自身 4.5 m 液压柔性连杆**并用分布式 IMU 测倾角，而非腕部六维力测被夹持工件。**已修订**：在弱点 4 中明确将其降格为模态截断与满秩可观条件的理论**旁证**，不再作为腕部 F/T 可观性的主要论据。
> 3. **`literature/06-intermediate-representations.md` 正面证据遗漏 [TA-VLA](18-literature-database.md)（2025）[原文](https://arxiv.org/abs/2509.07962)**：原稿正面证据未列入 `TA-VLA`（CoRL 2025，`2509.07962`）关于辅助力矩预测的正向实验。**已核对全文 Sec. 5 与 Table 5 并补入**：仅加未来力矩辅助预测目标（`+ obj`）即可把 5 项真机接触任务总成功数从基线 $\pi_0$ 的 23/100 提至 **64/100**，在力矩历史输入（`+ obs`，78/100）基础上叠加后进一步提升至 **86/100**。

---

### 4. 为什么要把双方的不同意见明明白白摆出来？
你可以把“Gemini 调研 + Claude 独立审查”想象成科研投稿前的“内部双盲预审”。**准确地说**，两位 AI 角色各有分工：Gemini 负责找全文献、挑刺和给多条候选方案，Claude 负责从顶会写作结构与工程聚焦度把关；双方一致同意的地方说明证据极硬，双方有分歧的地方（如要不要做推理期筛选、用模态坐标还是隐码、要不要保留 VLA 底座）恰恰是团队需要结合真实场景重点讨论的决策点。*(“双盲预审”的比方在“信息完全隔离”上不成立——Claude 能完整看到 Gemini 的全部文字和引用，只是用独立立场重新核验与权衡。)*

---

## 三句话小结
1. Gemini 与 Claude 一致认为原方案 v0 不能直接投顶会，核心突破口在于“未知刚度/遮挡弱刚性装配 × 力历史可辨识性 × 柔顺闭环”。
2. 两者的核心分歧在故事线 A 是否组件过多、A 与 C 是否应合并、以及辅助监督的正反边界，这些分歧为团队后续做减法提供了清晰参照。
3. PR #1 审查指出的三处严谨度小问题（`2611.34422` Sec. 1 出处与去夸张词、`Flexibility-Aware` 降为旁证、`TA-VLA` 补入正面证据）已在本批全部修完。

## 读完应该能回答的两个问题
1. 为什么 [Flexibility-Aware Manipulation](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.41702) 只能作为本方案“模态可观性”的旁证，而不能直接拿来证明腕部六维力传感器能观测薄板高阶形变？
2. 对比 Gemini 的故事线 A 和 Claude 的“A + C 合并”草案，两者在“论文聚焦度”上的核心取舍是什么？
