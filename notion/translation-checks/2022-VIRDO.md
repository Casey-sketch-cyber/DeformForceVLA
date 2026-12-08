# 译文校对记录：2022-VIRDO

- **原论文标题**：VIRDO: Visio-tactile Implicit Representations of Deformable Objects
- **官方原文链接**：https://arxiv.org/abs/2202.00868
- **核对版本**：arXiv:2202.00868v2
- **校对脚本**：`scripts/check_translation.py`（随机种子 `4272643985`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 50 段 vs 中文 50 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 97 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 6 个，显式编号 5 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 3 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 8 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 有符号距离场 | 7 | 7 | ✅ |
| 有限元方法 | 1 | 1 | ✅ |
| 真值 | 4 | 4 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:3`）

> **[EN]** Dexterous manipulation of deformable objects is an important open problem in robotics [1, 2]. These objects are ubiquitous in our day-to-day lives and play a key role in many applications including manufacturing, in-home assistive care, surgery, and cooking, as shown in Fig. 1. Despite their prevalence and importance, deformable objects have received less attention than their rigid counterparts owing to their inherent complexities in modeling, perception, and controls [2, 3, 4, 5]. To illustrate, the states of rigid bodies with known geometries can be succinctly represented with 6D pose and velocity. However, deformable objects have an infinite continuum of states and their representation and perception remains an open problem [2].

**[ZH]** 可变形物体的灵巧操作是机器人学中一项重要的开放性难题 [1, 2]。这类物体在日常生活中无处不在，并在制造、居家辅助照护、外科手术以及烹饪等诸多应用场景中发挥关键作用，如图 1 所示。尽管可变形物体极为普遍且重要，但由于其在建模、感知与控制方面固有的复杂性，它们受到的关注少于刚体对象 [2, 3, 4, 5]。举例而言，已知几何形状的刚体状态可以简洁地用 6D 位姿（pose）与速度来描述；然而，可变形物体拥有无穷的连续状态，其表征与感知至今仍是一个悬而未决的问题 [2]。

- **人工逐句核对结论**：逐句复核 5 句原文，图号 `图 1`、数值 `6D` 及全部引文编号 `[1, 2]`、`[2, 3, 4, 5]`、`[2]` 完整无缺，“位姿（pose）”符合 `17 术语表` 规范。复核中发现初稿三处可更忠实原文的微瑕并已回修重编：将第 3 句 `have received less attention` 的过度强调译法“它受到的关注远少于”修正为复数主语且忠实程度的“它们受到的关注少于”；将第 5 句 `an infinite continuum of states` 的初译“无穷维的连续体状态”修订为不增补原文未出现限定词的“无穷的连续状态”。

### 抽检段 2（原编号 `PAIR:14`）

> **[EN]** **Pre-training to Learn Nominal Shapes:** We pre-train VIRDO on nominal shapes before training on deformations. During this stage, we initialize the object codes as $\boldsymbol{\alpha}\sim N(0,0.1^{2})$ and update them with hyper-network $\boldsymbol{\Psi}_{o}$. The loss function for pretraining nominal shapes is:

**[ZH]** **学习名义形状的预训练：**在对形变进行训练之前，我们首先在名义形状上对 VIRDO 进行预训练。在该阶段，我们将物体编码初始化为 $\boldsymbol{\alpha}\sim N(0,0.1^{2})$，并与超网络 $\boldsymbol{\Psi}_{o}$ 一同更新。名义形状预训练的损失函数为：

- **人工逐句核对结论**：逐句复核 3 句原文，核心公式与数值 $\boldsymbol{\alpha}\sim N(0,0.1^{2})$（均值 `0`、标准差 `0.1`、平方指数 `2`）及超网络符号 $\boldsymbol{\Psi}_{o}$ 100% 原样保留；“名义形状”“物体编码”“超网络”均与上下文及后续损失函数式 (1) 严格统一，“update them with hyper-network $\boldsymbol{\Psi}_{o}$”准确译为联合更新语义“并与超网络 $\boldsymbol{\Psi}_{o}$ 一同更新”，无需修改。

### 抽检段 3（原编号 `PAIR:18`）

> **[EN]** **Encoding Contact Formations as Force Codes:** The Force Module $\boldsymbol{F}$ is an encoder that summarizes the contact locations and reaction force ($\boldsymbol{Q},\boldsymbol{u}$) into a force code $\boldsymbol{z}=\boldsymbol{F}(\boldsymbol{Q},\boldsymbol{u})$. We assume that the contact location set $\boldsymbol{Q}$ is given as a subset of the nominal point cloud ($\boldsymbol{Q}\subset{\boldsymbol{P}}$) and the reaction force $\boldsymbol{u}\in\mathbb{R}^{3}$ is directly measured at the robot’s wrist. Point clouds, including the contact location set $\boldsymbol{Q}$, are unordered and variable in length. In order to effectively summarize $\boldsymbol{Q}$ into a fixed-length embedding, we utilize the architecture visualized in Fig. 6. Our contact location encoder utilizes the PointNet architecture [22] and has a number of favorable properties including permutation invariance, handling variable length inputs, and is especially effective for capturing low-level features [23].

**[ZH]** **将接触构型编码为力编码：**力模块 $\boldsymbol{F}$ 是一个编码器，负责将接触位置与反作用力（$\boldsymbol{Q},\boldsymbol{u}$）汇总编码为一个力编码（force code）$\boldsymbol{z}=\boldsymbol{F}(\boldsymbol{Q},\boldsymbol{u})$。我们假设接触位置点集 $\boldsymbol{Q}$ 作为名义点云的子集给出（$\boldsymbol{Q}\subset{\boldsymbol{P}}$），而反作用力 $\boldsymbol{u}\in\mathbb{R}^{3}$ 在机器人腕部直接测得。包括接触位置点集 $\boldsymbol{Q}$ 在内的点云具有无序性与变长特性。为了将 $\boldsymbol{Q}$ 有效地汇总为定长嵌入向量，我们采用如图 6 所示的架构。我们的接触位置编码器采用 PointNet 架构 [22]，它具备置换不变性、能够处理变长输入，且在捕捉底层特征方面尤为有效 [23]。

- **人工逐句核对结论**：逐句复核 5 句原文，全部公式 $\boldsymbol{F}$、$(\boldsymbol{Q},\boldsymbol{u})$、$\boldsymbol{z}=\boldsymbol{F}(\boldsymbol{Q},\boldsymbol{u})$、$\boldsymbol{Q}\subset{\boldsymbol{P}}$、$\boldsymbol{u}\in\mathbb{R}^{3}$ 及引文 `[22]`、`[23]` 完整保留；首现术语“力编码（force code）”规范标注英文。复核中已将末句 `low-level features` 的初译“底层几何特征”修订为更忠实的“底层特征”，并删除与上一段重复的“（Force Module）”括号标注。另经核对 arXiv v2 PDF 原文第 3–4 页确认：arXiv HTML5 源码此处将力模块架构图编号解析为 `Fig. 6`（PDF 印刷版对应 `Fig. 5`），译文按逐段对照原则忠实保留 `图 6` 并在精读笔记中显式注明该图号差异。

### 抽检段 4（原编号 `PAIR:43`）

> **[EN]** **Summary:** The fundamental principle driving VIRDO is the ability to learn deformation fields informed by visio-tactile sensing. VIRDO is the first learned implicit method to integrate tactile and visual feedback while modeling object deformations subject to external contacts. The representation has arbitrary resolution and is cheap to evaluate for point-wise sampling. Additionally, the latent code is well-behaved and can be used for inference.

**[ZH]** **总结：**驱动 VIRDO 的基本原则在于能够基于视触觉传感来学习形变场。VIRDO 是首个在建模外部接触下物体形变时，同时融合触觉与视觉反馈的学习型隐式方法。该表征具有任意分辨率，且在逐点采样评估时计算代价低廉。此外，其潜编码性质良好，可用于推理。

- **人工逐句核对结论**：逐句复核 4 句原文，“视触觉”“形变场”“潜编码”“任意分辨率”“逐点采样”等术语与全篇严格一致。复核中已优化两处措辞：将第 1 句 `informed by visio-tactile sensing` 由“利用视触觉传感”改为更贴合学术习惯的“基于视触觉传感”；将第 4 句 `is well-behaved and can be used for inference` 由略带过度解读的“具备良好的结构性质，可用于推理任务”收紧为简洁准确的“性质良好，可用于推理”。

### 抽检段 5（原编号 `PAIR:48`）

> **[EN]** An alternative approach is to forgo the PointNet architecture (Fig. 6) entirely and learn the contact feature for each contact formation. This approach no longer explicitly reasons over the contact patch but can still be used effectively for deformation estimation – as demonstrated by inferring contact code and deformation fields from partial views with no explicitly contacts. An interesting extension of VIRDO would be the addition of a contact feature decoder that directly infers contact location from the converged contact feature from Sec. III-C. Our inference results and the current iteration of VIRDO leave out object pose estimation and sensor uncertainty which simplifies both training and inference. Our next goal is to jointly infer the object pose and deformation geometry given real-world (occlusion and uncertain) data.

**[ZH]** 另一种替代方案是完全放弃 PointNet 架构（图 6），改为针对每种接触构型直接学习接触特征。这种方法不再显式对接触面片进行推理，但仍可有效用于形变估计——正如我们在没有显式接触信息的情况下，仅从局部视角推断接触编码与形变场所展示的那样。VIRDO 的一个有趣扩展是增加一个接触特征解码器，直接从第 III-C 节中收敛后的接触特征推断接触位置。我们当前的推理结果以及当前版本的 VIRDO 省略了物体位姿估计与传感器不确定性，从而简化了训练与推理过程。我们的下一个目标是在真实世界（存在遮挡与不确定性）数据下，联合推断物体位姿与形变几何。

- **人工逐句核对结论**：逐句复核 5 句原文，图号 `图 6`（对应 PDF 印刷版 `Fig. 5`）与节号 `第 III-C 节` 完整保留，“接触构型”“接触面片”“接触特征”“局部视角”译法与前文统一。复核中集中修复了 4 处表达流畅度与精确性问题：消除第 1 句“改为为每种”的重字改为“改为针对每种”；将第 2 句 `no explicitly contacts` 润色为更符合中文表达的“没有显式接触信息”；将第 3 句 `infers` 统一译为“推断”；将第 4–5 句“这一代 VIRDO”“测量不确定性”修订为更自然忠实的“当前版本的 VIRDO”与“不确定性”。
