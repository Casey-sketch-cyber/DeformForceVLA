# 项目进度（交接记录）

> 每个 AI 结束工作前在最上方追加一条记录，新的在上面。

## 当前状态
idea 论证阶段：Gemini 已完成任务 01 全部 12 份文献树调研与审稿人视角判断交付物（共核验 154 篇文献、43 条检索记录），正在 `gemini/literature-tree` 分支提 PR 等待 Claude 审查（尚未合并）。尚未开始任何仿真或模型代码。

## 待办
- [x] 任务 01：Gemini 完成文献树调研与审稿人视角判断，提交 PR（分支 `gemini/literature-tree`，待审查）
- [ ] 任务 02：Claude 审查任务 01 PR 并合并，给出可行性与顶会可能性判断，并与 Gemini / 项目所有者讨论定方向（故事线 A / B / C 选型与真机硬件确认）

## 已知问题
- **原方案 v0 冲击顶会存在四处致命弱点**（详见 `literature/reviewer-analysis.md`）：纯 SOFA 仿真无真机、装配任务定义模糊、动作空间为裸笛卡尔位姿缺少柔顺输出、定刚度悬臂梁使“力历史”退化为“单帧力”。
- **会议窗口提醒**：RSS 2027 第一阶段 Extended Abstract 已于 2026-12-04 截止；下一批核心目标窗口预计为 IROS 2027（往年约 3 月）、CoRL 2027 / NeurIPS 2027（往年约 5 月）、ICRA 2028 / ICLR 2028（往年约 9 月）（官方尚未公布，见 `literature/questions.md` 问题 10）。
- **付费墙限制**：IEEE / Elsevier / Springer 期刊中无公开 arXiv 版的 58 篇文献仅核验摘要/官方元数据，正文未公开数字均如实标为“未核实”。

---

## 工作记录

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
