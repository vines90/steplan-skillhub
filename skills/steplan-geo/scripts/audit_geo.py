#!/usr/bin/env python3
"""
Steplan GEO 内容质量门禁脚本 (audit_geo.py)

针对 Markdown 稿件（或独立站导出的 .md 镜像文件）执行 7 项核心 GEO 合规检查：
1. Last verified 核验时间戳是否存在
2. 黄金前 30%（首屏 BLUF 直答段落）字数与无废话开场检查
3. 提问式 H2 占比检查（匹配自然语言追问）
4. 原生管道表格检查（对比与规格结构化）
5. 自嗨促销词与浮夸黑名单检查（避免触发 -26% 引用惩罚）
6. 剪刀测试：小节级品牌实体显式出现率 & 段首悬空代词检查
7. FAQ 问答区块与诚实边界覆盖提示

用法：
  python3 audit_geo.py <file_or_dir> [--brand SohoBot]
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

HYPE_BLACKLIST = [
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

FLUFF_OPENERS = [
    "在当今",
    "随着人工智能",
    "众所周知",
    "不言而喻",
    "在这个数字化",
    "近年来随着",
]

DANGLING_PRONOUN_START = re.compile(r"^(我们|本产品|本系统|本平台|该工具|该方案|它)(?![们\w])")
QUESTION_HEADING = re.compile(
    r"([？?]$|怎么|如何|哪些|哪个|什么|为什么|是否|多少钱|区别|对比|何时|多久|吗|呢|what|how|why|which|when|vs\b)",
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

    # 1. Last verified 时间戳检查
    if VERIFIED_PATTERN.search(text):
        report.checks.append(CheckResult("PASS", "Last verified 时间戳", "已包含明确的 YYYY-MM-DD 核验日期"))
    else:
        report.checks.append(
            CheckResult("FAIL", "Last verified 时间戳", "未检测到 `Last verified: YYYY-MM-DD` 或 `最后核验：YYYY-MM-DD`")
        )

    intro, sections = split_h2_sections(text)

    # 提取前 30% 文本检查 BLUF 与废话开场
    top30_text = text[: max(300, int(len(text) * 0.3))]
    hit_fluff = [w for w in FLUFF_OPENERS if w in top30_text]
    if hit_fluff:
        report.checks.append(
            CheckResult("FAIL", "黄金前 30% 零废话开场", f"首屏检测到背景套话开场：{', '.join(hit_fluff)}")
        )
    else:
        # 检查第一个实质段落长度
        paragraphs = [
            p.strip()
            for p in re.split(r"\n\s*\n", top30_text)
            if p.strip() and not p.strip().startswith(("#", ">", "|", "- ", "* "))
        ]
        if not paragraphs:
            report.checks.append(CheckResult("FAIL", "黄金前 30% BLUF 首段", "前 30% 未找到首段直答正文"))
        else:
            first_p_len = len(paragraphs[0])
            if 35 <= first_p_len <= 260:
                report.checks.append(
                    CheckResult("PASS", "黄金前 30% BLUF 首段", f"首段直答长度适中（{first_p_len} 字符），无铺垫套话")
                )
            else:
                report.checks.append(
                    CheckResult(
                        "WARN",
                        "黄金前 30% BLUF 首段",
                        f"首段长度为 {first_p_len} 字符（建议控制在 50–200 字符内直接给出结论与数字）",
                    )
                )

    # 3. 提问式 H2 占比检查（排除纯元信息小节如 BLUF / FAQ / 延伸阅读）
    meta_h2 = ("核心结论", "bluf", "常见问题", "faq", "相关指南", "延伸阅读", "english fact sheet")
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
                    f"仅 {q_count}/{len(body_h2s)} ({ratio:.0%}) 个正文 H2 为提问句式，建议改写为真实用户问句（≥60%）",
                )
            )

    # 4. 结构化表格检查
    tables = MD_TABLE_DIVIDER.findall(text)
    if tables:
        report.checks.append(CheckResult("PASS", "结构化对比/规格表", f"检测到 {len(tables)} 张标准管道表格"))
    else:
        report.checks.append(
            CheckResult("FAIL", "结构化对比/规格表", "全文未检测到任何表格，请将对比维度、单价或核查清单整理为表格")
        )

    # 5. 自嗨促销黑名单检查
    hit_hype = [w for w in HYPE_BLACKLIST if w in text]
    if hit_hype:
        report.checks.append(
            CheckResult("FAIL", "客观语态（禁自嗨词）", f"命中高危自夸词：{', '.join(hit_hype)}（会显著降低 AI 引用权重）")
        )
    else:
        report.checks.append(CheckResult("PASS", "客观语态（禁自嗨词）", "零浮夸营销黑名单词"))

    # 6. 剪刀测试：悬空代词段首检查 + 品牌实体覆盖率
    dangling_hits: list[str] = []
    for title, body in sections:
        for para in re.split(r"\n\s*\n", body):
            clean = para.strip()
            if not clean or clean.startswith(("#", "|", "-", "*", ">")):
                continue
            m = DANGLING_PRONOUN_START.match(clean)
            if m and (not brand or brand.lower() not in clean.lower()):
                dangling_hits.append(f"[{title[:16]}] {clean[:22]}...")

    if dangling_hits:
        report.checks.append(
            CheckResult(
                "WARN",
                "剪刀测试（段首悬空代词）",
                f"发现 {len(dangling_hits)} 处段首使用代词且未带品牌名：{'；'.join(dangling_hits[:3])}",
            )
        )
    else:
        report.checks.append(CheckResult("PASS", "剪刀测试（段首悬空代词）", "未发现无品牌归属的段首悬空代词"))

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

    # 7. FAQ 与边界信号检查
    has_faq = bool(re.search(r"^##\s+.*(常见问题|FAQ)", text, re.MULTILINE | re.IGNORECASE))
    if has_faq:
        report.checks.append(CheckResult("PASS", "可见 FAQ 区块", "已包含 FAQ 常见问题章节"))
    else:
        report.checks.append(CheckResult("WARN", "可见 FAQ 区块", "建议在文末补充 3–5 条真实可见 FAQ"))

    return report


def collect_targets(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    if target.is_dir():
        return sorted(p for p in target.rglob("*.md") if p.is_file())
    return []


def main() -> int:
    parser = argparse.ArgumentParser(description="Steplan GEO 内容质量门禁检查")
    parser.add_argument("target", help="要检查的 Markdown 文件或目录路径")
    parser.add_argument("--brand", default=None, help="核心品牌名（如 SohoBot），用于检查小节级实体归属密度")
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
        print(f"\n=== {rep.path.name} ===")
        for chk in rep.checks:
            icon = {"PASS": "[PASS]", "WARN": "[WARN]", "FAIL": "[FAIL]"}[chk.status]
            print(f"  {icon} {chk.rule}: {chk.detail}")

    print("\n" + ("❌ 门禁未通过：存在 FAIL 项，请按提示修订后重跑。" if any_fail else "✅ GEO 门禁检查通过！"))
    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main())
