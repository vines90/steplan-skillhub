#!/usr/bin/env bash
# 把字体按"本课件实际用到的字"子集化为 woff2
#
# 为什么必须做：得意黑 2.6 MB + 思源黑体 2×8.4 MB ≈ 19 MB，
# 直接放线上首屏会卡；按用字子集后通常 600–700 KB。
#
# 用法：
#   ./subset-fonts.sh <课件目录> [--fonts <字体源目录>]
#
# 不给 --fonts 时，自动找同仓库的 ../steplan-brand/assets/fonts（steplan-skillhub 内置）。
# 字体源目录需包含：
#   SmileySans.ttf
#   SourceHanSansCN-Regular.otf
#   SourceHanSansCN-Bold.otf
#   JetBrainsMono.ttf
#
# 依赖：pyftsubset（macOS: brew install fonttools），需要 brotli 支持 woff2
set -euo pipefail

DECK="${1:-}"
shift || true
FONTS=""

while [ $# -gt 0 ]; do
  case "$1" in
    --fonts) FONTS="${2:-}"; shift 2 ;;
    *) echo "未知参数：$1" >&2; exit 1 ;;
  esac
done

if [ -z "$DECK" ] || [ ! -f "$DECK/index.html" ]; then
  echo "用法：./subset-fonts.sh <课件目录> [--fonts <字体源目录>]" >&2
  exit 1
fi

# 没给 --fonts 时，优先用同仓库 steplan-brand 里打包的字体
if [ -z "$FONTS" ]; then
  SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
  for cand in \
    "$SKILL_DIR/../steplan-brand/assets/fonts" \
    "$SKILL_DIR/assets/fonts"; do
    if [ -d "$cand" ]; then FONTS="$cand"; break; fi
  done
fi
if [ -z "$FONTS" ] || [ ! -d "$FONTS" ]; then
  echo "未找到字体源目录。用 --fonts 指定，或把 steplan-brand 与本技能放在同一 skills/ 下。" >&2
  exit 1
fi
echo "字体源：$FONTS"
command -v pyftsubset >/dev/null || { echo "缺少 pyftsubset，请先 brew install fonttools" >&2; exit 1; }

mkdir -p "$DECK/fonts"

# 1) 收集课件里出现的所有字符
CHARS="$(mktemp)"
trap 'rm -f "$CHARS"' EXIT

python3 - "$DECK" "$CHARS" <<'PY'
import pathlib, sys

deck = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
chars = set()
for p in deck.rglob('*'):
    if p.suffix.lower() in {'.html', '.js'} and p.is_file():
        chars |= set(p.read_text(encoding='utf-8', errors='ignore'))

# ASCII 可打印 + 常用中西文标点与符号，避免以后改文案缺字
for c in range(0x20, 0x7F):
    chars.add(chr(c))
chars |= set('，。、：；！？（）《》【】“”‘’—…·×÷→←↑↓↔✓✕■□▸▾▶●○◆◇★☆%‰℃㎡³²°±≤≥≠≈∞√∑∏∫')
for c in range(0x3000, 0x3040):
    chars.add(chr(c))
for c in range(0xFF00, 0xFFEF):
    chars.add(chr(c))

chars = {c for c in chars if (c.isprintable() or c == ' ') and c not in 'ﾠ'}
out.write_text(''.join(sorted(chars)), encoding='utf-8')
print(f'  用字统计：{len(chars)} 个唯一字符（其中汉字 {sum(1 for c in chars if "\u4e00" <= c <= "\u9fff")} 个）')
PY

# 2) 子集化
subset() {
  local src="$1" name="$2"
  [ -f "$FONTS/$src" ] || { echo "  ⚠️  跳过 $src（字体源目录里没有）"; return 0; }
  pyftsubset "$FONTS/$src" \
    --text-file="$CHARS" \
    --flavor=woff2 \
    --layout-features='*' \
    --no-hinting --desubroutinize \
    --output-file="$DECK/fonts/${name}-subset.woff2"
  local before after
  before=$(du -k "$FONTS/$src" | cut -f1)
  after=$(du -k "$DECK/fonts/${name}-subset.woff2" | cut -f1)
  printf '  ✓ %-34s %6s KB → %5s KB\n' "$name" "$before" "$after"
}

echo "子集化字体 → $DECK/fonts/"
subset "SmileySans.ttf"                "SmileySans"
subset "SourceHanSansCN-Regular.otf"   "SourceHanSansCN-Regular"
subset "SourceHanSansCN-Bold.otf"      "SourceHanSansCN-Bold"
subset "JetBrainsMono.ttf"             "JetBrainsMono"

echo
echo "完成。总大小：$(du -sh "$DECK/fonts" | cut -f1)"
echo "提示：改动文案后要重新跑一次，否则新字会缺字形（会回落系统字体）。"
