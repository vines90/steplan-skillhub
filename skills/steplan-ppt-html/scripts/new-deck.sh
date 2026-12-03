#!/usr/bin/env bash
# 从模板新建一份课件
#
# 用法：
#   ./new-deck.sh <目标目录> "<课件标题>" [层级代号] [slug]
#
# 例：
#   ./new-deck.sh ~/Decks/step3 "Step 3 · AI 外贸独立站" "STEP 3" step3
#
# 生成后：编辑 <目标目录>/slides-data.js 写内容，浏览器直接打开 index.html 预览。
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL="$(cd "$HERE/.." && pwd)"
TPL="$SKILL/assets/template"

TARGET="${1:-}"
TITLE="${2:-}"
CODE="${3:-DECK}"
SLUG="${4:-}"

if [ -z "$TARGET" ] || [ -z "$TITLE" ]; then
  echo "用法：./new-deck.sh <目标目录> \"<课件标题>\" [层级代号] [slug]" >&2
  exit 1
fi

[ -z "$SLUG" ] && SLUG="$(basename "$TARGET" | tr '[:upper:]' '[:lower:]' | tr -cs 'a-z0-9' '-')"

if [ -e "$TARGET" ] && [ -n "$(ls -A "$TARGET" 2>/dev/null || true)" ]; then
  echo "目标目录已存在且非空：$TARGET" >&2
  echo "换一个目录名，或先自行清空。" >&2
  exit 1
fi

mkdir -p "$TARGET"
cp "$TPL/deck.html"       "$TARGET/index.html"
cp "$TPL/deck.config.js"  "$TARGET/deck.config.js"
cp "$TPL/slides-data.js"  "$TARGET/slides-data.js"
mkdir -p "$TARGET/fonts" "$TARGET/brand"
cp "$SKILL/assets/brand/"*.svg "$TARGET/brand/"
cp "$SKILL/assets/brand/texture.png" "$TARGET/brand/"

# 写入配置
node - "$TARGET/deck.config.js" "$TITLE" "$CODE" "$SLUG" <<'NODE'
const fs = require('fs');
const [file, title, code, slug] = process.argv.slice(2);
let s = fs.readFileSync(file, 'utf8');
s = s.replace(/slug:\s*'[^']*'/, `slug: '${slug}'`);
s = s.replace(/title:\s*'[^']*'/, `title: '${title.replace(/'/g, "\\'")}'`);
s = s.replace(/code:\s*'[^']*'/, `code: '${code}'`);
fs.writeFileSync(file, s);
NODE

# 同步 <title>
node - "$TARGET/index.html" "$TITLE" <<'NODE'
const fs = require('fs');
const [file, title] = process.argv.slice(2);
let s = fs.readFileSync(file, 'utf8');
s = s.replace(/<title>[^<]*<\/title>/, `<title>${title.replace(/&/g, '&amp;').replace(/</g, '&lt;')}</title>`);
fs.writeFileSync(file, s);
NODE

cat <<EOF

✅ 已生成：$TARGET

下一步：
  1. 编辑 $TARGET/slides-data.js 写内容（版式片段见 references/layout-catalog.md）
  2. 字体：$SKILL/scripts/subset-fonts.sh "$TARGET"   # 自动用同仓库 steplan-brand 的字体
     （不装字体会回落到系统字体，能用但不像阶梯计划的版）
  3. 自检：$SKILL/scripts/check-deck.mjs "$TARGET/index.html"
  4. 预览：open "$TARGET/index.html"
  5. 发布：$SKILL/scripts/deploy-vercel.sh "$TARGET" <vercel项目名> [自定义域名]

EOF
