#!/usr/bin/env bash
# 把课件发布到 Vercel，并绑定自定义域名
#
# 用法：
#   ./deploy-vercel.sh <课件目录> <vercel项目名> [自定义域名]
#
# 例：
#   ./deploy-vercel.sh ~/Decks/step3 steplan-step3 step3.steplan.ai
#
# 为什么不用 `vercel deploy`：
#   在部分地区网络下，CLI 用 Node fetch 发 POST 会被代理重置（ECONNRESET），
#   而 curl 正常。所以这里直接走 Vercel REST API。
#
# 前置：
#   vercel login   （token 存在 ~/Library/Application Support/com.vercel.cli/auth.json）
#   环境变量 VERCEL_SCOPE 可指定 team id；不设则用个人账号
set -euo pipefail

DECK="${1:-}"
PROJECT="${2:-}"
DOMAIN="${3:-}"

if [ -z "$DECK" ] || [ -z "$PROJECT" ]; then
  echo "用法：./deploy-vercel.sh <课件目录> <vercel项目名> [自定义域名]" >&2
  exit 1
fi
[ -f "$DECK/index.html" ] || { echo "目录里没有 index.html：$DECK" >&2; exit 1; }

AUTH="$HOME/Library/Application Support/com.vercel.cli/auth.json"
[ -f "$AUTH" ] || { echo "没找到 Vercel 登录信息，请先执行 vercel login" >&2; exit 1; }

TOKEN="$(node -e 'process.stdout.write(JSON.parse(require("fs").readFileSync(process.argv[1],"utf8")).token)' "$AUTH")"
SCOPE="${VERCEL_SCOPE:-}"
API="https://api.vercel.com"
TEAM_Q=""; [ -n "$SCOPE" ] && TEAM_Q="teamId=$SCOPE"

CFG="$(mktemp)"; JSON_TMP="$(mktemp)"
trap 'rm -f "$CFG" "$JSON_TMP"' EXIT
chmod 600 "$CFG"
{ printf 'header = "Authorization: Bearer %s"\n' "$TOKEN"
  [ -n "$SCOPE" ] && printf 'header = "x-vercel-team-id: %s"\n' "$SCOPE"; } > "$CFG"

CURL=(curl -sS -m 180 --retry 8 --retry-all-errors --retry-delay 2 -K "$CFG")

echo "① 上传文件…"
MANIFEST="["; FIRST=1
while IFS= read -r -d '' f; do
  rel="${f#"$DECK"/}"
  case "$rel" in _check/*|_tmp*|.DS_Store) continue ;; esac
  size=$(stat -f%z "$f"); sha=$(shasum -a 1 "$f" | awk '{print $1}')
  up=$("${CURL[@]}" -H "Content-Type: application/octet-stream" -H "x-vercel-digest: $sha" \
        --data-binary "@$f" "$API/v2/files?$TEAM_Q")
  printf '%s' "$up" | grep -q '"error"' && { echo "上传失败：${rel} → ${up}" >&2; exit 1; }
  url=$(node -e 'try{const j=JSON.parse(process.argv[1]);process.stdout.write(j.url||(Array.isArray(j.urls)&&j.urls[0])||"")}catch(e){}' "$up")
  [ $FIRST -eq 1 ] || MANIFEST="$MANIFEST,"; FIRST=0
  if [ -n "$url" ]; then
    MANIFEST="$MANIFEST{\"file\":\"$rel\",\"sha\":\"$sha\",\"size\":$size,\"url\":\"$url\"}"
  else
    MANIFEST="$MANIFEST{\"file\":\"$rel\",\"sha\":\"$sha\",\"size\":$size}"
  fi
  echo "   ✓ ${rel}"
done < <(find "$DECK" -type f -print0)
MANIFEST="$MANIFEST]"

node - "$PROJECT" "$MANIFEST" "$JSON_TMP" <<'NODE'
const fs = require('fs');
const [name, files, out] = process.argv.slice(2);
fs.writeFileSync(out, JSON.stringify({
  name,
  files: JSON.parse(files),
  target: 'production',
  projectSettings: {
    framework: null, buildCommand: null, devCommand: null,
    installCommand: null, outputDirectory: '.'
  }
}));
NODE

echo "② 创建生产部署…"
RESP=$("${CURL[@]}" -H "Content-Type: application/json" --data-binary "@$JSON_TMP" \
       "$API/v13/deployments?$TEAM_Q&forceNew=1&skipAutoDetectionConfirmation=1")
DEP=$(node -e 'try{process.stdout.write(JSON.parse(process.argv[1]).id||"")}catch(e){}' "$RESP")
[ -n "$DEP" ] || { echo "创建部署失败：$RESP" >&2; exit 1; }

echo "③ 等待构建…"
for _ in $(seq 1 60); do
  sleep 3
  S=$("${CURL[@]}" "$API/v13/deployments/$DEP?$TEAM_Q")
  STATE=$(node -e 'try{process.stdout.write(JSON.parse(process.argv[1]).readyState||"")}catch(e){}' "$S")
  case "$STATE" in
    READY)
      URL=$(node -e 'try{process.stdout.write(JSON.parse(process.argv[1]).url||"")}catch(e){}' "$S")
      echo "✅ 已上线：https://$URL"
      break ;;
    ERROR|CANCELED)
      echo "❌ 构建失败（$STATE）" >&2
      node -e 'const d=JSON.parse(process.argv[1]);console.error(JSON.stringify(d.error||d,null,2).slice(0,1000))' "$S" >&2
      exit 1 ;;
    *) printf '   …%s\n' "$STATE" ;;
  esac
done

if [ -n "$DOMAIN" ]; then
  echo "④ 绑定域名 $DOMAIN …"
  D=$("${CURL[@]}" -H "Content-Type: application/json" \
      --data-binary "{\"name\":\"$DOMAIN\",\"project\":\"$PROJECT\"}" \
      "$API/v10/projects/$PROJECT/domains?$TEAM_Q")
  node -e '
    const j = JSON.parse(process.argv[1] || "{}");
    if (j.error) { console.error("绑定域名失败：" + (j.error.message || JSON.stringify(j.error))); process.exit(1); }
    console.log("   已绑定：" + (j.name || ""));
  ' "$D" || true
  echo "   若域名托管在 Vercel DNS，记录会自动生成；首次生效约 1–2 分钟。"
fi

echo
echo "完成。本地目录：$DECK"
