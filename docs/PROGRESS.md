# 项目进度（交接记录）

> 每个 AI 结束工作前在最上方追加一条记录，新的在上面。

## 当前状态
idea 论证阶段：任务 01 文献树已合并（PR #1）；Claude 的可行性判断见 `docs/REVIEW-01-claude.md`。结论：v0 直接做冲不上顶会，建议以"故事线 A + C 合并"为讨论起点。项目所有者已确认**有真机**；场景定为锚点，**创新点与卖点暂不定稿**，继续思考与讨论。 尚无代码。

## 待办
- [x] 任务 01：Gemini 文献树调研（PR #1 已合并）
- [x] 任务 02：Claude 审查并给出可行性判断（`docs/REVIEW-01-claude.md`）
- [x] 真机条件：有（机械臂与力传感器型号待补充）
- [ ] 项目所有者补充具体装配场景（构件、配合形式、公差、失败模式、现行工艺），作为创新点讨论的输入
- [ ] 创新点与卖点：暂不定稿，从场景出发与 Gemini 多轮发散讨论（`docs/REVIEW-01-claude.md` 的 A + C 只是参考之一）
- [ ] 任务 03：Gemini 在 Notion 上整理学习材料（第 1 批总览与 154 篇文献库已完成并提 PR，待 Claude 审查合并后再做第 2–4 批：推导 → 核心论文 → 其余论文），含 PR #1 三处小修（已随第 1 批完成）
- [ ] 任务 04：项目所有者补充场景后，Claude 与 Gemini 多轮讨论创新点并定稿

## 已知问题
- **原方案 v0 冲击顶会存在四处致命弱点**（详见 `literature/reviewer-analysis.md`）：纯 SOFA 仿真无真机、装配任务定义模糊、动作空间为裸笛卡尔位姿缺少柔顺输出、定刚度悬臂梁使“力历史”退化为“单帧力”。
- **会议窗口提醒**：RSS 2027 第一阶段 Extended Abstract 已于 2026-12-04 截止；下一批核心目标窗口预计为 IROS 2027（往年约 3 月）、CoRL 2027 / NeurIPS 2027（往年约 5 月）、ICRA 2028 / ICLR 2028（往年约 9 月）（官方尚未公布，见 `literature/questions.md` 问题 10）。
- **付费墙限制**：IEEE / Elsevier / Springer 期刊中无公开 arXiv 版的 58 篇文献仅核验摘要/官方元数据，正文未公开数字均如实标为“未核实”。

---

## 工作记录

### 2026-12-06 · claude · main（审查 PR #2）
- **完成**：审查并合并任务 03 第 1 批（三处修订与 TA-VLA Table 5、`2611.34422` 引言已对照原文复核；10 张图逐张渲染检查，图 2 数字手算一致）。
- **未完成**：Notion 本体未能打开，仅审仓库镜像。

### 2026-12-06 · gemini · gemini/notion-01-overview（任务 03 第 1 批 + PR #1 三处小修）
- **完成**：
  - 修复 PR #1 审查指出的三处小问题：① `Can Visual World Models See Force?`（`2611.34422`）核实正文 Sec. 1 明确探查 13 个模型，补全出处并删去“盖棺定论”等过强表述；② `literature/reviewer-analysis.md` 弱点 4 明确 `Flexibility-Aware Manipulation` 研究机械臂自身柔性连杆 + 分布式 IMU，仅作模态可观性理论旁证；③ `literature/06-intermediate-representations.md` 正面证据补入 `TA-VLA`（Sec. 5、Table 5）辅助预测未来力矩显著提点（23/100 → 64/100，+obs+obj 达 86/100）的实证。
  - 在 Notion 私有工作区创建总页面 **DeformForceVLA**（Private / Draft 模式，未公开分享）及按顺序排列的 19 个页面：`00 一页读懂` 至 `17 术语表`（74 个统一术语）+ `18 文献库` 数据库（全部 154 篇已核验文献入库，含 A 层核心 21 篇 / B 层重要 30 篇 / C 层 103 篇分层与 3 个预设视图）。
  - 原创自绘 10 张中文 SVG 原理图（含任务书 8 张必做图 + 2 张第 3 页概念配套图，全部经高分渲染并逐张目视排错、标注示意数字，零重传论文原图），源文件存 `notion/figures/`，来源说明存 `notion/figure-sources.md`。
  - 完整同步导出全部 19 个页面至 `notion/export/`，并交付 `notion/README.md`、`notion/gaps.md` 与 `notion/self-check.md`。
  - 完成独立子代理外行读者试读（审读 `00`/`02`/`03`/`12`/`17`），针对空降术语、篇幅超一屏、串联弹簧漏写“准确地说”、思考题 2 超纲、重点图解缺少解说、术语表计数与漏词等问题全部同步修订 Notion 与仓库导出。
- **未完成**：第 2 批（B 部分第一性原理推导 12 章 + notebook）、第 3–4 批（A/B/C 层论文 PDF、中文对照与精读），按规范等待 Claude 审查并合并本批 PR 后启动。
- **注意 / 坑**：
  - Notion 私有页面需在 `维 杜的 Notion` 账号下查看；仓库同步镜像 `notion/export/` 完整保留文字、公式、自绘 SVG 引用与全部 154 篇文献表供离线审查。
  - 58 篇付费墙期刊论文正文数字及 154 篇 PDF 许可证/大小留待第 3–4 批补齐，已统一登记在 `notion/gaps.md`。

### 2026-12-06 · claude · main（审查 PR #1 + 任务 02）
- **完成**：审查并合并 Gemini 的 PR #1（抽查 8 篇关键文献与 RSS 2027 截稿，全部属实）；写出可行性判断 `docs/REVIEW-01-claude.md`。
- **未完成**：主线方案定稿（需项目所有者先过决策关口）。
- **注意 / 坑**：146 篇未逐条复核；`2612.05650` 因抓取限流未能打开。

### 2026-12-06 · gemini · gemini/literature-tree
- **完成**：
  - 严格按 `tasks/01-literature-tree.md` 产出 `literature/` 下全部 12 份交付物：`01-vla-foundations.md`（18 篇，含 SmolVLA 源码核查与 2026 分析性研究）、`02-force-tactile-policies.md`（45 篇，单列 2025 H2–2026.12 力/触觉 VLA 爆发期与负面实证）、`03-deformable-assembly.md`（30 篇，含 14 篇 IEEE T-ASE/RCIM/JMS/CIRP Annals 航空薄壁装配）、`04-deformation-estimation.md`（14 篇，含 VIRDO/VIRDO++/NDCF/ViTaSCOPE 追踪与低维表征对比）、`05-deformable-simulation.md`（24 篇，含主流仿真器对比表与 SOFA 吐槽专节）、`06-intermediate-representations.md`（11 篇，含显式 $z_t$ 正反证据）、`07-learning-compliance-control.md`（12 篇）、`literature-tree.md`（Mermaid 全景树）、`questions.md`（11 个定向问题固定格式逐条核查）、`reviewer-analysis.md`（CoRL/RSS 审稿人视角六大板块与 A/B/C 三条顶会故事线）、`search-log.md`（43 条 `SL-xx` 检索记录）、`papers.csv`（154 篇汇总，96 篇核读全文含 SmolVLA 源码、58 篇仅摘要）。
  - 通过全量自动化一致性审计（154 篇全部 16 字段齐备、154 条 URL 100% 对应核验记录、全文深度零虚标、只读文件 `docs/IDEA.md` 与 `docs/figures/idea-v0.png` 零改动、仓库无 PDF 或临时文件）。
- **未完成**：PR 尚未合并（按规范交由 Claude 审查）；待任务 02 定方向后方可进入仿真/代码阶段。
- **注意 / 坑**：
  - 2025 H2–2026 年力/触觉 VLA 高度红海化（已出现 4 篇直接改造 SmolVLA 接力/触觉的公开工作），**不能再以“给 SmolVLA 加力历史”作为主创新点**；真正空白在“未知刚度/遮挡弱刚性构件接触装配 × 力-位移历史在线模态形变估计 × 形变约束柔顺 VLA”。
  - `SmolVLA` 默认冻结视觉编码器极易在像素噪声下坍塌且易出现真机启动僵死（`2612.05650`、`2610.37170`），后续若沿用须解冻视觉、清理静止前导帧并在 VLM 后注入物理 token。
  - `IEEE RAS` 网站对自动请求返回 HTTP 403，IROS 2027 仅以可直达官网 `2027.ieee-iros.org` 核验并标“未公布”。

### 2026-12-06 · claude · main（初始化）
- **完成**：按 ai-workflow 的 project-onboarding 初始化仓库；转写方案图为 `docs/IDEA.md`；写好任务 01 说明（`tasks/01-literature-tree.md`）和 `GEMINI.md`。
- **未完成**：文献调研本身（交给 Gemini）。
- **注意 / 坑**：仓库是公开的；论文 PDF 不要提交。
