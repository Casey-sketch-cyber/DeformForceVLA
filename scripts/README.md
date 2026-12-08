# `scripts/` 使用说明

本目录包含 DeformForceVLA 项目用于**下载开放获取论文 PDF**与**校对中英对照译文**的辅助脚本（均仅使用 Python 3.10+ 标准库，无需安装第三方依赖）。

> **隐私与版权红线**：本 GitHub 仓库是公开仓库。所有下载的原版 PDF、生成的保留排版中文 PDF 以及完整中英对照译文**均不提交到仓库**（根目录 `.gitignore` 已忽略 `papers/` 和 `*.pdf`），仅存放在私有 Notion 页面与受限 Google 云端硬盘文件夹 `DeformForceVLA-papers/` 中；仓库内只保留脚本、`literature/papers.csv` 清单、`notion/translation-checks/` 校对抽检记录以及原创精读笔记 `notion/export/papers/`。

---

## 1. `fetch_papers.py` — 批量下载开放获取原文 PDF

从 `literature/papers.csv` 读取开放获取 PDF 链接，按 `<年份>-<短名>.pdf` 下载到本机 `papers/` 目录：

```bash
# 下载全部 A 层核心论文（跳过已存在文件，列出付费/需机构访问与失败项）
python scripts/fetch_papers.py --tier A

# 仅预演下载清单（不实际发起网络请求）
python scripts/fetch_papers.py --tier A --dry-run

# 下载 A 层与 B 层，并导出大小与分流统计 JSON
python scripts/fetch_papers.py --tier A,B --delay 0.8 --report papers/download_report.json

# 下载清单中全部有开放获取 PDF 的论文
python scripts/fetch_papers.py --tier all
```

### 规则说明
- **自动跳过已下载文件**：校验本地文件是否存在且以 `%PDF-` 开头；若中途中断，重新运行会自动断点续传。
- **不绕过付费墙 / 反爬**：CSV 中标明“需机构访问”的论文（例如 Elsevier 期刊 `Guo et al. 2023`）会自动跳过并在末尾列出，由项目所有者通过机构权限下载后自行补传。
- **5 MB 存储自动分流提示**：下载完成后自动统计每个 PDF 的体积——不超过 5 MB 推荐作为 `Notion 附件` 上传到对应论文页，超过 5 MB 推荐上传至受限 Google 云端硬盘 `DeformForceVLA-papers/原文/`（中文版放 `中文版/`）并在 Notion 中嵌入。

---

## 2. `check_translation.py` — 译文自动检查与 5 段随机抽检

读取本地中英对照 Markdown 文件（放在被 `.gitignore` 忽略的 `papers/` 或本地工作目录）与术语表 `notion/export/17-glossary.md`，自动核对 4 项指标并按可复现随机种子抽取 5 段英中对照用于人工逐句复核：

```bash
python scripts/check_translation.py papers/translations/2025-SmolVLA.md \
    --title "SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics" \
    --url "https://arxiv.org/abs/2506.01844" \
    --version "arXiv:2506.01844v2" \
    --out notion/translation-checks/2025-SmolVLA.md
```

### 自动检查项目
1. **页眉声明检查（C0）**：验证译文开头是否包含“AI 翻译，仅供内部学习，以原文为准”。
2. **段落数一致**：逐对解析英文原段与中文译段，确认无漏段、无空段。
3. **每段数字完整保留**：提取英文段内所有整数、小数、百分数与科学计数法数值，核对中文段是否完整保留（支持千分位与常见中文小整数等价）。
4. **公式数量与编号一致**：核对行间公式块 `$$...$$` 与 `\tag{...}` 编号一致，确保 LaTeX 原样保留。
5. **术语表统一性**：依据 `notion/export/17-glossary.md` 核查高频核心术语是否保持单一标准译法、防止跨学科误译（如 `wrench` 误译为“扳手”或 `buckling` 误译为“扣环”）。
6. **随机 5 段抽查**：输出至 `notion/translation-checks/<年份-短名>.md`（仅含自动检查报告 + 5 段英中抽检对照 + 人工逐句核对结论，**不含全文**）。
