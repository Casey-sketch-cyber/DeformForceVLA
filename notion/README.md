# DeformForceVLA Notion 学习材料总索引（第 1 + 2 批）

> **当前进度**：
> - **第 1 批（已合并 PR #2）**：A 部分总览页面 `00`–`17` + `18 文献库`（154 篇）+ 10 张原创 SVG 原理图。
> - **第 2 批（当前分支 `gemini/notion-02-derivations`）**：B 部分第一性原理推导 12 章（`B01`–`B12`）+ `B00 符号表` + `B13 常见困惑（FAQ）` + 12 个已跑通验证的 Jupyter Notebook + 4 张数据驱动 SVG 推导配图，并补齐 PR #2 审查的两处措辞微调与 `03 基础概念速览` 实时互链。
> - **后续规划**：第 3 批（A 层 21 篇核心论文原文/中英对照/逐节精读）、第 4 批（B/C 层论文中文 PDF 与摘要卡片）将在本批 PR #3 经 Claude 审查合并后依次推进。

## Notion 访问信息与隐私设置

- **总页面标题**：`DeformForceVLA`
- **Notion 总页面链接**：https://app.notion.com/p/42f0e3342e6f8156a48dd6fb487fd767
- **B 部分推导总页链接**：https://app.notion.com/p/42f0e3342e6f81d78cadcdaa8d888e44
- **文献库数据库链接**：https://app.notion.com/p/42f0e3342e6f815bbc76f212975b361b （含 3 个预设视图：`按脉络分组`、`A 层核心精读（21 篇）`、`精读层级看板`）
- **访问权限**：**个人私有（Private / Draft 模式创建）**，**未开启**公开分享或发布到网页，仅供项目所有者和团队内部登录个人工作区（`维 杜的 Notion`）查阅。
- **仓库同步说明**：由于审查者在 PR 审查时可能不便直接打开私有 Notion，全部 A 部分 19 个页面与 B 部分 14 个页面的完整同步 Markdown 镜像均存放在 `notion/export/`（推导章节在 `notion/export/derivations/`），全部 14 张原创 SVG 源文件存放在 `notion/figures/`，12 个配套 Notebook 存放在 `notion/notebooks/`，文字、公式、数字与图表均由单一来源脚本编译保持一致。

---

## A 部分：总览页面与文献库（第 1 批，PR #2 已合并）

| 顺序 | Notion 页面标题 | Notion 私有页面链接 | 仓库同步导出文件 | 核心内容 |
| --- | --- | --- | --- | --- |
| 00 | 00 一页读懂 | https://app.notion.com/p/42f0e3342e6f81d582a4c81599180155 | [00-one-page-overview.md](export/00-one-page-overview.md) | 不超过一屏：目标、难点、现状、当前阶段 |
| 01 | 01 我们的初步 idea（v0） | https://app.notion.com/p/42f0e3342e6f816a8581c92c46d92544 | [01-initial-idea-v0.md](export/01-initial-idea-v0.md) | `docs/IDEA.md` 只读可视化版本，嵌原方案图，无评论 |
| 02 | 02 场景：弱刚性构件装配为什么难 | https://app.notion.com/p/42f0e3342e6f81148c0cfa5f7a9cfd4f | [02-why-weakly-rigid-assembly-is-hard.md](export/02-why-weakly-rigid-assembly-is-hard.md) | 薄板/梁/舱门形变机理 + 工业/航空典型任务与痛点 |
| 03 | 03 基础概念速览 | https://app.notion.com/p/42f0e3342e6f81b38e81c68598dc0792 | [03-basic-concepts.md](export/03-basic-concepts.md) | 8 个核心概念图文配套，已实链至 B 部分对应推导章节 |
| 04 | 04 脉络一：VLA 与通用机器人策略底座 | https://app.notion.com/p/42f0e3342e6f8121ab36deeeb7d1e575 | [04-track-01-vla-foundations.md](export/04-track-01-vla-foundations.md) | 18 篇文献演进、SmolVLA 源码核查、2026 四大反思 |
| 05 | 05 脉络二：力觉与触觉增强 VLA 及模仿学习 | https://app.notion.com/p/42f0e3342e6f8117b6a5d8be0d2dbf21 | [05-track-02-force-tactile-policies.md](export/05-track-02-force-tactile-policies.md) | 45 篇核心红海区、四种接法对比、六条负面实证教训 |
| 06 | 06 脉络三：可变形与弱刚性构件装配 | https://app.notion.com/p/42f0e3342e6f81338c11c7be045f972e | [06-track-03-deformable-assembly.md](export/06-track-03-deformable-assembly.md) | 30 篇文献：机器人 DOM vs 航空制造薄壁装配双线断层 |
| 07 | 07 脉络四：形变状态估计与形状感知 | https://app.notion.com/p/42f0e3342e6f811fa7bfff755e4bd16c | [07-track-04-deformation-estimation.md](export/07-track-04-deformation-estimation.md) | 14 篇文献：VIRDO++ 追踪、视力互补工况、5 类表征对比 |
| 08 | 08 脉络五：可变形体仿真与 Sim-to-Real | https://app.notion.com/p/42f0e3342e6f81dc9490e7925ebfc267 | [08-track-05-deformable-simulation.md](export/08-track-05-deformable-simulation.md) | 24 篇文献：主流平台对比、SOFA 实证短板与接触审计 |
| 09 | 09 脉络六：策略中的显式物理中间表征 | https://app.notion.com/p/42f0e3342e6f81b6872ef7fef11f7d79 | [09-track-06-intermediate-representations.md](export/09-track-06-intermediate-representations.md) | 11 篇文献：显式 $z_t$ 正反双面证据（已含 TA-VLA 修订） |
| 10 | 10 脉络七：学习与柔顺控制结合 | https://app.notion.com/p/42f0e3342e6f81b4bfe1ce0c965e6b95 | [10-track-07-compliance-control-learning.md](export/10-track-07-compliance-control-learning.md) | 12 篇文献：主动柔顺趋势与双柔顺串联耦合空白 |
| 11 | 11 竞争地图 | https://app.notion.com/p/42f0e3342e6f8171a5c1d368e695e5f9 | [11-competitive-map.md](export/11-competitive-map.md) | 二维竞争地图：红海、3/4 近邻、v0 落点与 0 篇空白区 |
| 12 | 12 审稿人会怎么看 v0 | https://app.notion.com/p/42f0e3342e6f817dbc0dff6e37e9ea64 | [12-reviewer-perspective-on-v0.md](export/12-reviewer-perspective-on-v0.md) | 10 条弱点逐条拆解 + 六维因果消融升级 + 必比基线 |
| 13 | 13 候选方向（讨论中） | https://app.notion.com/p/42f0e3342e6f81ee97e8eec40f42cc16 | [13-candidate-directions.md](export/13-candidate-directions.md) | **讨论中，未定稿**：故事线 A/B/C 与 Claude 的 A+C 并列展示 |
| 14 | 14 Gemini 与 Claude 的判断对照 | https://app.notion.com/p/42f0e3342e6f815fba1cd9d8ea848a07 | [14-gemini-vs-claude.md](export/14-gemini-vs-claude.md) | 双方共识、4 处分歧与 PR #1 三处修订记录 |
| 15 | 15 待项目所有者回答的问题 | https://app.notion.com/p/42f0e3342e6f81028f15ef755485bff8 | [15-questions-for-owner.md](export/15-questions-for-owner.md) | 5 项具体装配场景问题 + 3 项真机硬件与标定问题 |
| 16 | 16 投稿时间线 | https://app.notion.com/p/42f0e3342e6f813ab355cc13466baa33 | [16-submission-timeline.md](export/16-submission-timeline.md) | 官方已公布（RSS 2027）与 6 个顶会往年规律严格分列 |
| 17 | 17 术语表 | https://app.notion.com/p/42f0e3342e6f8188bdb3df4b5ae1481c | [17-glossary.md](export/17-glossary.md) | 74 个跨学科核心术语白话统一译法与章节索引 |
| 18 | 18 文献库 | https://app.notion.com/p/42f0e3342e6f815bbc76f212975b361b | [18-literature-database.md](export/18-literature-database.md) | 154 篇完整数据库（A 层 21 篇 / B 层 30 篇 / C 层 103 篇） |

---

## B 部分：第一性原理推导 12 章 + 符号表 + 常见困惑（第 2 批）

| 编号 | Notion 页面标题 | Notion 私有页面链接 | 仓库同步导出文件 | 配套 Notebook |
| --- | --- | --- | --- | --- |
| B00 | B00 符号表 | https://app.notion.com/p/42f0e3342e6f81178cf4e96a70827e16 | [00-notation-table.md](export/derivations/00-notation-table.md) | — |
| B01 | B01 位姿与坐标变换 | https://app.notion.com/p/42f0e3342e6f81a88360ec4003f1030b | [ch01-pose-transforms.md](export/derivations/ch01-pose-transforms.md) | [ch01-pose-transforms.ipynb](notebooks/ch01-pose-transforms.ipynb) |
| B02 | B02 力、力矩与六维力传感器 | https://app.notion.com/p/42f0e3342e6f81118802e2332c68cc18 | [ch02-wrench-ft-sensor.md](export/derivations/ch02-wrench-ft-sensor.md) | [ch02-wrench-ft-sensor.ipynb](notebooks/ch02-wrench-ft-sensor.ipynb) |
| B03 | B03 机器人怎么“柔” | https://app.notion.com/p/42f0e3342e6f819486a5c7e0bf96e431 | [ch03-compliance-control.md](export/derivations/ch03-compliance-control.md) | [ch03-compliance-control.ipynb](notebooks/ch03-compliance-control.ipynb) |
| B04 | B04 梁为什么会弯 | https://app.notion.com/p/42f0e3342e6f81f99fafe6a52a20bc06 | [ch04-beam-bending.md](export/derivations/ch04-beam-bending.md) | [ch04-beam-bending.ipynb](notebooks/ch04-beam-bending.ipynb) |
| B05 | B05 振动模态与低维形变表征 | https://app.notion.com/p/42f0e3342e6f81abae22e8cd7ebeab28 | [ch05-vibration-modes.md](export/derivations/ch05-vibration-modes.md) | [ch05-vibration-modes.ipynb](notebooks/ch05-vibration-modes.ipynb) |
| B06 | B06 有限元最小例子 | https://app.notion.com/p/42f0e3342e6f81258126e2448c5b601d | [ch06-fem-minimal.md](export/derivations/ch06-fem-minimal.md) | [ch06-fem-minimal.ipynb](notebooks/ch06-fem-minimal.ipynb) |
| B07 | B07 可辨识性：什么时候需要力“历史” | https://app.notion.com/p/42f0e3342e6f81fdafa5c4ae3907093f | [ch07-identifiability-force-history.md](export/derivations/ch07-identifiability-force-history.md) | [ch07-identifiability-force-history.ipynb](notebooks/ch07-identifiability-force-history.ipynb) |
| B08 | B08 模仿学习 | https://app.notion.com/p/42f0e3342e6f814d8015d9d988d875e9 | [ch08-imitation-learning.md](export/derivations/ch08-imitation-learning.md) | [ch08-imitation-learning.ipynb](notebooks/ch08-imitation-learning.ipynb) |
| B09 | B09 扩散策略与 Flow Matching | https://app.notion.com/p/42f0e3342e6f8102b07cdac2a608640d | [ch09-diffusion-flow-matching.md](export/derivations/ch09-diffusion-flow-matching.md) | [ch09-diffusion-flow-matching.ipynb](notebooks/ch09-diffusion-flow-matching.ipynb) |
| B10 | B10 Transformer、VLM 与 VLA | https://app.notion.com/p/42f0e3342e6f81ea9891da5f95266845 | [ch10-transformer-vlm-vla.md](export/derivations/ch10-transformer-vlm-vla.md) | [ch10-transformer-vlm-vla.ipynb](notebooks/ch10-transformer-vlm-vla.ipynb) |
| B11 | B11 力信号怎么接进策略 | https://app.notion.com/p/42f0e3342e6f810eaa9cf266087c3ff6 | [ch11-force-injection-vla.md](export/derivations/ch11-force-injection-vla.md) | [ch11-force-injection-vla.ipynb](notebooks/ch11-force-injection-vla.ipynb) |
| B12 | B12 实验设计与因果消融 | https://app.notion.com/p/42f0e3342e6f81bf8ab8f7191ff4f960 | [ch12-experimental-design-ablation.md](export/derivations/ch12-experimental-design-ablation.md) | [ch12-experimental-design-ablation.ipynb](notebooks/ch12-experimental-design-ablation.ipynb) |
| B13 | B13 常见困惑（FAQ） | https://app.notion.com/p/42f0e3342e6f81d7a052c247a616ad05 | [13-common-confusions.md](export/derivations/13-common-confusions.md) | — |

---

## 其他配套文件

- 配套可执行 Jupyter Notebooks 与安装说明：[notion/notebooks/README.md](notebooks/README.md)（12 个 notebook，纯 `numpy`/`scipy` 可秒级跑通）
- 自绘原理图与数据驱动推导图源文件：[notion/figures/](figures/)（共 14 张原创 SVG：第 1 批 10 张 + 第 2 批 4 张）
- 图片来源与示意数字说明：[figure-sources.md](figure-sources.md)
- 资料缺口登记：[gaps.md](gaps.md)
- 每批自查与外行读者试读修订记录：[self-check.md](self-check.md)
