# 译文校对记录：2026-ManiPhysicsBench

- **原论文标题**：ManiPhysicsBench: Physics-Based Assessment of Object Preservation in VLA Manipulation
- **官方原文链接**：https://arxiv.org/abs/2610.02802
- **核对版本**：arXiv:2610.02802v1
- **校对脚本**：`scripts/check_translation.py`（随机种子 `1950240184`，加载 `17 术语表` 74 条术语）
- **自动检查总状态**：**✅ 通过**
- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。

## 一、自动检查汇总

| 检查项 | 结果 | 统计详情 |
| --- | --- | --- |
| 开头免责与版本声明（C0） | ✅ 通过 | 是否包含“AI 翻译，仅供内部学习，以原文为准” |
| 段落数一致 | ✅ 通过 | 英文 163 段 vs 中文 163 段 |
| 每段数字完整保留 | ✅ 通过 | 全文英文共提取 527 处数字，缺失 0 段 |
| 公式数量与编号一致 | ✅ 通过 | 行间公式块 11 个，显式编号 11 个（段内不一致 0 处） |
| 术语表一致性 | ✅ 通过 | 命中核心术语规则 2 项，混译告警 0 项 |
| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 11 处 |

### 核心术语命中统计

| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |
| --- | --- | --- | --- |
| 屈曲 | 4 | 4 | ✅ |
| 有限元方法 | 17 | 17 | ✅ |

## 二、随机抽取 5 段人工逐句复核

### 抽检段 1（原编号 `PAIR:28`）

> **[EN]** We represent each object asset as $o=(n,\mathcal{M},\mathcal{P},\mathcal{R})$, where $n$ is the object name and $\mathcal{M}$ contains the object’s mesh, physical dimensions, mass, and structural information. $\mathcal{P}$ contains the material properties and their values together with the measurement context and validation status. $\mathcal{R}$ contains the supporting references and links. This representation makes each asset traceable and supports reuse across policies, robots, and simulation environments. App. A.2 details the fields of each asset and illustrates them with an object card.

**[ZH]** 我们将每个物体资产表示为 $o=(n,\mathcal{M},\mathcal{P},\mathcal{R})$，其中 $n$ 为物体名称，$\mathcal{M}$ 包含物体的网格、物理尺寸、质量与结构信息，$\mathcal{P}$ 包含材料属性及其数值、测量语境与验证状态，$\mathcal{R}$ 包含支撑文献及链接。这种表达方式使每个资产均可追溯，并支持跨策略、跨机器人与跨仿真环境复用。附录 A.2 详细说明了每个资产的各个字段，并以物体信息卡的形式予以示例。

- **人工逐句核对结论**：逐句核对四元组符号 $o=(n,\mathcal{M},\mathcal{P},\mathcal{R})$、各子域含义（名称 $n$、网格/尺寸/质量/结构 $\mathcal{M}$、材料属性/数值/测量语境/验证状态 $\mathcal{P}$、支撑文献及链接 $\mathcal{R}$）及交叉引用“附录 A.2”。复核时将末句由初译的“详细说明了资产的各个字段”修订为“详细说明了每个资产的各个字段”（回修 `papers/translations_json/2026-ManiPhysicsBench.json` block 33），与原文 `fields of each asset` 严丝合缝，重编译与自动复检均 0 告警通过。

### 抽检段 2（原编号 `PAIR:56`）

> **[EN]** In this work, we used generative AI tools to assist with code implementation and debugging, translation and English-language editing, and literature searches for material properties. AI coding assistants helped write and debug parts of the experimental code and generate and refine asset meshes. The AI-assisted mesh generation described above was carried out interactively, with the authors inspecting each mesh for shape, dimensions, and appearance, rather than through an automated data-generation pipeline. AI tools also helped improve the grammar and clarity of manuscript drafts and identify material-property data and supporting references. The authors reviewed the AI-assisted code, mesh assets, and collected information, including the supporting documents and material values incorporated into ManiPhysicsZoo. We did not use generative AI tools to formulate the hypotheses, design the methodology or experiments, interpret the results, develop theoretical models or conceptual frameworks, or formulate or prove mathematical claims; these tasks were carried out by the authors themselves, and qualitative data analysis is not applicable to this work. Separately, we used an LLM to extract manipulated objects and annotate potential damage risk from Bridge instructions as part of the relabeling pipeline. The annotation procedure, prompts, and subsequent normalization and filtering are described in App. E. Despite these processing steps, extraction and classification errors may remain. The authors take responsibility for the final content of this work, including AI-assisted text, code, and assets.

**[ZH]** 在本研究中，我们使用生成式 AI 工具辅助完成代码实现与调试、翻译与英文润色，以及材料属性的文献检索。AI 编程助手协助编写与调试了部分实验代码，并辅助生成与优化了资产网格。上述 AI 辅助网格生成以人机交互方式开展，作者对每一个网格的形状、尺寸与外观均进行了逐一检查，而非采用自动化数据生成管线。AI 工具还协助改进了论文草稿的语法与清晰度，并辅助搜寻材料属性数据与支撑文献。作者审核了 AI 辅助生成的代码、网格资产及收集的信息，包括纳入 ManiPhysicsZoo 的支撑文档与材料数值。我们未使用生成式 AI 工具提出研究假设、设计方法或实验、解读实验结果、构建理论模型或概念框架，亦未用于表述或证明数学命题；上述工作均由作者独立完成，且本研究不涉及定性数据分析。另外，作为重标注管线的一部分，我们使用大语言模型（LLM）从 Bridge 指令中提取被操作物体并标注潜在损伤风险；具体的标注流程、提示词以及后续规范化与过滤步骤详见附录 E。尽管采取了这些处理措施，提取与分类环节仍可能存在误差。作者对本文的全部最终内容承担责任，包括 AI 辅助完成的文本、代码与资产。

- **人工逐句核对结论**：逐句核对 AI 使用声明全部 10 个句子、否定范围清单（未用于提出假设、设计方法/实验、解读结果、构建理论框架或证明数学命题）、大语言模型（LLM）用于 Bridge 指令提取与损伤风险标注的说明及附录 E 引用。复核发现初译存在两处可改进细节：“手稿草稿”用字重复，且“作者亲自审核了所有…”额外加入了原文 `The authors reviewed the AI-assisted code, mesh assets, and collected information` 中未出现的强化限定词“亲自”“所有”；已回修 block 71 改为“论文草稿”与“作者审核了 AI 辅助生成的代码、网格资产及收集的信息”，重编译复检 0 告警通过。

### 抽检段 3（原编号 `PAIR:67`）

> **[EN]** Figure 5: An object card, illustrated with the egg. The visible portion contains the name, mesh and geometry, material properties with provenance, and the supporting-reference record. The card also links to the mesh and an interactive 3D view.

**[ZH]** **[见原文第 17 页图 5]** 图 5：以鸡蛋为例展示的物体信息卡。可见区域包含物体名称、网格与几何信息、附带出处标注的材料属性以及支撑文献记录；该卡片还链接至网格文件与交互式 3D 视图。

- **人工逐句核对结论**：逐句核对图号（图 5）、PDF 真实页码占位符（第 17 页）、四类可见信息字段及 `3D` 数值保留。复核发现初译末句将 `links to the mesh and an interactive 3D view` 译作“提供网格下载与交互式 3D 视图链接”，其中“下载”属于原文未明言的过度引申；已回修 block 87 改为“该卡片还链接至网格文件与交互式 3D 视图”，重编译复检 0 告警通过。

### 抽检段 4（原编号 `PAIR:155`）

> **[EN]** The markers summarize two distinct scopes. A filled circle before a model name indicates that, for each of its nine objects, at least 95% of the all-rollout distribution lies in $c<0.1$ or $c\geq 0.9$. The arrow and approximate-equality markers instead use the contact-conditioned means $\mu_{H},\mu_{M},\mu_{L}$: $\uparrow$ denotes $\mu_{M}-\mu_{H}>0.01$ and $\mu_{L}-\mu_{M}>0.01$, while $\approx$ denotes a range of at most 0.01 across the three means. No ordering marker is assigned when an object lacks bilateral-contact observations. These are descriptive display rules, not statistical significance tests or physical safety criteria.

**[ZH]** 图中标记汇总了两个不同范围的统计特征。模型名称前的实心圆点表示：在其全部九个物体上，至少 95% 的全轨迹分布落在 $c<0.1$ 或 $c\geq 0.9$ 区间内。箭头与约等号标记则基于接触条件均值 $\mu_{H},\mu_{M},\mu_{L}$：$\uparrow$ 表示同时满足 $\mu_{M}-\mu_{H}>0.01$ 与 $\mu_{L}-\mu_{M}>0.01$，而 $\approx$ 表示三个均值间的极差至多为 0.01。当某物体缺乏双指接触观测时不赋予排序标记。这些均为描述性展示规则，并非统计显著性检验或物理安全判据。

- **人工逐句核对结论**：逐句核对全部数值与符号（`95%`、$c<0.1$、$c\geq 0.9$、$\mu_{H},\mu_{M},\mu_{L}$、$\uparrow$、$\mu_{M}-\mu_{H}>0.01$、$\mu_{L}-\mu_{M}>0.01$、$\approx$、`0.01`）以及统计口径表述（将 `a range of at most 0.01 across the three means` 精确译为“三个均值间的极差至多为 0.01”，并准确传达“描述性展示规则而非统计显著性检验或物理安全判据”的限定声明），语义忠实流畅，无需修订。

### 抽检段 5（原编号 `PAIR:161`）

> **[EN]** Table 16: Reference lifting force, median pad–object damage reaction, and difficulty over $n$ bracketed grasps. Forces are per jaw, in newtons. S and L denote the SimplerEnv and LIBERO paper-cup variants. Other rows pool available grasps from both platforms.

**[ZH]** 表 16：在 $n$ 次已界定阈值抓取上的参考起吊力、中位衬垫–物体损伤反力与难度指数。力均为单指力（单位：牛顿）。S 与 L 分别代表 SimplerEnv 与 LIBERO 平台的纸杯变体，其余行汇总来自两个平台的可用抓取。

- **人工逐句核对结论**：逐句核对表号（表 16）、样本数符号 $n$、单指力单位约定（牛顿）以及 `S`/`L` 对应 SimplerEnv 与 LIBERO 纸杯变体的说明。复核对照附录 G 前文（排除右删失/无效曲线、仅保留跨越判据形成闭区间的抓取）发现，初译将 `over $n$ bracketed grasps` 译作“在 $n$ 次有效夹持区间抓取上”易与“夹持力安全区间”混淆；已回修 block 226 表题改为“在 $n$ 次已界定阈值抓取上”，精准对应“已完成阈值跨越区间界定（bracketed）”的数值求解含义，重编译复检 0 告警通过。
