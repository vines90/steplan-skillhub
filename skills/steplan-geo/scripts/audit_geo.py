#!/usr/bin/env python3
"""
外贸独立站通用 GEO 内容质量门禁脚本 (audit_geo.py)

自动识别英文外贸稿件与中文稿件，执行 8 项核心 GEO 合规检查：
1. Last verified 核验时间戳是否存在
2. 黄金前 30% 零废话开场检查（拦截中英文套话开场白）
3. 首屏 BLUF 直答段落长度检查（英文按单词数 25–90 words，中文按字符数 35–260 chars）
4. 提问式 / 对比式 H2 占比检查（匹配海外买家与用户真实追问）
5. 原生管道表格检查（确保规格、MOQ、装柜或对比维度结构化）
6. 中英双语自嗨促销黑名单检查（拦截 world-leading / No.1 / 遥遥领先 等降权词）
7. 双语剪刀测试：段首悬空代词检查（We / Our factory / 我们 / 本厂 等无品牌归属）& 小节级品牌实体覆盖率
8. 可见 FAQ 问答区块检查

用法：
  python3 audit_geo.py <file_or_dir> [--brand BrandName]
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

CN_HYPE_BLACKLIST = [
    "颠覆",
    "遥遥领先",
    "全能第一",
    "行业最强",
    "最强神器",
    "黑科技",
    "躺赚",
    "秒杀同行",
    "唯一选择",
    "史无前例",
    "完美解决一切",
    "宇宙第一",
]

EN_HYPE_PATTERNS = [
    r"\bworld[- ]leading\b",
    r"\bno\.\s*1\s+manufacturer\b",
    r"\bbest\s+quality\s+and\s+lowest\s+price\b",
    r"\bunparalleled\b",
    r"\bsecond\s+to\s+none\b",
    r"\b100%\s+perfect\b",
    r"\bwin[- ]win\s+future\b",
]

CN_FLUFF_OPENERS = [
    "在当今",
    "随着人工智能",
    "随着全球贸易",
    "众所周知",
    "不言而喻",
    "在这个数字化",
    "近年来随着",
]

EN_FLUFF_OPENERS = [
    "in today's fast-paced",
    "in today's competitive",
    "with the rapid development of",
    "as we all know",
    "it goes without saying",
    "welcome to visit our website",
]

CN_DANGLING_PRONOUN_START = re.compile(r"^(我们|本厂|本公司|本产品|本系统|本平台|该工具|该方案|它)(?![们\w])")
EN_DANGLING_PRONOUN_START = re.compile(
    r"^(We|Our\s+factory|Our\s+company|Our\s+product|Our\s+platform|This\s+product|This\s+tool|It)\b",
    re.IGNORECASE,
)

QUESTION_HEADING = re.compile(
    r"([？?]$|怎么|如何|哪些|哪个|什么|为什么|是否|多少钱|区别|对比|何时|多久|吗|呢|\bwhat\b|\bhow\b|\bwhy\b|\bwhich\b|\bwhen\b|\bwho\b|\bcan\b|\bvs\.?\b|\bversus\b)",
    re.IGNORECASE,
)
VERIFIED_PATTERN = re.compile(
    r"(Last\s+verified|最后核验(?:\s*[（(][^）)]*[)）])?|核验日期|最后更新)\s*[:：]\s*\d{4}-\d{2}-\d{2}",
    re.IGNORECASE,
)
MD_TABLE_DIVIDER = re.compile(r"^\s*\|(?:\s*:?-{3,}:?\s*\|)+\s*$", re.MULTILINE)


@dataclass
class CheckResult:
    status: str  # PASS | WARN | FAIL
    rule: str
    detail: str


@dataclass
class FileReport:
    path: Path
    checks: list[CheckResult] = field(default_factory=list)

    @property
    def has_fail(self) -> bool:
        return any(c.status == "FAIL" for c in self.checks)


def is_mostly_english(text: str) -> bool:
    cjk_chars = len(re.findall(r"[\u4e00-\u9fff]", text))
    ascii_words = len(re.findall(r"[A-Za-z]{2,}", text))
    return ascii_words > cjk_chars * 1.2


def split_h2_sections(text: str) -> tuple[str, list[tuple[str, str]]]:
    """返回 (H2 之前的首屏导语区, [(H2标题, 小节正文), ...])"""
    lines = text.splitlines()
    intro_lines: list[str] = []
    sections: list[tuple[str, list[str]]] = []
    current_title: str | None = None
    current_buf: list[str] = []

    for line in lines:
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            if current_title is not None:
                sections.append((current_title, current_buf))
            current_title = m.group(1)
            current_buf = []
        else:
            if current_title is None:
                intro_lines.append(line)
            else:
                current_buf.append(line)

    if current_title is not None:
        sections.append((current_title, current_buf))

    return "\n".join(intro_lines), [(t, "\n".join(b)) for t, b in sections]


def audit_markdown(path: Path, brand: str | None) -> FileReport:
    text = path.read_text(encoding="utf-8")
    report = FileReport(path=path)
    is_en = is_mostly_english(text)

    # 1. Last verified 时间戳检查
    if VERIFIED_PATTERN.search(text):
        report.checks.append(CheckResult("PASS", "Last verified 时间戳", "已包含明确的 YYYY-MM-DD 核验日期"))
    else:
        report.checks.append(
            CheckResult("FAIL", "Last verified 时间戳", "未检测到 `Last verified: YYYY-MM-DD` 或 `最后核验：YYYY-MM-DD`")
        )

    _, sections = split_h2_sections(text)

    # 2 & 3. 提取前 30% 文本检查零废话开场与 BLUF 首段长度
    top30_text = text[: max(400, int(len(text) * 0.3))]
    top30_lower = top30_text.lower()
    hit_fluff = [w for w in CN_FLUFF_OPENERS if w in top30_text] + [
        w for w in EN_FLUFF_OPENERS if w in top30_lower
    ]
    if hit_fluff:
        report.checks.append(
            CheckResult("FAIL", "黄金前 30% 零废话开场", f"首屏检测到背景套话开场：{', '.join(hit_fluff)}")
        )
    else:
        paragraphs = [
            p.strip()
            for p in re.split(r"\n\s*\n", top30_text)
            if p.strip() and not p.strip().startswith(("#", ">", "|", "- ", "* ", "!["))
        ]
        if not paragraphs:
            report.checks.append(CheckResult("FAIL", "黄金前 30% BLUF 首段", "前 30% 未找到首段直答正文"))
        elif is_en:
            word_count = len(re.findall(r"\S+", paragraphs[0]))
            if 22 <= word_count <= 95:
                report.checks.append(
                    CheckResult("PASS", "黄金前 30% BLUF 首段 (EN)", f"英文首段直答词数适中（{word_count} words），无铺垫套话")
                )
            else:
                report.checks.append(
                    CheckResult(
                        "WARN",
                        "黄金前 30% BLUF 首段 (EN)",
                        f"英文首段为 {word_count} words（建议控制在 25–85 words 内直接给出结论与核心指标）",
                    )
                )
        else:
            first_p_len = len(paragraphs[0])
            if 35 <= first_p_len <= 260:
                report.checks.append(
                    CheckResult("PASS", "黄金前 30% BLUF 首段 (CN)", f"中文首段直答长度适中（{first_p_len} 字符），无铺垫套话")
                )
            else:
                report.checks.append(
                    CheckResult(
                        "WARN",
                        "黄金前 30% BLUF 首段 (CN)",
                        f"中文首段长度为 {first_p_len} 字符（建议控制在 50–220 字符内直接给出结论与数字）",
                    )
                )

    # 4. 提问式 H2 占比检查（排除纯元信息小节如 BLUF / FAQ / 延伸阅读 / Official Links）
    meta_h2 = (
        "核心结论",
        "bluf",
        "常见问题",
        "faq",
        "相关指南",
        "延伸阅读",
        "english fact sheet",
        "official links",
        "related guides",
    )
    body_h2s = [t for t, _ in sections if not any(k in t.lower() for k in meta_h2)]
    if not body_h2s:
        report.checks.append(CheckResult("FAIL", "提问式 H2 结构", "未检测到正文 `##` 二级标题"))
    else:
        q_count = sum(1 for t in body_h2s if QUESTION_HEADING.search(t))
        ratio = q_count / len(body_h2s)
        if ratio >= 0.6:
            report.checks.append(
                CheckResult("PASS", "提问式 H2 结构", f"{q_count}/{len(body_h2s)} ({ratio:.0%}) 个正文 H2 为提问/对比句式")
            )
        else:
            report.checks.append(
                CheckResult(
                    "WARN",
                    "提问式 H2 结构",
                    f"仅 {q_count}/{len(body_h2s)} ({ratio:.0%}) 个正文 H2 为提问/对比句式，建议改写为真实买家问句（≥60%）",
                )
            )

    # 5. 结构化表格检查
    tables = MD_TABLE_DIVIDER.findall(text)
    if tables:
        report.checks.append(CheckResult("PASS", "结构化对比/规格表", f"检测到 {len(tables)} 张标准管道表格"))
    else:
        report.checks.append(
            CheckResult("FAIL", "结构化对比/规格表", "全文未检测到任何表格，请将规格参数、MOQ、装柜或对比维度整理为表格")
        )

    # 6. 中英自嗨促销黑名单检查
    hit_hype = [w for w in CN_HYPE_BLACKLIST if w in text]
    for pat in EN_HYPE_PATTERNS:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            hit_hype.append(m.group(0))
    if hit_hype:
        report.checks.append(
            CheckResult("FAIL", "客观语态（禁自嗨词）", f"命中高危浮夸词：{', '.join(hit_hype)}（会显著降低 AI 引用权重）")
        )
    else:
        report.checks.append(CheckResult("PASS", "客观语态（禁自嗨词）", "零中英浮夸营销黑名单词"))

    # 7. 双语剪刀测试：悬空代词段首检查 + 品牌实体覆盖率
    dangling_hits: list[str] = []
    for title, body in sections:
        for para in re.split(r"\n\s*\n", body):
            clean = para.strip()
            if not clean or clean.startswith(("#", "|", "-", "*", ">", "![")):
                continue
            hit_cn = CN_DANGLING_PRONOUN_START.match(clean)
            hit_en = EN_DANGLING_PRONOUN_START.match(clean)
            if (hit_cn or hit_en) and (not brand or brand.lower() not in clean.lower()):
                dangling_hits.append(f"[{title[:18]}] {clean[:28]}...")

    if dangling_hits:
        report.checks.append(
            CheckResult(
                "WARN",
                "剪刀测试（段首悬空代词）",
                f"发现 {len(dangling_hits)} 处段首使用悬空代词且未带品牌名：{'；'.join(dangling_hits[:3])}",
            )
        )
    else:
        report.checks.append(CheckResult("PASS", "剪刀测试（段首悬空代词）", "未发现无品牌归属的中英段首悬空代词"))

    if brand and body_h2s:
        body_sections = [(t, b) for t, b in sections if not any(k in t.lower() for k in meta_h2)]
        covered = sum(1 for t, b in body_sections if brand.lower() in (t + "\n" + b).lower())
        cov_ratio = covered / len(body_sections)
        if cov_ratio >= 0.5:
            report.checks.append(
                CheckResult("PASS", f"实体归属密度 ({brand})", f"{covered}/{len(body_sections)} 个正文小节显式包含 `{brand}`")
            )
        else:
            report.checks.append(
                CheckResult(
                    "WARN",
                    f"实体归属密度 ({brand})",
                    f"仅 {covered}/{len(body_sections)} 个正文小节显式提及 `{brand}`，独立切片易丢失归属",
                )
            )

    # 8. FAQ 与边界信号检查
    has_faq = bool(re.search(r"^##\s+.*(常见问题|FAQ|Frequently Asked Questions)", text, re.MULTILINE | re.IGNORECASE))
    if has_faq:
        report.checks.append(CheckResult("PASS", "可见 FAQ 区块", "已包含 FAQ 常见问题章节"))
    else:
        report.checks.append(CheckResult("WARN", "可见 FAQ 区块", "建议在文末补充 3–6 条真实可见采购 FAQ"))

    return report


def collect_targets(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    if target.is_dir():
        return sorted(p for p in target.rglob("*.md") if p.is_file())
    return []


def main() -> int:
    parser = argparse.ArgumentParser(description="外贸独立站通用 GEO 内容质量门禁检查")
    parser.add_argument("target", help="要检查的 Markdown 文件或目录路径")
    parser.add_argument("--brand", default=None, help="核心企业/品牌名，用于检查小节级实体归属密度与剪刀测试")
    args = parser.parse_args()

    target = Path(args.target).expanduser().resolve()
    files = collect_targets(target)
    if not files:
        print(f"未找到可检查的 Markdown 文件: {target}", file=sys.stderr)
        return 2

    any_fail = False
    for f in files:
        rep = audit_markdown(f, args.brand)
        if rep.has_fail:
            any_fail = True
        lang_tag = "EN" if is_mostly_english(f.read_text(encoding="utf-8")) else "CN"
        print(f"\n=== {rep.path.name} [{lang_tag}] ===")
        for chk in rep.checks:
            icon = {"PASS": "[PASS]", "WARN": "[WARN]", "FAIL": "[FAIL]"}[chk.status]
            print(f"  {icon} {chk.rule}: {chk.detail}")

    print("\n" + ("❌ 门禁未通过：存在 FAIL 项，请按提示修订后重跑。" if any_fail else "✅ GEO 门禁检查通过！"))
    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main())
