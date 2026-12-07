# 13 候选方向（讨论中）

> 🚧 **讨论中，未定稿**：本页并列展示目前讨论出的 **4 个候选升级方向**（Gemini 提出的故事线 A / B / C 与 Claude 提出的“A + C 合并”方案）。根据 `docs/DECISIONS.md`，项目所有者已确定**有真机**、以**弱刚性构件接触装配场景为锚点**，但**创新点与卖点暂不定稿**。本页只客观呈现各方向的核心想法、前提条件与主要风险，**不替团队做选择**，待具体工业装配场景补充后再发散讨论与定稿。

**一句话结论：围绕“弱刚性构件接触装配”这一锚点，目前共有四条可供比较的顶会路线——侧重系统闭环（故事线 A）、侧重高保真物理基准（故事线 B）、侧重显式物理接口与跨刚度外推（故事线 C），以及将前两者精简融合的“A + C 合并”草案。**

---

### 四条候选方向并列对比总表

| 维度 | 候选 1：故事线 A（方法 + 真机闭环） | 候选 2：故事线 B（纯仿真审计基准） | 候选 3：故事线 C（显式物理接口） | 候选 4：Claude 提议“A + C 合并” |
| --- | --- | --- | --- | --- |
| **提出者与来源** | Gemini（`literature/reviewer-analysis.md` 第四节） | Gemini（`literature/reviewer-analysis.md` 第四节） | Gemini（`literature/reviewer-analysis.md` 第四节） | Claude（`docs/REVIEW-01-claude.md` 第四节） |
| **核心一句话** | 面向未知刚度与遮挡的“形变约束型”柔顺装配 VLA | 面向现有刚体与布料基准尚未覆盖的弱刚性结构装配构建物理审计基准 | 冻结 VLM + 严格物理量纲的模态/刚度中间接口，主打跨数倍未见刚度零样本外推与逐分量可解释归因 | 精简 A 的模块堆砌，用 C 的低维物理接口（刚度+弯曲模态+应变裕度）充当 A 的 $z_t$，聚焦“未见刚度下的形变安全装配” |
| **最核心卖点** | 相对 [VIRDO++](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2210.03701) [代码](https://www.mmintlab.com/virdopp) 将视力形变估计推进至 20–50 Hz 真机 VLA 柔顺装配闭环，并结合推理期形变安全筛选 | 相对 [FabricBench](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.31577) [代码](https://fabricbench.github.io/) 与 [ManiPhysicsBench](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.02802) [代码](https://github.com/sangwu99/ManiPhysicsBench_Arxiv)，将接触驱动 GPU 基准与伪影审计拓展到弱刚性薄壁/梁/卡扣装配 + 8–10 种策略实证规律 | 极低可训练参数量 + 跨 3×–10× 未见刚度外推 + `MetricBridge` 式逐分量真值替换失败归因 | 逻辑单点聚焦不“缝合”：围绕“隐藏刚度与形变靠力历史变可辨识 → 安全跨刚度装配”形成干净闭环 |
| **需要的条件** | 1. 6/7 轴真机臂 + 6D F/T；<br>2. 同外观多刚度薄板/卡槽工装 + 动捕/侧视相机测挠度真值；<br>3. 遥操作采数与变柔顺底层控制 | 1. 强 GPU 物理仿真工程人力（Isaac Lab+Newton 或 FLASH）；<br>2. 解析解 + 少量实物压弯曲线标定；<br>3. 极高开源与文档标准 | 1. 真机多材质/多厚度薄板与挠度真值测量；<br>2. 零件几何能用低阶弯曲模态较干净地表达；<br>3. 精准的力–位移辨识窗口设计 | 1. 6/7 轴真机臂 + 6D F/T + 缩比多厚度薄板工装（ArUco/侧视测挠度）；<br>2. 仿真大规模 FEM 真值监督；<br>3. 若保留 VLA，须设计多任务/语言指令条件 |
| **主要风险** | 组件偏多（未知刚度 + 遮挡 + 变柔顺 + 推理筛选 + SmolVLA 改造），Claude 提醒**可能被审稿人读成“缝合”**；双边/柔顺遥操作工程量不小 | 偏离团队对控制方法的原始兴趣；GPU 刚–柔薄壁防穿透调试风险大（见 [SimuGuard](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.41857) [代码](https://github.com/ALEXander22568/simuguard)）；在已有真机条件下性价比未必最高 | 若真实工业场景是复杂异形二维舱门或多点非线性接触，低阶正交模态可能发生建模失配瓶颈（类似 [cRVAE Full-Shape Estimation](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.10308)） | 尚未对照项目所有者实际面对的具体工业零件验证：若真实场景最核心瓶颈不是“未知刚度”，而是“盲区多点接触切换”或“异形复材非线性翘曲”，仍需围绕真实场景重新锚定 |
| **潜在适配顶会** | CoRL 2027 / ICRA 2028 | NeurIPS 2027 (D&B) / CoRL 2027 / ICLR 2028 | RSS 2028 / CoRL 2027 / ICLR 2028 | CoRL 2027 / ICRA 2028 |

---

### 各候选方向核心思路拆解（供团队结合真实场景对照思考）

#### 候选 1：故事线 A（Gemini 提出 — 完整形变约束柔顺 VLA 闭环）
- **核心思路**：把 1 mm / 1.5 mm / 2 mm 喷涂同色、刚度未知跨 3–5 倍的薄板/梁/舱门作为对象；在仿真 FEM 监督下训练轻量时序编码器，从 $(F_{t-k:t}, x_{t-k:t})$ 与视觉在线估计低维模态与应变裕度 $\hat{z}_t$；解冻 SmolVLA 视觉编码器，在 VLM 后注入物理特征并输出“目标位姿 + 各向异性柔顺刚度”；推理期再用 $\hat{z}_t$ 对 Flow Matching 采样的多个候选动作块做形变安全筛选（借鉴 [Visual Predicted Force](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.04741) [代码](https://visual-force.github.io/)、[PhysVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2606.13886)）。
- **与竞争对手的差异**：把 [VIRDO++](18-literature-database.md)（2022）[原文](https://arxiv.org/abs/2210.03701) [代码](https://www.mmintlab.com/virdopp)（1.4 Hz 感知）推入 20–50 Hz VLA 装配闭环，同时把 [ForceVLA2](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2603.15169) / [CompVLA](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.23614) [代码](https://compvla.github.io) 从刚体推向弱刚性形变安全约束。

#### 候选 2：故事线 B（Gemini 提出 — DeformAssemblyBench 物理审计基准）
- **核心思路**：借鉴 [FabricBench](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.31577) [代码](https://fabricbench.github.io/)、[ManiPhysicsBench](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.02802) [代码](https://github.com/sangwu99/ManiPhysicsBench_Arxiv) 与 [SimuGuard](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2610.41857) [代码](https://github.com/ALEXander22568/simuguard)，基于高并发 GPU 引擎（Isaac Lab+Newton 或 FLASH）打造 6–8 项弱刚性装配基准并做解析解 + 实物压弯曲线标定与穿透伪影审计，统一评测 8–10 种策略（DP、RDP、SmolVLA、$\pi_0$、ForceVLA、TA-VLA、CompVLA 等），发表系统实证规律。
- **定位说明**：Claude 在 `docs/REVIEW-01-claude.md` 中提出该方向适合作为“完全拿不到真机时的兜底方案”；目前项目所有者已确认有真机，但若团队想附带产出社区标准测试集，其基准设计思想仍可参考。

#### 候选 3：故事线 C（Gemini 提出 — Physics-Grounded Modal-Force 显式物理接口）
- **核心思路**：受 [MetricBridge](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2612.03290)、[FORM](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2609.38105) [代码](https://github.com/form-robots/FORM) 与 [HermiteTwin](18-literature-database.md)（2026）[原文](https://arxiv.org/abs/2611.27282) 启发，完全冻结预训练 VLM，只训练极少量参数构建带严格物理量纲的中间状态接口（刚度估计 $\hat{E}$、前 $m$ 阶弯曲模态幅值 $q_{1:m}$、接触位置与峰值应变比），再驱动轻量跨刚度柔顺流匹配策略；主打跨 3×–10× 未见刚度外推与“逐分量真值替换”精准诊断失败根源。

#### 候选 4：“A + C 合并”草案（Claude 提出 — 作为讨论起点之一）
- **核心思路**：去掉故事线 A 中容易显得冗杂的多余模块（例如推理期多样本重排筛选），直接用故事线 C 的低维物理接口 $\hat{z}_t$（刚度 + 前几阶模态 + 应变裕度）在 VLM 之后注入动作专家并调制柔顺刚度；中心指标死磕**未见刚度下的形变安全成功率**；通过 3 个递进装配任务（耳片插槽 → 薄板贴合消隙 → 薄壁护盖滑入卡扣）配合仿真大规模训练 + 缩比真机验证。

---

> ❓ **【未知 / 需实验或待补充回答】** 重要提醒：以上 4 个方向都只是在**尚未获知项目所有者具体工业装配场景**之前的初步候选。一旦项目所有者补充了实际构件类型、公差、工艺痛点和真机型号（见 [15 待项目所有者回答的问题](15-questions-for-owner.md)），完全有可能从真实场景中生长出第 5 个更锋利、更接地气的创新点（任务 04 将专门围绕场景展开多轮发散讨论）。

---

## 三句话小结
1. 目前共有 4 个处于讨论中的候选升级方向（故事线 A、B、C 与 Claude 的“A + C 合并”），均尚未定稿。
2. 四者分别在“完整闭环安全控制”“标准物理基准”“极简可解释物理接口”和“单点聚焦合并”之间做不同取舍，各自对应不同的工程门槛与评审风险。
3. 最终方向将由团队结合项目所有者补充的真实装配场景和硬件条件后共同讨论决定，本页不替读者做决定。

## 读完应该能回答的两个问题
1. 为什么 Claude 认为故事线 A 直接执行有“缝合”风险，并提议把故事线 C 的物理接口合并进 A？
2. 如果真实工业场景中的弱刚性构件是复杂异形曲板而非规则矩形薄板，哪一条候选方向的建模假设最容易先遇到瓶颈？
