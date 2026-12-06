# 架构说明

## 目录结构
```
AGENTS.md            所有 AI 的说明书
GEMINI.md            给 Gemini 的当前任务入口
CLAUDE.md            指向 AGENTS.md
docs/
  IDEA.md            初步 idea v0（只读）
  figures/idea-v0.png  原始方案图（只读）
  PROGRESS.md / DECISIONS.md / ARCHITECTURE.md
tasks/               任务说明
literature/          文献调研交付物
```

## 模块职责
| 模块 / 目录 | 职责 | 主要入口 |
|---|---|---|
| docs/ | idea、进度、决策 | `docs/IDEA.md` |
| tasks/ | 分给各 AI 的任务 | `tasks/README.md` |
| literature/ | 文献树与审稿人视角分析 | `tasks/01-literature-tree.md` 定义的文件 |

## 数据流
目前没有代码。计划中的实验流程见 `docs/IDEA.md` 第 3–6 节，确定后在此补充。

## 待补充
- 仿真、数据、模型代码的目录结构（可行性判断后再定）。
