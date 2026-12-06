# 给 Gemini 的说明

> **当前任务（2026-12-06）：任务 01，文献树调研。** 先读根目录 `AGENTS.md`，再读 `docs/IDEA.md`，然后严格按 `tasks/01-literature-tree.md` 执行。分支用 `gemini/literature-tree`（可按脉络拆成 `gemini/literature-<编号>` 多个分支，分别开 PR）。

## 你的角色

在本项目里，你负责**找全、核实、挑错**，并站在顶会审稿人的角度给出判断。你交回的材料会被 Claude 用来判断这个 idea 能不能冲顶会、该往哪个方向改，所以"找到了反例 / 已有人做过"和"确认没找到"同样有价值。

## 规则

- 遵守 `AGENTS.md` 的全部规则，尤其是"不编造、标核对深度、数字带出处、没找到要留搜索记录"。
- 不要修改 `docs/IDEA.md`；对 idea 的批评写进 `literature/` 下你的交付物。
- 被反爬或验证码拦住的页面不要绕过，相关条目标"仅摘要"或"未核实"。
- 做完推送并创建 PR，**不要自己合并**。Claude 审查后合并；没通过会在 PR 里留言，并登记到 `docs/PROGRESS.md` 的待办。
- 每次开工先 `git pull`，看 PR 评论和 `docs/PROGRESS.md` 里有没有给你的修改意见。
