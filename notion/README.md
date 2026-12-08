# DeformForceVLA Notion 学习材料总索引（第 1 + 2 + 3 批）

> **当前进度**：
> - **第 1 批（已合并 PR #2）**：A 部分总览页面 `00`–`17` + `18 文献库`（154 篇）+ 10 张原创 SVG 原理图。
> - **第 2 批（已合并 PR #3）**：B 部分第一性原理推导 12 章（`B01`–`B12`）+ `B00 符号表` + `B13 常见困惑（FAQ）` + 12 个已跑通验证的 Jupyter Notebook + 4 张数据驱动 SVG 推导配图。
> - **第 3 批（当前分支 `gemini/notion-03-core-papers`）**：C 部分 **21 篇 A 层核心论文**（20 篇开放获取论文逐段中英对照全文含附录 + 20 篇保留排版中文 PDF + 20 份自动与 5 段人工抽检记录 + 21 篇逐节深度精读笔记；1 篇 Elsevier 付费论文 `Guo et al. 2023` 标“需机构访问”并基于已核验摘要写精读笔记），更新 `literature/papers.csv` 4 列、新建 `scripts/fetch_papers.py` 与 `scripts/check_translation.py`，并顺手修复 PR #3 审查的三处小问题（`B09`/`B13` π0 节号 `Sec. IV`、`B09` 方差说明、`fig12` 纵轴上标）。
> - **后续规划**：第 4 批（B 层 30 篇与 C 层 103 篇论文）将在本批 PR #4 经 Claude 审查合并后推进。

## Notion 与 Google 云端硬盘访问与隐私设置

- **Notion 总页面**：[`DeformForceVLA`](https://app.notion.com/p/42f0e3342e6f8156a48dd6fb487fd767)
- **B 部分推导总页**：[`B 第一性原理推导（12 章）`](https://app.notion.com/p/42f0e3342e6f81d78cadcdaa8d888e44)
- **文献库数据库**：[`18 文献库`](https://app.notion.com/p/42f0e3342e6f815bbc76f212975b361b)（含 3 个预设视图：`按脉络分组`、`A 层核心精读（21 篇）`、`精读层级看板`）
- **Google 云端硬盘受限目录**（存放 15 篇 `> 5 MB` 英文原版 PDF）：`DeformForceVLA-papers/`（[根目录](https://drive.google.com/drive/folders/19_bNyTn1QnPxrk_TFmNDJCgSnpTzeZeu) ｜ [原文/](https://drive.google.com/drive/folders/10L5fJ534auvA3qEqNJDiORgYQ8IT653z) ｜ [中文版/](https://drive.google.com/drive/folders/16FIFMPL3OArWFVWGnlMrQ5Aj_FFbJBOb)），权限已核查为严格 **受限（仅所有者可见，无 anyone/公开链接）**。
- **隐私与版权红线**：
  - Notion 全站保持 **个人私有（Private）**，未开启公开分享或发布到网页；
  - 本公开 GitHub 仓库**零 `.pdf` 文件、零译文全文**（根目录 `/papers/` 与 `*.pdf` 已由 `.gitignore` 忽略）；仓库内仅存放公开清单（`literature/papers.csv`）、脚本（`scripts/`）、自动检查与 5 段抽检记录（`notion/translation-checks/`）以及原创逐节精读笔记（`notion/export/papers/`）。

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
| 17 | 17 术语表 | https://app.notion.com/p/42f0e3342e6f8188bdb3df4b5ae1481c | [17-glossary.md](export/17-glossary.md) | 84 个跨学科核心术语白话统一译法与章节索引（第 3 批扩充 10 条） |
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

## C 部分：A 层 21 篇核心论文（第 3 批）

> 每条 `18 文献库` A 层论文页顶部均按 C1 规范依次排布：**原文链接 → PDF（≤5 MB 英文原版与全部 20 篇保留排版中文 PDF 为 Notion 页内 `<pdf>` 附件；>5 MB 的 15 篇英文原版通过受限 Google 云端硬盘嵌入块与直链访问）→ 代码 → 中文全文（子页面，含附录与末尾校对记录）→ 精读笔记（子页面，同步导出至 `notion/export/papers/`）**。

| 序号 | 论文（Notion 论文页） | 年份 | 原版 PDF 体积与存放 | Notion 中文全文 | 逐节精读笔记（Notion / 仓库） | 译文校对记录（仓库） |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | [SmolVLA](https://app.notion.com/p/42f0e3342e6f814591d1fd9cba6af58e) | 2025 | 8.51 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f8142a4c7ea07d792a229) | [Notion](https://app.notion.com/p/4300e3342e6f810e9f53c3436630e979) / [2025-SmolVLA.md](export/papers/2025-SmolVLA.md) | [2025-SmolVLA.md](translation-checks/2025-SmolVLA.md) |
| 02 | [π0](https://app.notion.com/p/42f0e3342e6f81b9add3e609cda5fd5f) | 2024 | 7.53 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f8178a115e8f08fdc8ed7) | [Notion](https://app.notion.com/p/4300e3342e6f81af9020e0fc84caf3a2) / [2024-pi0.md](export/papers/2024-pi0.md) | [2024-pi0.md](translation-checks/2024-pi0.md) |
| 03 | [Diffusion Policy](https://app.notion.com/p/42f0e3342e6f81deaaa8caba106eeb5f) | 2023 | 5.91 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f8196a488f4fd3d18e5b9) | [Notion](https://app.notion.com/p/4300e3342e6f81f3918bf3644b1d3c2c) / [2023-Diffusion-Policy.md](export/papers/2023-Diffusion-Policy.md) | [2023-Diffusion-Policy.md](translation-checks/2023-Diffusion-Policy.md) |
| 04 | [FORTH](https://app.notion.com/p/42f0e3342e6f812e8e16ebdac27225b8) | 2026 | 2.17 MB（Notion 附件） | [中文全文](https://app.notion.com/p/4300e3342e6f814f8877eec68b413888) | [Notion](https://app.notion.com/p/4300e3342e6f814e8097d9902310db28) / [2026-FORTH.md](export/papers/2026-FORTH.md) | [2026-FORTH.md](translation-checks/2026-FORTH.md) |
| 05 | [TacInno](https://app.notion.com/p/42f0e3342e6f81de98e8df1e9ce5f9d4) | 2026 | 11.13 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f8143ba82c652e5c26c0b) | [Notion](https://app.notion.com/p/4300e3342e6f819a87fdce116569da6a) / [2026-TacInno.md](export/papers/2026-TacInno.md) | [2026-TacInno.md](translation-checks/2026-TacInno.md) |
| 06 | [CompVLA](https://app.notion.com/p/42f0e3342e6f8112bdd3f0a0bd0aa29c) | 2026 | 11.90 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f81ae83a7c0d0f9327b54) | [Notion](https://app.notion.com/p/4300e3342e6f8136a8e8f175adeeda93) / [2026-CompVLA.md](export/papers/2026-CompVLA.md) | [2026-CompVLA.md](translation-checks/2026-CompVLA.md) |
| 07 | [FM-VLA](https://app.notion.com/p/42f0e3342e6f8171bea6f233338702ec) | 2026 | 2.23 MB（Notion 附件） | [中文全文](https://app.notion.com/p/4300e3342e6f81fcb9b0e255a8cbb741) | [Notion](https://app.notion.com/p/4300e3342e6f81d4a157cd526c5330f9) / [2026-FM-VLA.md](export/papers/2026-FM-VLA.md) | [2026-FM-VLA.md](translation-checks/2026-FM-VLA.md) |
| 08 | [ForceVLA2](https://app.notion.com/p/42f0e3342e6f81149df6ca305f13c6ed) | 2026 | 6.89 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f8148acf7d5e803de8123) | [Notion](https://app.notion.com/p/4300e3342e6f8196a9dfcb1e3f38e107) / [2026-ForceVLA2.md](export/papers/2026-ForceVLA2.md) | [2026-ForceVLA2.md](translation-checks/2026-ForceVLA2.md) |
| 09 | [TA-VLA](https://app.notion.com/p/42f0e3342e6f81b89625cbf3b1221f7d) | 2025 | 5.10 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f814ab1d2d380f844862e) | [Notion](https://app.notion.com/p/4300e3342e6f811dac43f5d58d3e25f4) / [2025-TA-VLA.md](export/papers/2025-TA-VLA.md) | [2025-TA-VLA.md](translation-checks/2025-TA-VLA.md) |
| 10 | [ForceVLA](https://app.notion.com/p/42f0e3342e6f8157a2caf9b236017feb) | 2025 | 9.83 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f8159bbeeeb7fad7150b0) | [Notion](https://app.notion.com/p/4300e3342e6f8127a312d4a2d80f88d4) / [2025-ForceVLA.md](export/papers/2025-ForceVLA.md) | [2025-ForceVLA.md](translation-checks/2025-ForceVLA.md) |
| 11 | [Reactive Diffusion Policy / RDP](https://app.notion.com/p/42f0e3342e6f818ea3c3d66233ef6643) | 2025 | 6.08 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f8157805bf4b847d597cf) | [Notion](https://app.notion.com/p/4300e3342e6f817e80c5c5297b71e9dd) / [2025-RDP.md](export/papers/2025-RDP.md) | [2025-RDP.md](translation-checks/2025-RDP.md) |
| 12 | [Adaptive Compliance Policy / ACP](https://app.notion.com/p/42f0e3342e6f811ebbc7e9840e1ac50b) | 2024 / 2025 | 3.37 MB（Notion 附件） | [中文全文](https://app.notion.com/p/4300e3342e6f8190a99ed9c3c0938837) | [Notion](https://app.notion.com/p/4300e3342e6f81c3a367ed25b7acb4ec) / [2024-ACP.md](export/papers/2024-ACP.md) | [2024-ACP.md](translation-checks/2024-ACP.md) |
| 13 | [FORM](https://app.notion.com/p/42f0e3342e6f8180a0dbdc26d614bc19) | 2026 | 3.14 MB（Notion 附件） | [中文全文](https://app.notion.com/p/4300e3342e6f81949c5deb1d45dedacd) | [Notion](https://app.notion.com/p/4300e3342e6f8130b646ccab5d21141f) / [2026-FORM.md](export/papers/2026-FORM.md) | [2026-FORM.md](translation-checks/2026-FORM.md) |
| 14 | [Delicate Snap-Fit Dual-Arm](https://app.notion.com/p/42f0e3342e6f81aaa52cd4b94f8a0244) | 2025 | 8.91 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f81ec9a68f1b096f1b830) | [Notion](https://app.notion.com/p/4300e3342e6f81a29c0fc464911b819e) / [2025-Delicate-Snap-Fit.md](export/papers/2025-Delicate-Snap-Fit.md) | [2025-Delicate-Snap-Fit.md](translation-checks/2025-Delicate-Snap-Fit.md) |
| 15 | [Guo et al. Aeronautical Thin-Walled Assembly](https://app.notion.com/p/42f0e3342e6f81949e9efde5829fc0b0) | 2023 | 需机构访问（仅官方链接） | 需机构访问 | [Notion](https://app.notion.com/p/4300e3342e6f81c9911ef2e430d53dca) / [2023-Guo-ThinWalled.md](export/papers/2023-Guo-ThinWalled.md) | — |
| 16 | [NDCF](https://app.notion.com/p/42f0e3342e6f81b88c37f71daa5bf6fb) | 2023 | 5.45 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f81d79783d3e21cb21724) | [Notion](https://app.notion.com/p/4300e3342e6f81d8bd6fde499eeabb32) / [2023-NDCF.md](export/papers/2023-NDCF.md) | [2023-NDCF.md](translation-checks/2023-NDCF.md) |
| 17 | [VIRDO++](https://app.notion.com/p/42f0e3342e6f813bbefaf72b08ecb299) | 2022 | 29.11 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f819f984dc8f4a3a235aa) | [Notion](https://app.notion.com/p/4300e3342e6f81ddb779e359b5ac2dd7) / [2022-VIRDO-pp.md](export/papers/2022-VIRDO-pp.md) | [2022-VIRDO-pp.md](translation-checks/2022-VIRDO-pp.md) |
| 18 | [VIRDO](https://app.notion.com/p/42f0e3342e6f81ffa5c0c452d7891be6) | 2022 | 5.65 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f81079c4de6fedaeeac98) | [Notion](https://app.notion.com/p/4300e3342e6f81879eb3c1a5159d17cd) / [2022-VIRDO.md](export/papers/2022-VIRDO.md) | [2022-VIRDO.md](translation-checks/2022-VIRDO.md) |
| 19 | [ManiPhysicsBench](https://app.notion.com/p/42f0e3342e6f811a994ec12971bec1d4) | 2026 | 2.17 MB（Notion 附件） | [中文全文](https://app.notion.com/p/4300e3342e6f81b5bd04ea0be75ba52f) | [Notion](https://app.notion.com/p/4300e3342e6f81d8bc43d0c591275ffc) / [2026-ManiPhysicsBench.md](export/papers/2026-ManiPhysicsBench.md) | [2026-ManiPhysicsBench.md](translation-checks/2026-ManiPhysicsBench.md) |
| 20 | [LapGym / sofa_env](https://app.notion.com/p/42f0e3342e6f8100a276e92245afde71) | 2023 | 19.46 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f81bc8448d1f194a2964e) | [Notion](https://app.notion.com/p/4300e3342e6f81a98276d824eb4ad299) / [2023-LapGym.md](export/papers/2023-LapGym.md) | [2023-LapGym.md](translation-checks/2023-LapGym.md) |
| 21 | [RMA](https://app.notion.com/p/42f0e3342e6f8100b00ac06f01af2430) | 2021 | 15.21 MB（Google 云端硬盘） | [中文全文](https://app.notion.com/p/4300e3342e6f811fb7e5d5d187203672) | [Notion](https://app.notion.com/p/4300e3342e6f815abeb6cba1f9791e5d) / [2021-RMA.md](export/papers/2021-RMA.md) | [2021-RMA.md](translation-checks/2021-RMA.md) |

---

## 其他配套文件

- 论文下载与译文自动校对脚本：[scripts/README.md](../scripts/README.md)（`fetch_papers.py`、`check_translation.py`）
- A 层 20 篇译文自动检查与 5 段随机人工抽检记录：[notion/translation-checks/](translation-checks/)（不含全文）
- A 层 21 篇原创逐节精读笔记导出：[notion/export/papers/](export/papers/)
- 配套可执行 Jupyter Notebooks 与安装说明：[notion/notebooks/README.md](notebooks/README.md)（12 个 notebook，纯 `numpy`/`scipy` 可秒级跑通）
- 自绘原理图与数据驱动推导图源文件：[notion/figures/](figures/)（共 14 张原创 SVG）
- 图片来源与示意数字说明：[figure-sources.md](figure-sources.md)
- 资料缺口登记：[gaps.md](gaps.md)
- 每批自查与外行读者试读修订记录：[self-check.md](self-check.md)
