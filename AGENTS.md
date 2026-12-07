# AGENTS.md：给所有 AI 助手的项目说明

> Codex、Cursor、Claude、Gemini、Grok 等所有 AI 工具在本项目工作前，必须先读完本文件。

## 项目概述
研究项目：DeformForceVLA，面向弱刚性构件接触装配的视觉–力觉–形变融合 VLA 控制。唯一目标是投稿机器人 / 视觉 / 机器学习顶会（CoRL、RSS、ICRA、CVPR、NeurIPS、ICLR 等）。

当前处于 **idea 论证阶段**：仓库里只有方案说明、任务说明和文献调研，没有代码。读者是项目所有者和团队，他们的主业不是机器人学，所以文档要讲清楚、讲透。

## 技术栈
当前全部是 Markdown 文档；图用 Mermaid、SVG 或小型网页。计划中的实验栈（尚未确定，以 `docs/DECISIONS.md` 为准）：SOFA + SofaPython3 仿真，SmolVLA-450M（LeRobot）作为 VLA 底座。

## 环境与命令
- 安装依赖：暂无
- 运行测试：暂无。提交前改为人工检查：链接能打开、表格能正常显示、没有空字段被悄悄删掉。

## 目录结构
- `docs/IDEA.md`：初步 idea（v0，来自方案图）。
- `docs/figures/`：方案图等图片。
- `tasks/`：任务说明，每个任务一个文件。
- `literature/`：文献调研交付物（按脉络分文件）、定向问题回答、搜索记录、审稿人视角分析。
- `notion/`：Notion 学习材料的导出、图源文件、notebook、译文校对记录。
- `scripts/`：论文下载、译文检查等辅助脚本。
- `docs/PROGRESS.md`、`docs/DECISIONS.md`、`docs/ARCHITECTURE.md`：进度、决策、结构。

## 内容规范（文献与分析）
- 文档使用中文，论文标题保留英文原题。
- **不编造**：论文、作者、发表处、数字、截稿日期都必须打开过出处页面；找不到写"未找到"或"未核实"。
- **标明核对深度**：读了全文、只读摘要，还是只见过别人的引用。
- **数字带出处**：写明来自哪篇论文的哪张表或哪一节。
- **"没找到"要留搜索记录**，写进 `literature/search-log.md`。
- **区分事实、判断、未知**，不要混写。
- **不复制论文原文和图片**：用自己的话概括；需要引原话时只引一句并标出处。

## 写论文时
撰写或修改论文时，先阅读并遵守
https://github.com/Casey-sketch-cyber/paperwrite/blob/main/skills/research-paper-story-writing/SKILL.md

## 工作规则（所有 AI 必须遵守）
1. **开始前**：先读 `docs/PROGRESS.md`、`docs/ARCHITECTURE.md`、`docs/DECISIONS.md`，以及自己任务对应的 `tasks/` 文件。
2. **分支与合并**：每个任务新建分支 `<工具名>/<任务简述>`（例如 `gemini/literature-tree`），做完后推送并创建 PR；不能创建 PR 时只推送分支也可以。**不要自己合并到 `main`，也不用等用户**：Claude 会审查，通过就合并，没通过就在 PR 里留言并在 `docs/PROGRESS.md` 的待办里登记原因。开工前先看有没有自己之前被退回的 PR，先把它改完。新任务依赖还没合并的分支时，从那个分支开新分支，并在 PR 说明里写明依赖。不要强制推送，不要改写已推送的历史。
3. **范围**：只改与当前任务相关的文件。别人的文件发现问题，记到自己的交付物里，不要直接改。
4. **只读文件**：`docs/IDEA.md` 和 `docs/figures/idea-v0.png` 记录的是项目所有者的原始 idea，不要修改；对 idea 的批评和改进建议写进自己的交付物。
5. **安全**：不要提交密钥、`.env`、大文件、AI 工具的缓存或对话记录。论文 PDF 不提交到仓库，只放链接。需要登录或授权时停下来让用户本人操作。
6. **验证**：提交前按"环境与命令"里的人工检查过一遍。
7. **结束时**：更新 `docs/PROGRESS.md`（做了什么、没做完什么、遇到的坑）；重要的取舍写进 `docs/DECISIONS.md`。
8. **沟通**：始终用中文回复用户。

## 当前注意事项
- 当前任务是 `tasks/03-notion-curriculum.md`（给 Gemini，分四批）。创新点尚未定稿（见 `docs/DECISIONS.md`），在任务 04 定稿之前不要开始写实验代码或搭仿真。
- `notion/` 目录放 Notion 导出内容、图源文件和 notebook；论文 PDF 与中文全文只放 Notion 和项目所有者的 Google 云端硬盘，不进本仓库（仓库是公开的）。
