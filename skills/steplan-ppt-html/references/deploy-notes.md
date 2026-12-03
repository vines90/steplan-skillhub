---
title: 发布与踩坑记录（字体子集 / Vercel / 黑边 / 缓存）
category: product
stage: general
visibility: internal
owner: "@xintu1314"
status: active
last_reviewed: 2026-12-03
tags: [skill, ppt, 部署, vercel]
---

# 发布与踩坑记录

都是真踩过的坑，按顺序看能省一天。

## 1. 字体：19 MB → 650 KB

**必须子集化**。原始四个字体 19 MB，线上首屏会白屏数秒。

```bash
./scripts/subset-fonts.sh <课件目录> --fonts <字体目录>
```

原理：扫课件里出现的所有字符（含 ASCII 与常用中西文标点）→ `pyftsubset --flavor=woff2`。

典型结果：

| 字体 | 原始 | 子集后 |
|---|---|---|
| SmileySans | 2.6 MB | ~164 KB |
| SourceHanSansCN-Regular | 8.4 MB | ~222 KB |
| SourceHanSansCN-Bold | 8.6 MB | ~223 KB |
| JetBrainsMono | 187 KB | ~35 KB |

**两个必须知道的副作用**：

1. **改文案后要重跑**，否则新加的字没有字形，会静默回落系统字体（肉眼看得出标题字变味）。
2. 汉字以外的生僻符号（如 `─ ═ ▶ ● ✓ ▸`）思源黑体本身没有，会回落系统字体。要绝对一致就换成 `×`、`·`、`→` 这类各平台都有的符号。

## 2. 宽屏黑边：不要拉伸画面

**错误做法**：把 16:9 画布拉满屏幕（`object-fit: cover` / `stretch`）→ 人物变形、字变胖。

**正解**：

1. 画布等比缩放（`transform: scale(min(sx, sy))`），内容完整不变形
2. 页面底色 `--cur-bg` **跟随当前页主题**（骨白页→骨白、深色页→深空黑）
3. 去掉舞台投影与 1px 描边（它们会在同色留白上显出一圈暗边）

这样 16:10 / 21:9 / 4:3 屏上留白与画面同色，**肉眼看不到框**。
想彻底零留白可在 Tweaks 开「铺满裁切」，代价是裁掉外缘留白（超宽屏会切到内容，谨慎）。

**另一个隐藏坑**：全屏切换时 `resize` 事件可能早于布局完成，只监听 `resize` 会让缩放停留在窗口模式的旧值 → 黑边反而更大。必须加 `ResizeObserver`。

## 3. Vercel 部署：CLI 的 POST 会被代理重置

**症状**：`vercel deploy` 报 `Error: fetch failed`，debug 显示 `POST /v13/deployments → ECONNRESET`。
但 `curl` 打同一个接口正常（返回 401/400 都算通），`vercel link`、`vercel whoami` 也正常。

**原因**：Node/undici 的 POST 经本地代理（Clash 等 fake-ip 模式）会被重置，GET 不受影响。

**解法**：走 REST API + curl（`scripts/deploy-vercel.sh` 已封装）：

1. `POST /v2/files?teamId=…`，头里带 **`x-vercel-digest: <sha1>`**（少了会报 `invalid_digest / File digest missing`）
2. 返回 `{url}` 或 `{urls:[…]}`；**返回 `{}` 表示该 sha 已存在**，直接复用（manifest 只带 sha+size）
3. `POST /v13/deployments?forceNew=1`，body 里给 `projectSettings.outputDirectory`
4. 轮询 `GET /v13/deployments/<id>` 直到 `readyState=READY`

另外两点：

- curl 要加 `--retry 8 --retry-all-errors`，本机代理偶发 `SSL_ERROR_SYSCALL`
- token 放在 `mktemp` 的 600 权限 curl 配置里（`-K`），不要出现在进程参数里

## 4. 自定义域名

```bash
./scripts/deploy-vercel.sh <课件目录> <项目名> step3.steplan.ai
```

若域名 NS 已指向 Vercel（`ns1/ns2.vercel-dns.com`），二级域名的解析记录会自动生成，1–2 分钟生效。
不是 Vercel DNS 的，需要在域名商加 CNAME → `cname.vercel-dns.com`。

## 5. 缓存策略

| 路径 | 头 | 理由 |
|---|---|---|
| `/` | `max-age=0, must-revalidate` | 课件会反复改，必须立刻可见 |
| `/fonts/*` | `max-age=31536000, immutable` | 文件名带子集信息，不会变 |
| `/assets/*` | `max-age=604800` | 品牌资源不常改 |
| `/*.js` | `max-age=300, must-revalidate` | 数据文件，短缓存 |

**没有这一步的后果**：改完发上去，讲师打开还是旧版，以为是发布失败。

## 6. 交付前检查清单

```bash
node ./scripts/check-deck.mjs <课件目录>/index.html
```

- [ ] 控制台零报错零警告
- [ ] 没有内容溢出（`scrollHeight ≤ 1082`）
- [ ] 没有元素压到页脚
- [ ] 字体已子集化（`fonts/` 里 4 个 woff2 都在）
- [ ] 用 16:10 的窗口打开一次，确认无黑边
- [ ] 按 `F` 全屏，按 `N` 看提词器，按 `A` 展开全页
- [ ] ⌘P 预览一次，确认每页一屏、背景色在
- [ ] 断网打开一次（确认零外部依赖）
