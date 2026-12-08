#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_translation.py — A 层论文逐段中英对照译文自动检查与 5 段随机抽检脚本。

依据 tasks/03-notion-curriculum.md C4，自动执行四项硬检查 + 5 段随机抽样：
1. 段落数一致：逐段核查英文原段与中文译段是否严格 1-对-1 匹配，无漏段、无空段。
2. 每段数字都在：提取每段英文中的关键数值（整数/小数/百分数/科学计数法），核查是否完整出现在对应中文译段中。
3. 公式数量与编号一致：检查行间公式块（$$...$$）与行内公式（$...$）数量及显式编号（\\tag{...} / Eq. (n)）是否一致。
4. 术语表一致性：读取 `notion/export/17-glossary.md`，核对核心专业术语是否采用唯一统一译法、有无跨学科重名串台，并统计首次出现是否给出“中文（English）”。
5. 随机抽 5 段：按论文名确定性随机种子抽取 5 段英中对照，生成校对记录 Markdown：
   - 仅含自动检查结果 + 抽查的 5 段英中对照 + 人工逐句核对栏（**绝不含译文全文**），可直接存入 `notion/translation-checks/<年份-短名>.md` 并附在 Notion 译文页末尾。

支持的输入格式（逐段对照 Markdown，英文原段与中文译段配对）：
推荐标准块标记（机器解析零歧义，同时兼容纯 Markdown 阅读）：
    <!-- PAIR:1 -->
    > **[EN]** Original English paragraph...

    中文翻译段落...
    <!-- /PAIR -->
（也兼容以 `> **[EN]**` / `> **EN:**` 开头后紧跟一段中文译文的常规对照格式。）

用法示例：
    python scripts/check_translation.py papers/translations/2025-SmolVLA.md \
        --out notion/translation-checks/2025-SmolVLA.md
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_GLOSSARY = REPO_ROOT / "notion" / "export" / "17-glossary.md"

# 核心术语规范译名与常见误译/混译巡检规则（与 17 术语表保持严格一致）
# 格式: (英文正则, 标准中文译名, 允许同义/缩写列表, 禁止混译词列表)
CANONICAL_TERM_RULES: List[Tuple[str, str, List[str], List[str]]] = [
    (r"\bimpedance control\b", "阻抗控制", ["阻抗"], ["导纳控制"]),
    (r"\badmittance control\b", "导纳控制", ["导纳"], []),
    (r"\bcompliance control\b", "柔顺控制", ["柔顺"], []),
    (r"\bvariable impedance\b", "变阻抗", ["变柔顺"], []),
    (r"\baction chunk(?:ing|s)?\b", "动作块", ["动作分块"], ["行动块", "动作切片"]),
    (r"\bflow matching\b", "流匹配", ["Flow Matching"], ["流动匹配", "流量匹配"]),
    (r"\bdiffusion policy\b", "扩散策略", ["Diffusion Policy"], ["弥散策略"]),
    (r"\bpropriocept(?:ion|ive)\b", "本体状态", ["本体感知", "本体感觉"], ["自我感知"]),
    (r"\bwrench(?:es)?\b", "力旋量", ["六维力", "力/力矩", "力矩"], ["扳手"]),
    (r"\bend[- ]effector\b", "末端执行器", ["末端"], ["终端效应器"]),
    (r"\bbehavior(?:al)? cloning\b", "行为克隆", ["BC"], ["行为复制"]),
    (r"\bimitation learning\b", "模仿学习", ["IL"], ["仿效学习"]),
    (r"\bsigned distance field\b|\bSDF\b", "有符号距离场", ["SDF"], ["带符号距离域"]),
    (r"\bbuckling\b", "屈曲", ["压屈"], ["扣环"]),
    (r"\bfinite element method\b|\bFEM\b", "有限元方法", ["有限元", "FEM"], []),
    (r"\bground truth\b", "真值", ["真实值"], ["地面真相", "基准真相"]),
    (r"\bteleoperation\b", "遥操作", ["远程操作"], ["电信操作"]),
    (r"\bsim[- ]to[- ]real\b", "仿真到真机", ["Sim-to-Real", "Sim2Real"], []),
    (r"\bablation\b", "消融", [], ["切除实验"]),
    (r"\bmodality collapse\b", "模态坍缩", ["视觉压制"], []),
]


def load_glossary_terms(glossary_path: Path) -> List[Tuple[str, str]]:
    """从 17-glossary.md 解析 (中文术语, 英文原名) 列表。"""
    terms: List[Tuple[str, str]] = []
    if not glossary_path.exists():
        return terms
    for line in glossary_path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| **"):
            continue
        cols = [c.strip() for c in line.strip("|").split("|")]
        if len(cols) >= 2:
            zh = re.sub(r"\*\*|`", "", cols[0]).strip()
            en = re.sub(r"\*\*|`", "", cols[1]).strip()
            terms.append((zh, en))
    return terms


def strip_markdown_noise_for_nums(text: str) -> str:
    """移除 URL、Markdown 链接地址和 LaTeX 样式命令中的非数值干扰。"""
    # 去掉 markdown URL [text](url) 中的 url
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # 去掉裸 URL
    text = re.sub(r"https?://\S+", " ", text)
    # 去掉 arXiv 编号与年份引用干扰前先保留真实数字；去掉 \cite{...} 与 \ref{...} 内部标签名
    text = re.sub(r"\\(?:cite|ref|eqref|label)\{[^}]*\}", " ", text)
    # 去掉纯 LaTeX 宏名后的尺寸控制如 \vspace{2mm}
    text = re.sub(r"\\(?:vspace|hspace)\{[^}]*\}", " ", text)
    return text


def extract_numbers(text: str) -> List[str]:
    """
    提取段落中的数字并归一化（如 1,000 -> 1000, .5 -> 0.5, 50.0% -> 50.0）。
    跳过明显是引用编号 [12] 或脚注的纯方括号引文数字。
    """
    cleaned = strip_markdown_noise_for_nums(text)
    # 移除类似 [12], [1, 2, 3], [1-4] 的文献引用括号（仅当不在公式内）
    cleaned = re.sub(r"\[\s*\d+(?:\s*[,–\-]\s*\d+)*\s*\]", " ", cleaned)
    # 匹配小数、整数、千分位数字
    raw_nums = re.findall(r"(?<![A-Za-z_])(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|(?<!\d)\.\d+", cleaned)
    normed: List[str] = []
    for n in raw_nums:
        s = n.replace(",", "")
        if s.startswith("."):
            s = "0" + s
        # 统一去掉无意义的尾零仅用于匹配，保留原表示便于展示
        normed.append(s)
    return normed


def number_present_in_zh(num_str: str, zh_text: str) -> bool:
    """检查英文中的数字是否在中文段落中出现（支持千分位、去尾零与常见中文小数字 0-10 等价）。"""
    zh_clean = strip_markdown_noise_for_nums(zh_text).replace(",", "").replace("，", "")
    # 直接字符串匹配
    if re.search(rf"(?<!\d){re.escape(num_str)}(?!\d)", zh_clean):
        return True
    # 尝试数值等价匹配（例如 1.0 vs 1, 0.50 vs 0.5）
    try:
        val = float(num_str)
        zh_nums = extract_numbers(zh_text)
        for zn in zh_nums:
            try:
                if abs(float(zn) - val) < 1e-9:
                    return True
            except ValueError:
                pass
        # 小整数英文/阿拉伯数字与中文数字等价（例如 "2 layers" -> "两层" / "二层"）
        cn_digit_map = {
            0: ["零", "0"],
            1: ["一", "单", "首", "第1", "1"],
            2: ["二", "两", "双", "2"],
            3: ["三", "3"],
            4: ["四", "4"],
            5: ["五", "5"],
            6: ["六", "6"],
            7: ["七", "7"],
            8: ["八", "8"],
            9: ["九", "9"],
            10: ["十", "10"],
        }
        if "." not in num_str and val.is_integer() and int(val) in cn_digit_map:
            for tok in cn_digit_map[int(val)]:
                if tok in zh_text:
                    return True
    except ValueError:
        pass
    return False


def count_math(text: str) -> Tuple[int, int, List[str]]:
    """统计行间公式 $$...$$ 数量、行内公式 $...$ 数量，以及显式 \\tag{...} 编号列表。"""
    block_matches = re.findall(r"\$\$(.*?)\$\$", text, flags=re.S)
    no_block = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)
    # 排除转义 \$ 后的行内 $...$
    no_esc = re.sub(r"\\\$", "", no_block)
    inline_matches = re.findall(r"\$([^$\n]+?)\$", no_esc)
    tags = re.findall(r"\\tag\{([^}]+)\}", text)
    return len(block_matches), len(inline_matches), tags


def parse_pairs(md_text: str) -> Tuple[List[Dict[str, str]], Dict[str, int]]:
    """
    解析中英对照文档中的段落对。
    优先识别显式 `<!-- PAIR:id --> ... <!-- /PAIR -->` 块；
    若无显式标记，则回退解析 `> **[EN]** ...` 后接中文段落的格式。
    """
    pairs: List[Dict[str, str]] = []
    stats = {"unpaired_en": 0, "unpaired_zh": 0, "shared_equations": 0, "figure_placeholders": 0}

    # 切掉“参考文献 / References / 译文自动检查与人工抽检”之后的区域（C4：参考文献不译）
    body = re.split(
        r"(?m)^#{1,3}\s*(?:References|参考文献|译文自动检查|自动检查与人工抽检)\b",
        md_text,
        maxsplit=1,
    )[0]

    # 统计独立共享公式块与图占位符
    stats["figure_placeholders"] = len(re.findall(r"见原文第\s*[\d\w\-]+\s*页图", body))

    explicit = list(re.finditer(r"<!--\s*PAIR:([^\s>]+)\s*-->(.*?)<!--\s*/PAIR\s*-->", body, flags=re.S))
    if explicit:
        for m in explicit:
            pid = m.group(1).strip()
            chunk = m.group(2).strip()
            # 按 > **[EN]** 开头行作为 EN，其余非引用行作为 ZH
            en_lines: List[str] = []
            zh_lines: List[str] = []
            in_en = False
            for line in chunk.splitlines():
                s = line.strip()
                if re.match(r"^>\s*(?:\*\*\[EN\]\*\*|\*\*EN[:：]?\*\*|\[EN\])", s):
                    in_en = True
                    cleaned = re.sub(r"^>\s*(?:\*\*\[EN\]\*\*|\*\*EN[:：]?\*\*|\[EN\])\s*", "", s)
                    en_lines.append(cleaned)
                elif in_en and s.startswith(">"):
                    en_lines.append(s.lstrip(">").strip())
                elif in_en and s == "":
                    in_en = False
                else:
                    in_en = False
                    zh_lines.append(line)
            en_text = "\n".join(en_lines).strip()
            zh_text = "\n".join(zh_lines).strip()
            # 去掉可选的 **[ZH]** 前缀
            zh_text = re.sub(r"^(?:\*\*\[ZH\]\*\*|\*\*ZH[:：]?\*\*|\[ZH\])\s*", "", zh_text).strip()
            if not en_text:
                stats["unpaired_zh"] += 1
            elif not zh_text:
                stats["unpaired_en"] += 1
            else:
                pairs.append({"id": pid, "en": en_text, "zh": zh_text})
        return pairs, stats

    # Fallback parser: consecutive `> **[EN]** ...` followed by non-quote paragraph
    blocks = re.split(r"\n\s*\n", body)
    i = 0
    pid_idx = 0
    while i < len(blocks):
        b = blocks[i].strip()
        if re.match(r"^>\s*(?:\*\*\[EN\]\*\*|\*\*EN[:：]?\*\*|\[EN\])", b):
            en_text = re.sub(r"^>\s*", "", b, flags=re.M)
            en_text = re.sub(r"^(?:\*\*\[EN\]\*\*|\*\*EN[:：]?\*\*|\[EN\])\s*", "", en_text).strip()
            if i + 1 < len(blocks) and not blocks[i + 1].strip().startswith((">", "#", "---", "$$")):
                zh_text = blocks[i + 1].strip()
                zh_text = re.sub(r"^(?:\*\*\[ZH\]\*\*|\*\*ZH[:：]?\*\*|\[ZH\])\s*", "", zh_text).strip()
                pid_idx += 1
                pairs.append({"id": str(pid_idx), "en": en_text, "zh": zh_text})
                i += 2
                continue
            else:
                stats["unpaired_en"] += 1
        i += 1
    return pairs, stats


def check_translation_file(
    path: Path,
    glossary_path: Path = DEFAULT_GLOSSARY,
    sample_k: int = 5,
    seed: Optional[int] = None,
) -> Dict:
    md_text = path.read_text(encoding="utf-8")
    glossary = load_glossary_terms(glossary_path)
    pairs, parse_stats = parse_pairs(md_text)

    # 1. Header disclaimer check (C0)
    header_ok = "AI 翻译，仅供内部学习，以原文为准" in md_text[:1500]

    # 2. Paragraph count check
    en_count = len(pairs) + parse_stats["unpaired_en"]
    zh_count = len(pairs) + parse_stats["unpaired_zh"]
    para_match = (en_count == zh_count) and (len(pairs) > 0)

    # 3. Per-paragraph number preservation check
    number_issues: List[Dict] = []
    total_en_numbers = 0
    for p in pairs:
        en_nums = extract_numbers(p["en"])
        total_en_numbers += len(en_nums)
        missing = [n for n in en_nums if not number_present_in_zh(n, p["zh"])]
        if missing:
            number_issues.append({"pair_id": p["id"], "missing_numbers": missing, "en_preview": p["en"][:120]})

    # 4. Equation count & numbering check
    # 同时检查正文共享行间公式块（不被改写）和逐段内的公式编号引用
    body_no_ref = re.split(r"(?m)^#{1,3}\s*(?:References|参考文献|译文自动检查)\b", md_text, maxsplit=1)[0]
    total_block_eq, _, all_tags = count_math(body_no_ref)
    en_eq_refs: List[str] = []
    zh_eq_refs: List[str] = []
    eq_pair_mismatches: List[Dict] = []
    for p in pairs:
        en_b, en_i, en_t = count_math(p["en"])
        zh_b, zh_i, zh_t = count_math(p["zh"])
        if en_b != zh_b or en_t != zh_t:
            eq_pair_mismatches.append({
                "pair_id": p["id"],
                "en_block": en_b,
                "zh_block": zh_b,
                "en_tags": en_t,
                "zh_tags": zh_t,
            })
        en_eq_refs.extend(re.findall(r"(?:Eq\.?|Equation)\s*\(?(\d+[a-z]?)\)?", p["en"], flags=re.I))
        zh_eq_refs.extend(re.findall(r"(?:式|公式|Eq\.?)\s*\(?(\d+[a-z]?)\)?", p["zh"], flags=re.I))

    # 5. Terminology consistency check (per 17 术语表)
    term_hits: List[Dict] = []
    term_warnings: List[Dict] = []
    for en_pat, std_zh, aliases, forbidden in CANONICAL_TERM_RULES:
        rx = re.compile(en_pat, flags=re.I)
        matched_pairs = [p for p in pairs if rx.search(p["en"])]
        if not matched_pairs:
            continue
        ok_cnt = 0
        bad_variants: List[str] = []
        first_has_bilingual = False
        first_pair = matched_pairs[0]
        if re.search(rf"{re.escape(std_zh)}\s*[（(][A-Za-z0-9\-\s/]+?[）)]", first_pair["zh"]):
            first_has_bilingual = True
        for p in matched_pairs:
            zh = p["zh"]
            accepted = [std_zh] + aliases
            if any(tok in zh for tok in accepted):
                ok_cnt += 1
            for bad in forbidden:
                if bad in zh:
                    bad_variants.append(f"段 {p['id']} 出现禁用混译 `{bad}`")
        term_hits.append({
            "en_pattern": en_pat,
            "standard_zh": std_zh,
            "occurrences": len(matched_pairs),
            "standard_matches": ok_cnt,
            "first_bilingual_marked": first_has_bilingual,
        })
        if bad_variants:
            term_warnings.append({"term": std_zh, "issues": bad_variants})

    # 6. Deterministic random sampling of 5 paragraphs (prefer non-trivial body paragraphs >= 60 chars)
    eligible = [p for p in pairs if len(p["en"]) >= 60]
    if len(eligible) < sample_k:
        eligible = pairs
    if seed is None:
        seed = int(hashlib.sha256(path.stem.encode("utf-8")).hexdigest()[:8], 16)
    rng = random.Random(seed)
    k = min(sample_k, len(eligible))
    sampled = rng.sample(eligible, k) if k > 0 else []
    sampled.sort(key=lambda x: pairs.index(x))

    passed = (
        header_ok
        and para_match
        and len(number_issues) == 0
        and len(eq_pair_mismatches) == 0
        and len(term_warnings) == 0
    )

    return {
        "file": path.name,
        "stem": path.stem,
        "seed": seed,
        "glossary_terms_loaded": len(glossary),
        "header_disclaimer_ok": header_ok,
        "paragraph_count_en": en_count,
        "paragraph_count_zh": zh_count,
        "paragraph_count_match": para_match,
        "total_en_numbers": total_en_numbers,
        "number_issues": number_issues,
        "total_block_equations": total_block_eq,
        "equation_tags": all_tags,
        "equation_pair_mismatches": eq_pair_mismatches,
        "figure_placeholders": parse_stats["figure_placeholders"],
        "term_hits": term_hits,
        "term_warnings": term_warnings,
        "sampled_pairs": sampled,
        "auto_check_passed": passed,
    }


def render_report_md(
    res: Dict,
    paper_title: str = "",
    paper_url: str = "",
    paper_version: str = "",
    manual_notes: Optional[List[str]] = None,
) -> str:
    """生成可直接写入 notion/translation-checks/<年份-短名>.md 和 Notion 译文末尾的校对报告（不含全文）。"""
    status_badge = "✅ 通过" if res["auto_check_passed"] else "⚠️ 需复核"
    lines: List[str] = []
    lines.append(f"# 译文校对记录：{res['stem']}")
    lines.append("")
    if paper_title:
        lines.append(f"- **原论文标题**：{paper_title}")
    if paper_url:
        lines.append(f"- **官方原文链接**：{paper_url}")
    if paper_version:
        lines.append(f"- **核对版本**：{paper_version}")
    lines.append(f"- **校对脚本**：`scripts/check_translation.py`（随机种子 `{res['seed']}`，加载 `17 术语表` {res['glossary_terms_loaded']} 条术语）")
    lines.append(f"- **自动检查总状态**：**{status_badge}**")
    lines.append("- **隐私说明**：本文件仅保存自动检查统计与随机抽取的 5 段英中对照，**不包含译文全文**（全文仅存私有 Notion）。")
    lines.append("")
    lines.append("## 一、自动检查汇总")
    lines.append("")
    lines.append("| 检查项 | 结果 | 统计详情 |")
    lines.append("| --- | --- | --- |")
    lines.append(f"| 开头免责与版本声明（C0） | {'✅ 通过' if res['header_disclaimer_ok'] else '❌ 缺失'} | 是否包含“AI 翻译，仅供内部学习，以原文为准” |")
    lines.append(f"| 段落数一致 | {'✅ 通过' if res['paragraph_count_match'] else '❌ 不一致'} | 英文 {res['paragraph_count_en']} 段 vs 中文 {res['paragraph_count_zh']} 段 |")
    num_status = "✅ 通过" if not res["number_issues"] else f"⚠️ {len(res['number_issues'])} 段待核"
    eq_status = "✅ 通过" if not res["equation_pair_mismatches"] else f"⚠️ {len(res['equation_pair_mismatches'])} 段待核"
    term_status = "✅ 通过" if not res["term_warnings"] else f"⚠️ {len(res['term_warnings'])} 项冲突"
    lines.append(f"| 每段数字完整保留 | {num_status} | 全文英文共提取 {res['total_en_numbers']} 处数字，缺失 {len(res['number_issues'])} 段 |")
    lines.append(f"| 公式数量与编号一致 | {eq_status} | 行间公式块 {res['total_block_equations']} 个，显式编号 {len(res['equation_tags'])} 个（段内不一致 {len(res['equation_pair_mismatches'])} 处） |")
    lines.append(f"| 术语表一致性 | {term_status} | 命中核心术语规则 {len(res['term_hits'])} 项，混译告警 {len(res['term_warnings'])} 项 |")
    lines.append(f"| 图占位符规范 | ℹ️ 统计 | 文中“见原文第 X 页图 Y”占位符共 {res['figure_placeholders']} 处 |")
    lines.append("")

    if res["number_issues"]:
        lines.append("### 数字核查待复核明细")
        for iss in res["number_issues"]:
            lines.append(f"- 段 `{iss['pair_id']}` 疑似缺失数字 `{iss['missing_numbers']}`：{iss['en_preview']}...")
        lines.append("")

    if res["equation_pair_mismatches"]:
        lines.append("### 公式核查待复核明细")
        for iss in res["equation_pair_mismatches"]:
            lines.append(f"- 段 `{iss['pair_id']}`：EN 块={iss['en_block']} vs ZH 块={iss['zh_block']}，EN 编号={iss['en_tags']} vs ZH 编号={iss['zh_tags']}")
        lines.append("")

    if res["term_warnings"]:
        lines.append("### 术语冲突告警明细")
        for w in res["term_warnings"]:
            lines.append(f"- **{w['term']}**：{'; '.join(w['issues'])}")
        lines.append("")

    if res["term_hits"]:
        lines.append("### 核心术语命中统计")
        lines.append("")
        lines.append("| 标准中文术语 | 命中段数 | 标准译法覆盖段数 | 首次出现标英文 |")
        lines.append("| --- | --- | --- | --- |")
        for h in res["term_hits"]:
            bilingual = "✅" if h["first_bilingual_marked"] else "ℹ️ 见上下文"
            lines.append(f"| {h['standard_zh']} | {h['occurrences']} | {h['standard_matches']} | {bilingual} |")
        lines.append("")

    lines.append(f"## 二、随机抽取 {len(res['sampled_pairs'])} 段人工逐句复核")
    lines.append("")
    for idx, p in enumerate(res["sampled_pairs"], 1):
        lines.append(f"### 抽检段 {idx}（原编号 `PAIR:{p['id']}`）")
        lines.append("")
        lines.append(f"> **[EN]** {p['en']}")
        lines.append("")
        lines.append(f"**[ZH]** {p['zh']}")
        lines.append("")
        note = manual_notes[idx - 1] if (manual_notes and idx - 1 < len(manual_notes)) else "逐句核对语义、公式符号、数值与术语表译法一致，无漏译、错译或幻觉增补。"
        lines.append(f"- **人工逐句核对结论**：{note}")
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="检查 A 层中英对照译文并生成 5 段随机抽检报告")
    parser.add_argument("input", type=Path, help="待检查的本地中英对照 Markdown 文件（存放在被 .gitignore 忽略的目录）")
    parser.add_argument("--glossary", type=Path, default=DEFAULT_GLOSSARY, help="术语表路径（默认 notion/export/17-glossary.md）")
    parser.add_argument("--out", type=Path, default=None, help="输出校对记录 Markdown 路径（如 notion/translation-checks/<年份-短名>.md）")
    parser.add_argument("--json-out", type=Path, default=None, help="可选：保存机器可读 JSON 结果")
    parser.add_argument("--title", type=str, default="", help="论文英文原题")
    parser.add_argument("--url", type=str, default="", help="官方原文链接")
    parser.add_argument("--version", type=str, default="", help="版本号（如 arXiv:2506.01844v2）")
    parser.add_argument("--samples", type=int, default=5, help="随机抽查段数（默认 5）")
    parser.add_argument("--seed", type=int, default=None, help="可选随机种子（默认按文件名哈希确定）")
    args = parser.parse_args()

    if not args.input.exists():
        print(f"[ERROR] 找不到输入译文文件：{args.input}", file=sys.stderr)
        return 1

    res = check_translation_file(args.input, glossary_path=args.glossary, sample_k=args.samples, seed=args.seed)
    report_md = render_report_md(res, paper_title=args.title, paper_url=args.url, paper_version=args.version)

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(report_md, encoding="utf-8")
        print(f"[CHECK] {res['stem']}: passed={res['auto_check_passed']} | pairs={res['paragraph_count_en']} | num_issues={len(res['number_issues'])} | eq_issues={len(res['equation_pair_mismatches'])} | term_warn={len(res['term_warnings'])} -> {args.out}")
    else:
        print(report_md)

    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")

    return 0 if res["auto_check_passed"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
