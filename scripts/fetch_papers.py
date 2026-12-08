#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fetch_papers.py — 从 literature/papers.csv 下载开放获取论文原文 PDF 到本机 papers/ 目录。

规则（依据 tasks/03-notion-curriculum.md C0 / C2）：
1. 读取 literature/papers.csv，按 `<年份>-<短名>.pdf` 保存到本机 `papers/`（已 .gitignore，不提交仓库）。
2. 已存在且为有效 PDF（文件头 `%PDF-`）的自动跳过。
3. 付费/受限论文（PDF 列为空或标明“需机构访问”）自动跳过并单独列出，不绕过付费墙或反爬。
4. 下载完成后统计文件大小，按 5 MB 阈值标明推荐存放位置（<= 5 MB -> Notion 附件；> 5 MB -> Google 云端硬盘）。

用法示例：
    python scripts/fetch_papers.py --tier A
    python scripts/fetch_papers.py --tier A,B --delay 0.8
    python scripts/fetch_papers.py --all --report scratch/download_report.json
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CSV = REPO_ROOT / "literature" / "papers.csv"
DEFAULT_OUT = REPO_ROOT / "papers"
FIVE_MB = 5 * 1024 * 1024

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "DeformForceVLA-Academic-Fetcher/1.0 (+https://github.com/Casey-sketch-cyber/DeformForceVLA)"
)

# 与 notion/export/papers/ 和 notion/translation-checks/ 保持一致的短名规范化映射
CANONICAL_SLUGS: Dict[str, str] = {
    "SmolVLA": "SmolVLA",
    "π0": "pi0",
    "pi0": "pi0",
    r"$\pi_0$": "pi0",
    "Diffusion Policy": "Diffusion-Policy",
    "FORTH": "FORTH",
    "TacInno": "TacInno",
    "CompVLA": "CompVLA",
    "FM-VLA": "FM-VLA",
    "ForceVLA2": "ForceVLA2",
    "TA-VLA": "TA-VLA",
    "ForceVLA": "ForceVLA",
    "Reactive Diffusion Policy / RDP": "RDP",
    "Adaptive Compliance Policy / ACP": "ACP",
    "FORM": "FORM",
    "Delicate Snap-Fit Dual-Arm": "Delicate-Snap-Fit",
    "Guo et al. Aeronautical Thin-Walled Assembly": "Guo-ThinWalled",
    "NDCF": "NDCF",
    "VIRDO++": "VIRDO-pp",
    "VIRDO": "VIRDO",
    "ManiPhysicsBench": "ManiPhysicsBench",
    "LapGym / sofa_env": "LapGym",
    "RMA": "RMA",
}


def sanitize_filename(year_raw: str, short_name: str) -> str:
    """将年份和短名规范化为安全文件名 `<年份>-<短名>.pdf`（跨平台安全）。"""
    m_year = re.search(r"\d{4}", str(year_raw or ""))
    year = m_year.group(0) if m_year else "0000"
    name = short_name.strip()
    if name in CANONICAL_SLUGS:
        slug = CANONICAL_SLUGS[name]
    else:
        slug = name.replace("π", "pi").replace("++", "-pp").replace("+", "-plus")
        slug = re.sub(r"\s*/\s*", "-", slug)
        slug = re.sub(r"[^A-Za-z0-9._-]+", "-", slug)
        slug = re.sub(r"-{2,}", "-", slug).strip("-._")
        if len(slug) > 48:
            slug = slug[:48].rstrip("-")
    return f"{year}-{slug}.pdf"


def resolve_pdf_url(row: Dict[str, str]) -> Tuple[Optional[str], str]:
    """
    优先使用 CSV 的 `PDF` 列；若未填且 `论文页` 为 arXiv abs 链接则自动推导 arXiv PDF 链接。
    返回 (pdf_url_or_None, reason)。
    """
    pdf_col = (row.get("PDF") or "").strip()
    if pdf_col.startswith(("http://", "https://")):
        return pdf_col, "csv_pdf_col"
    if "需机构访问" in pdf_col or "付费" in pdf_col:
        return None, "paywalled_institutional_access_required"

    page_url = (row.get("论文页") or "").strip()
    m_ax = re.search(r"arxiv\.org/abs/([0-9]+\.[0-9]+(?:v\d+)?)", page_url)
    if m_ax:
        return f"https://arxiv.org/pdf/{m_ax.group(1)}.pdf", "derived_from_arxiv"

    return None, "no_open_access_pdf_url"


def is_valid_pdf(path: Path) -> bool:
    if not path.exists() or path.stat().st_size < 1024:
        return False
    try:
        with path.open("rb") as f:
            header = f.read(8)
        return header.startswith(b"%PDF-")
    except OSError:
        return False


def download_pdf(url: str, dest: Path, timeout: int = 45) -> Tuple[bool, str]:
    """单次安全下载并校验 `%PDF-` 文件头。"""
    tmp = dest.with_suffix(".pdf.part")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = getattr(resp, "status", 200)
            if status != 200:
                return False, f"HTTP {status}"
            data = resp.read()
        if not data.startswith(b"%PDF-"):
            ctype = data[:80].decode("latin1", errors="replace").replace("\n", " ")
            return False, f"非 PDF 内容（前 80 字节：{ctype!r}）"
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp.write_bytes(data)
        tmp.replace(dest)
        return True, f"OK ({len(data):,} bytes)"
    except urllib.error.HTTPError as e:
        return False, f"HTTPError {e.code}: {e.reason}"
    except urllib.error.URLError as e:
        return False, f"URLError: {e.reason}"
    except Exception as e:
        return False, f"Error: {e}"
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass


def tier_matches(row_tier: str, selected: Optional[List[str]]) -> bool:
    if not selected:
        return True
    rt = (row_tier or "").strip().upper()
    for s in selected:
        s_up = s.strip().upper()
        if rt == s_up or rt.startswith(s_up + " ") or rt.startswith(s_up + "层") or rt.startswith(s_up + " "):
            return True
    return False


def main() -> int:
    parser = argparse.ArgumentParser(description="按 literature/papers.csv 批量下载开放获取论文 PDF")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="论文清单 CSV 路径（默认 literature/papers.csv）")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="本地 PDF 输出目录（默认 papers/）")
    parser.add_argument("--tier", type=str, default="A", help="筛选精读层级，如 A / A,B / all（默认 A）")
    parser.add_argument("--delay", type=float, default=0.8, help="每次下载间隔秒数，默认 0.8s")
    parser.add_argument("--timeout", type=int, default=45, help="单个请求超时秒数，默认 45s")
    parser.add_argument("--dry-run", action="store_true", help="仅列出计划下载清单，不实际发起网络请求")
    parser.add_argument("--report", type=Path, default=None, help="可选：将下载统计结果保存为 JSON 文件")
    args = parser.parse_args()

    if not args.csv.exists():
        print(f"[ERROR] 找不到 CSV 文件：{args.csv}", file=sys.stderr)
        return 1

    selected_tiers: Optional[List[str]] = None
    if args.tier.strip().lower() != "all":
        selected_tiers = [t.strip() for t in args.tier.split(",") if t.strip()]

    with args.csv.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    targets = [r for r in rows if tier_matches(r.get("精读层级", ""), selected_tiers)]
    print(f"读取 {args.csv}（共 {len(rows)} 条），匹配层级 [{args.tier}] 共 {len(targets)} 篇。")

    args.out.mkdir(parents=True, exist_ok=True)

    downloaded: List[Dict] = []
    skipped_existing: List[Dict] = []
    paywalled_or_no_pdf: List[Dict] = []
    failed: List[Dict] = []

    for idx, row in enumerate(targets, 1):
        short_name = (row.get("短名") or "").strip()
        year = (row.get("年份") or "").strip()
        fname = sanitize_filename(year, short_name)
        dest = args.out / fname
        pdf_url, reason = resolve_pdf_url(row)

        entry = {
            "short_name": short_name,
            "year": year,
            "tier": (row.get("精读层级") or "").strip(),
            "filename": fname,
            "path": str(dest),
            "pdf_url": pdf_url or "",
            "reason": reason,
        }

        if not pdf_url:
            print(f"[{idx:02d}/{len(targets):02d}] [跳过/无开放PDF] {fname} ({short_name}) -> {reason}")
            paywalled_or_no_pdf.append(entry)
            continue

        if is_valid_pdf(dest):
            size_b = dest.stat().st_size
            size_mb = size_b / (1024 * 1024)
            loc = "Notion 附件" if size_b <= FIVE_MB else "Google 云端硬盘"
            entry.update({"status": "skipped_existing", "size_bytes": size_b, "size_mb": round(size_mb, 2), "recommended_storage": loc})
            print(f"[{idx:02d}/{len(targets):02d}] [已存在跳过] {fname} ({size_mb:.2f} MB -> {loc})")
            skipped_existing.append(entry)
            continue

        if args.dry_run:
            print(f"[{idx:02d}/{len(targets):02d}] [DRY-RUN] {fname} <- {pdf_url}")
            continue

        ok, msg = download_pdf(pdf_url, dest, timeout=args.timeout)
        if ok:
            size_b = dest.stat().st_size
            size_mb = size_b / (1024 * 1024)
            loc = "Notion 附件" if size_b <= FIVE_MB else "Google 云端硬盘"
            entry.update({"status": "downloaded", "size_bytes": size_b, "size_mb": round(size_mb, 2), "recommended_storage": loc})
            print(f"[{idx:02d}/{len(targets):02d}] [下载成功] {fname} ({size_mb:.2f} MB -> {loc})")
            downloaded.append(entry)
        else:
            entry.update({"status": "failed", "error": msg})
            print(f"[{idx:02d}/{len(targets):02d}] [下载失败] {fname} <- {pdf_url} | {msg}")
            failed.append(entry)

        if idx < len(targets):
            time.sleep(args.delay)

    print("\n" + "=" * 68)
    print(f"下载汇总（层级：{args.tier}，总计 {len(targets)} 篇）")
    print(f"  - 本次新下载：{len(downloaded)} 篇")
    print(f"  - 已存在跳过：{len(skipped_existing)} 篇")
    print(f"  - 需机构访问/无开放PDF：{len(paywalled_or_no_pdf)} 篇")
    print(f"  - 下载失败：{len(failed)} 篇")

    all_local = downloaded + skipped_existing
    le5 = [x for x in all_local if x["size_bytes"] <= FIVE_MB]
    gt5 = [x for x in all_local if x["size_bytes"] > FIVE_MB]
    print(f"  - 文件大小分流（5 MB 阈值）：<= 5 MB 共 {len(le5)} 篇（Notion 附件），> 5 MB 共 {len(gt5)} 篇（Google 云端硬盘）")

    if gt5:
        print("\n超过 5 MB 需放 Google 云端硬盘（DeformForceVLA-papers/原文/）：")
        for x in sorted(gt5, key=lambda d: -d["size_bytes"]):
            print(f"  * {x['filename']}  ({x['size_mb']:.2f} MB)  [{x['short_name']}]")

    if paywalled_or_no_pdf:
        print("\n付费 / 无开放 PDF 清单（请通过机构权限手动补全）：")
        for x in paywalled_or_no_pdf:
            print(f"  * {x['short_name']} ({x['year']}) — {x['reason']}")

    if failed:
        print("\n下载失败清单（可稍后重跑，已成功的会自动跳过）：")
        for x in failed:
            print(f"  * {x['filename']} — {x['error']} ({x['pdf_url']})")

    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "tier": args.tier,
            "total": len(targets),
            "downloaded": downloaded,
            "skipped_existing": skipped_existing,
            "paywalled_or_no_pdf": paywalled_or_no_pdf,
            "failed": failed,
        }
        args.report.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\n统计报告已保存至：{args.report}")

    return 0 if not failed else 2


if __name__ == "__main__":
    raise SystemExit(main())
