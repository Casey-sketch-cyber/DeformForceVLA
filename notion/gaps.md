# `literature/` 与项目资料缺口登记（gaps.md）

> 按 `tasks/03-notion-curriculum.md` 总规则第 1 条：**只使用仓库中已核实的内容；发现缺失时登记于本文件，绝不自行编造或脑补。**

## 1. 付费墙文献正文数字缺失（58 篇仅摘要）
- **现状**：任务 01 共核验 154 篇文献，其中 **58 篇**发表于 Elsevier / IEEE / Springer 等付费期刊且无公开 arXiv 预印本，仅核验官方元数据与公开摘要（尤以脉络三 14 篇航空/制造顶刊中的多数论文为典型，如 `Guo et al. Aeronautical Thin-Walled Assembly`、`Wen et al. Composite Fuselage Virtual Assembly`、`Zhang et al. C2AE-Tri Deformation Surrogate`、`Sun et al. CGAN Gap Surrogate`、`Liu et al. Flexible Fixture Optimization`、`Li et al. Thin-Walled Compliance Grinding`、`Xu et al. Dual-Robot Stiffness Matching`）。
- **缺失内容**：这些论文正文中的具体薄壁构件尺寸、残余应力定量数值、FEM 代理误差指标及实验平台详细型号在 `literature/` 中均标记为“未核实”。
- **后续补齐方式**：第 3、4 批由项目所有者通过机构权限下载 PDF 后补齐精读与具体数字。

## 2. 论文开放许可证与 PDF 文件大小核实状态（A 层已补齐，B/C 层留待第 4 批）
- **现状（第 3 批更新）**：`literature/papers.csv` 已新增 `PDF`、`许可证`、`精读层级`、`存放位置` 四列，并已逐篇核实全部 **21 篇 A 层核心论文**的官方版本号、开源协议（CC BY 4.0 / arXiv non-exclusive / RSS Open Access / Elsevier 订阅）、精确体积与 5 MB 分流存放位置（5 篇 $\le 5\text{ MB}$ 英文 PDF + 20 篇中文 PDF 存 Notion 附件；15 篇 $> 5\text{ MB}$ 英文 PDF 存受限 Google 云端硬盘；1 篇付费论文 `Guo et al. 2023` 标 `需机构访问` / `仅官方链接`）。
- **剩余缺口**：B 层（30 篇）与 C 层（103 篇）的具体许可证协议与 PDF 体积留待第 4 批抓取时逐篇核实补齐。

## 3. 仿真器 `Genesis` 未单独入库 `papers.csv`
- **现状**：`literature/05-deformable-simulation.md` 第一节横向对比表列入了开源 GPU 多物理引擎 `Genesis`（`Genesis-Embodied-AI/Genesis`，其特性对比引自 `FLASH` Table I），但 `Genesis` 没有对应的独立论文条目写入 `papers.csv`。
- **本批处理方式**：在 `08 脉络五：可变形体仿真与 Sim-to-Real` 中仅如实引用 `literature/05` 对比表信息，未擅自补充未核实的论文发表年份或跑分数字。

## 4. 项目具体装配场景与真机硬件参数待项目所有者补充
- **现状**：`docs/DECISIONS.md` 与 `docs/PROGRESS.md` 已确认“有真机、以弱刚性构件接触装配为锚点、创新点暂不定稿”，但尚未登记具体零件（尺寸/材质/厚度/变形量级）、配合形式、公差与形变红线、现行工艺痛点、机械臂与六维力传感器型号/量程/底层接口频率，以及真机形变真值测量手段。
- **本批处理方式**：已集中整理至 Notion 第 15 页 `15 待项目所有者回答的问题`，供项目所有者阅读后补充，作为任务 04 创新点讨论输入。

## 5. 6 个目标顶会官方 2027–2028 截稿日期尚未公布
- **现状**：截至 2026-12-06，7 个目标顶会中仅 `RSS 2027` 官方公布了完整日程（且 Stage 1 已截止）；`IROS 2027`、`CoRL 2027`、`NeurIPS 2027`、`ICRA 2028`、`ICLR 2028`、`CVPR 2028` 官方页面均尚未公布下一届截稿日期（另 `IEEE RAS` 日历页因反爬返回 HTTP 403 未打开）。
- **本批处理方式**：在 `16 投稿时间线` 中严格将“官方已公布”与“往年规律参考”分区书写，待官网 CFP 发布后及时更新。

## 6. 关于 C3 备注中 `π0` 是否入库的核查说明
- **核查结果**：任务书 C3 提到“$\pi_0$ 若不在文献库里，在 `notion/gaps.md` 登记并按 C 层格式补一条”。经核查，`$\pi_0$`（2024，`arXiv:2410.24164`，RSS 2025）**已完整收录于 `literature/01-vla-foundations.md` 与 `literature/papers.csv`（核对深度：全文）**，且已归入 `18 文献库` 的 **A 层核心精读**，全部 21 篇 A 层候选均在现有 154 篇文献库内，无缺失。

## 7. 第 3 批 A 层全文精读中发现的原论文缺口与官方代码缺失
- **付费论文（1 篇）**：`Guo et al. Aeronautical Thin-Walled Assembly`（RCIM 2023，`https://doi.org/10.1016/j.rcim.2022.102473`）位于 Elsevier 付费墙后，按规定不绕过付费墙，目前仅基于已核验元数据与公开摘要撰写精读笔记（[2023-Guo-ThinWalled.md](export/papers/2023-Guo-ThinWalled.md)），待项目所有者通过机构权限下载 PDF 后再补齐中文全文与逐节定量数字。
- **未公开源码的 A 层论文**：`VIRDO++`（2022，仅项目页无 GitHub）、`TA-VLA`（2025，论文仅列项目页，源码仓库未在论文正文给出）、`ForceVLA2`（2026，预印本阶段未见完整代码库）等均在对应精读笔记中如实标明“未公开 / 未核实”，并在审稿人局限节记录了各论文原文中核出的具体公式/表格印刷笔误（例如 `SmolVLA` v1 Sec. 3.1 插值与速度场符号差、`Delicate Snap-Fit` 式 (9) 刚度衰减符号写反、`ForceVLA2` Sec. 6 均值笔误、`TA-VLA` 表 2/4 与表 5 基线数字差、`VIRDO++` Eq. (2) 前 $\Phi_o$ 笔误与表 3/正文 16.66 vs 16.19 差异）。
