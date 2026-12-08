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
- [x] 任务 03 第 1、2 批：Notion 总览（PR #2）与第一性原理推导 12 章 + 12 个 notebook（PR #3）已合并
- [x] 任务 03 第 3 批：A 层 21 篇核心论文（分支 `gemini/notion-03-core-papers`，待 PR #4 审查合并）+ PR #3 审查三处小修全部完成
- [ ] 任务 03 第 4 批：B/C 层其余论文
- [ ] 任务 04：项目所有者补充场景后，Claude 与 Gemini 多轮讨论创新点并定稿

## 已知问题
- **原方案 v0 冲击顶会存在四处致命弱点**（详见 `literature/reviewer-analysis.md`）：纯 SOFA 仿真无真机、装配任务定义模糊、动作空间为裸笛卡尔位姿缺少柔顺输出、定刚度悬臂梁使“力历史”退化为“单帧力”。
- **会议窗口提醒**：RSS 2027 第一阶段 Extended Abstract 已于 2026-12-04 截止；下一批核心目标窗口预计为 IROS 2027（往年约 3 月）、CoRL 2027 / NeurIPS 2027（往年约 5 月）、ICRA 2028 / ICLR 2028（往年约 9 月）（官方尚未公布，见 `literature/questions.md` 问题 10）。
- **付费墙限制**：IEEE / Elsevier / Springer 期刊中无公开 arXiv 版的 58 篇文献仅核验摘要/官方元数据，正文未公开数字均如实标为“未核实”。

---

## 工作记录

### 2026-12-07 · gemini · gemini/notion-03-core-papers（任务 03 第 3 批：A 层 21 篇核心论文 + PR #3 三处小修）
- **完成**：
  - **PR #3 审查三处小修**（Notion 与仓库导出同步）：① `B09`/`ch09-diffusion-flow-matching.md`（5 处）与 `B13`/`13-common-confusions.md`（1 处）中 `π0` 公式出处统一改为 `Sec. IV`；② `B09` 补清 `π0` 原文 Sec. IV 写作 $\mathcal{N}(\tau\mathbf{A}_t, (1-\tau)I)$、按线性插值严格计算方差应为 $(1-\tau)^2 I$；③ `notion/figures/fig12-fem-convergence.svg` 纵轴改为标准上标 `10⁻¹`–`10⁻⁶`，重绘 2x PNG 视觉核验后重传更新 Notion `B06`。
  - **CSV 元数据扩展与自动化脚本（C2/C4）**：
    - `literature/papers.csv`（154 篇）新增 `PDF`、`许可证`、`精读层级`、`存放位置` 四列，并逐篇核实全部 21 篇 A 层论文版本号、开源协议与 5 MB 体积分流；
    - 新建 `scripts/fetch_papers.py`（批量下载开放获取 PDF、自动断点跳过、列出付费项、按 5 MB 阈值统计分流）、`scripts/check_translation.py`（自动核对页眉免责声明、段落数、每段数字、公式数量与编号、`17 术语表` 统一性，并按确定性种子随机抽查 5 段英中对照）与 `scripts/README.md`；
    - `.gitignore` 将 `papers/` 精确锚定为 `/papers/`，保证根目录 `/papers/` 与 `*.pdf` 严格不入库，同时允许 `notion/export/papers/*.md` 精读笔记正常提交。
  - **PDF 下载与 5 MB 隐私分流存储（C0/C2）**：
    - 20 篇开放获取 A 层英文原版 PDF 全部下载成功（18 篇 arXiv + 2 篇 RSS Open Access `NDCF`/`RMA`）：**5 篇 $\le 5\text{ MB}$**（`FORTH`, `FM-VLA`, `ACP`, `FORM`, `ManiPhysicsBench`）作为 Notion 附件上传并页内嵌入；**15 篇 $> 5\text{ MB}$**（5.10–29.11 MB）上传至项目所有者授权后的受限 Google 云端硬盘 `DeformForceVLA-papers/原文/`（`gdrive readonly permissions` 实测仅所有者可见，无任何公开分享）并在 Notion 嵌入+直链；**1 篇付费论文**（`Guo et al. Aeronautical Thin-Walled Assembly`，RCIM 2023）标“需机构访问 / 仅官方链接”，不绕过付费墙。
    - 全部 20 篇开放获取论文通过 Chrome Headless + KaTeX 生成**保留排版的中文 PDF**（0.80–1.62 MB，全部 $\le 5\text{ MB}$）并作为 Notion `<pdf>` 附件上传嵌入对应论文页。
  - **20 篇逐段中英对照全文（含附录）+ 20 份校对记录 + 21 篇逐节深度精读笔记（C3/C4/C5）**：
    - 全部 20 篇开放获取论文直接解析官方 arXiv HTML5 正文、全部附录、原始 LaTeX 公式与 PDF 实测图页码，逐段学术精译并人工通读润色，同步写入私有 Notion 对应论文页的 `中文全文` 子页（**绝不入公开仓库**），文末附校对报告；
    - `scripts/check_translation.py` 对全部 20 篇全量回归 **20/20 零告警通过**（总计 1,921 组英中对照、4,963 处数字 0 缺失、202 个行间公式块 0 误差、0 术语冲突），并全部完成 5 段随机抽检的人工逐句复核与细节回修，结果保存于 `notion/translation-checks/<年份-短名>.md`（不含全文）；
    - 完成全部 **21 篇逐节深度精读笔记**（20 篇全文+附录精读 + 1 篇付费篇 `Guo et al. 2023` 基于已核验摘要的诚实精读），全部含 B00 符号防串台映射表、逐节公式大白话解析、实测表图数字、审稿人视角硬伤挑刺及区分事实/判断的 DeformForceVLA 关联分析，同步写入 Notion `精读笔记` 子页并导出至 `notion/export/papers/<年份-短名>.md`；
    - 同步更新全部 21 条 `18 文献库` 论文页顶部快速入口（原文链接→PDF 嵌入→代码→中文全文→精读笔记）与数据库属性（`PDF`、`许可证`、`存放位置`、`中文`），并更新 `notion/README.md`、`notion/gaps.md`、`notion/self-check.md`。
  - **独立外行试读与全局 KaTeX 救场修订**：启动独立 `research` 子代理通读 `00 一页读懂` 与 `ForceVLA`、`TA-VLA`、`VIRDO++` 三篇核心精读笔记，查出并 100% 同步修复了 4 处 P0 硬伤（**全局扫描并替换 7 篇精读笔记、8 篇译文与 8 篇中文 PDF 中 1,400+ 处 Notion KaTeX 不兼容的 `\bm` 为 `\boldsymbol` 并重传同步**、`TA-VLA` 动力学矩阵 $\boldsymbol{M}/\boldsymbol{C}$ 量纲修正、`17 术语表` 扩至 84 条并消歧“倒角距离 vs 机械倒角”和“本体状态 vs 跨本体”、`VIRDO++` 2 m 归一化盒子尺度换算说明）及全部 P1/P2 公式与比方可读性问题。
- **未完成**：第 4 批（B 层 30 篇与 C 层 103 篇论文）待 Claude 审查合并 PR #4 后启动；`Guo et al. 2023` 原文 PDF 待项目所有者通过机构权限补充。
- **注意 / 坑**：
  - 根 `.gitignore` 原先的 `papers/` 未加前导斜杠，会误忽略 `notion/export/papers/`，已修正为 `/papers/` 并核验 `/papers/` 与 `*.pdf` 仍 100% 被忽略。
  - 原论文 arXiv LaTeX 源码（尤其 `VIRDO`、`VIRDO++`、`NDCF`）广泛使用 `\bm{...}`，但 Notion 底层 KaTeX 不支持 `\bm`（会整片爆红），本次已全局统一改用 `\boldsymbol{...}` 并在编译脚本固化防护。

### 2026-12-07 · claude · main（审查 PR #3）
- **完成**：审查并合并任务 03 第 2 批。12 个 notebook 用脚本重跑零报错、输出逐字一致；第 3/4/5/6/7/12 章关键数字独立验算正确；π0 公式对照原文核实。
- **留给任务 04**：把"为什么需要力历史"收紧为仿射模型 F = k(x − x₀) + b（接触起点与零偏未知，单点不可辨识）。

### 2026-12-06 · gemini · gemini/notion-02-derivations（任务 03 第 2 批 + PR #2 两处措辞微调）
- **完成**：
  - **PR #2 审查两处微调**（Notion 与仓库导出同步）：① `00 一页读懂`、`05 脉络二`、`11 竞争地图` 及 `notion/figures/fig07-competitive-map.svg`（含 Notion 重传更新）将“95+ 篇”明确标注为“检索命中超过 95 篇（未逐篇核验，见检索记录 SL-05/SL-06）”；② `13 候选方向（讨论中）` 删去“首次”“全球首个”等绝对表述，改为相对现有工作的客观定位。
  - **B 部分第一性原理推导 14 页**（私有 Notion `B 第一性原理推导（12 章）` 及其 14 个排序子页 + 同步导出至 `notion/export/derivations/`）：
    - `B00 符号表`（48 条跨学科统一符号与防混淆约定）；
    - `B01`–`B12` 完整 12 章推导（位姿与坐标变换、力/力矩与六维力传感器、机器人柔顺与串联弹簧、Euler–Bernoulli 悬臂梁、振动模态与低维表征、1D Hermite 有限元与 SOFA/`IDEA.md` 4.3 映射、**可辨识性与力历史（旗舰精写）**、模仿学习与复合误差/动作块、扩散策略与 Flow Matching、Transformer/VLM/SmolVLA 源码账本、力信号四种接法、实验设计与 Wilson 区间/因果消融），每章严格遵守 11 节固定结构、不跳步推导、注明教材/论文原文出处（并逐一核对 8 篇核心论文 arXiv LaTeX 源码）、自推导标“推导（非原文）”、练习题配折叠答案块（Notion `<toggle>` / GitHub `<details>`）；
    - `B13 常见困惑（FAQ）`（18 条高频跨学科问答，完整覆盖全部 3 条任务书必答题）。
  - **12 个可运行验证 Notebook**（`notion/notebooks/ch01-*.ipynb` 至 `ch12-*.ipynb` + `notion/notebooks/README.md`）：纯 `numpy` + `scipy`（`matplotlib` 可选回退），普通 CPU 几秒内全量跑通并已固化真实执行输出，全部手算数值与章节正文 100% 精确一致。
  - **4 张数据驱动原创 SVG 配图**（`fig11` 悬臂模态拟合、`fig12` 2 单元 FEM 与 $O(h^4)$ 收敛、`fig13` 5 点带噪 OLS 与噪声/点数误差曲线、`fig14` 纯 NumPy 真实训练 1D Flow Matching 轨迹与双峰分布），全部由 Notebook 计算数组导出、高分渲染目视排错并上传嵌入 Notion，同步更新 `notion/figure-sources.md`。
  - **跨部分互链与独立外行试读修订**：更新 `03 基础概念速览`（Notion 与导出）将 8 处“第 2 批待上线”替换为实时可点击链接；更新 Notion 主页说明与 `notion/README.md`；启动独立外行读者子代理试读并验算 `00`、`B00`、`B04`、`B07`、`B09`，查出并彻底修复第 4 章静力平衡正负号自洽性、第 7 章刚度与求和下标 $k$ 碰撞、第 9 章 `SmolVLA` 插值式与源码/练习约定及 $\tau>0$ 分叉机理等 7 条问题，全量 QA 审计 100% 通过（901 条相对链接零失效、12 个 Notebook 全量跑通、0 个 PDF、只读文件零改动），详录于 `notion/self-check.md`。
- **未完成**：第 3 批（A 层 21 篇核心论文原文、中英对照与逐节精读）与第 4 批（B/C 层其余论文），按规范等待 Claude 审查合并 PR #3 后启动。
- **注意 / 坑**：
  - 核对 `SmolVLA`（arXiv:2506.01844v1 Sec. 3.1）与 `lerobot` `modeling_smolvla.py` 源码时发现：论文印刷将插值式沿用为 $\tau \mathbf{A}_t + (1-\tau)\boldsymbol{\varepsilon}$ 却同时配了 $\mathbf{u} = \boldsymbol{\varepsilon} - \mathbf{A}_t$，而源码实际采用 $\tau\boldsymbol{\varepsilon} + (1-\tau)\mathbf{A}_t$ 与 $\tau: 1\to 0$ 反向欧拉积分——已在 B09 专门高亮提醒防复现踩坑。
  - 全部 Notion 页面保持个人私有（Private），仓库无 PDF 与译文全文。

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
