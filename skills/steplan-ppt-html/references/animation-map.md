---
title: 动效机制与调参位置
category: product
stage: general
visibility: internal
owner: "@xintu1314"
status: active
last_reviewed: 2026-12-03
tags: [skill, ppt, 动效, 交互]
---

# 动效系统：6 个机制 + 调参位置

全部在 `index.html` 的 `/* 动效系统 */` 注释段（约 400 行 CSS）与 `<script>` 后半段（约 500 行 JS）里。
每条都是**正交**的，改一个不会影响其它。

## 1. 双页交叉叠化（切页）

```
旧页 → .leaving + .leave-next 动画（580ms，滑出 + 缩到 0.986）
新页 → .active + .enter-next 动画（580ms，从 56px 外滑入）
600ms 后 JS 移除旧页的 .leaving
```

为什么这么做：`display:none` 瞬切会有白闪与"硬跳"，且动画来不及播。

**调参**：`:root` 里的 `--slide-dur`（默认 580ms）与 `--ease-silk`（`cubic-bezier(0.22,1,0.36,1)`）。
`--slide-dur` 超过 800ms 会显得拖沓，低于 350ms 又会显得急。

## 2. 分步揭示（Build Mode）

数据里给元素挂两个属性就自动生效：

```html
<article class="reveal-unit" data-step="2" data-focusable="1" style="--stagger-i:1;">
```

- `data-step="n"` → 第 n 步出现
- `--stagger-i` → 同一步内多个元素的错峰序号（每档 65ms）
- `data-focusable` → 点击可触发聚光灯

未讲的元素：默认 `opacity:0 + blur(5px) + translateY(24px)`。
`ghost-preview` 打开时变成 16% 半透（让学员看到后面还有内容，但不剧透）。

**JS 入口**：`setStep(n)`。只切 `.revealed` 类，靠 CSS 过渡做动画，不用 JS 补间。

## 3. Magic-Move 焦点框

一个独立的 `<div class="focus-tracker">`，在步骤之间**平滑游走**。

```js
getStageBox(el, slide)   // 用 offsetLeft/offsetTop 累加，得到 1920×1080 坐标系里的静止矩形
moveFocusTrackerTo(list) // 多个元素取并集包围盒；圆角取元素的 borderRadius
```

- `instant=true` → 切页时瞬移（避免从上一页飞过来）
- `instant=false` → 步骤推进时 560ms 滑过去

`isDarkContext()` 判断背景，深色底用酸性绿描边，浅色底用深空黑描边。

## 4. 聚光灯（Spotlight）

点任意 `[data-focusable]` 卡片：

```
slide.has-spotlight
├─ 其它卡片：opacity .22 + blur(1.4px) + scale(.986)
└─ 选中卡片：translateY(-4px) + scale(1.014) + z-index 15
```

再点一次、点空白处或按 `ESC` 还原。
**用途**：讲到"第二条"时把其它三条压下去，学员视线自然锁定。

## 5. GPU 液态进度条

责任条 / 评分条**不要**动 `width`（会触发重排，卡顿），用：

```css
.inco-bar-fill { width: 100%; transform-origin: left; transform: scaleX(var(--target-scale, .5)); }
transform: scaleX(...) 960ms cubic-bezier(.19,1,.22,1)
```

数据里写 `style="--target-scale:0.667"`，到达该步时自动生长。
配套数字用 `requestAnimationFrame` 做 880ms 缓动计数（`animateScoresIn`）。

## 6. 激光笔 / 沙盘倒计时

- 激光笔：`L` 开关；光点 `translate3d` 直接跟手，外圈光环用 0.18 系数惯性追随（`requestAnimationFrame`）
- 点击波纹：动态插一个 `<span class="laser-ripple">`，640ms 后自删
- 沙盘倒计时：`sandbox-closing` 页右上胶囊，单击开始/暂停、双击重置 90:00

## 缩放与自适应

```js
scaleStage()      // contain: min(sx, sy)；fill: max(sx, sy)
scheduleScale()   // rAF 去抖，避免连续 resize 抖动
```

三层触发：`resize` + `visualViewport.resize` + **`ResizeObserver(wrap)`**。
最后一个是必需的：全屏切换、提词器开合时 `resize` 事件可能早于布局完成，只靠它会把缩放算错（历史上出现过"全屏后黑边更大"的 bug）。

**底色同步**：`syncBackdrop(theme)` 把 `--cur-bg` 设成当前页主题色，让 16:10 / 21:9 屏的留白与画面同色。这是"消灭黑框"的正解——不要试图拉伸画面。

## 无障碍与降级

- `@media (prefers-reduced-motion: reduce)` → 全部动画压到 0.01ms
- `body.no-motion`（Tweaks 关闭动效）→ 同上
- `@media print` → 改回 `position: relative`，每页一屏，导出 PDF
- 无 JS 时不显示内容（本引擎依赖 JS 渲染），这是刻意的取舍：保证放映质量优先

## 动效纪律

| 不要 | 因为 |
|---|---|
| 每页都上不同入场动画 | 观众 3 页就麻木，且显得廉价 |
| 单个元素动画超过 700ms | 讲课节奏被打断 |
| 用动画掩盖排版问题 | 停下来那一帧才是真实质量 |
| 给正文段落做逐字/打字机效果 | 投影下极难读 |
| 弹跳（bounce）类缓动 | 除印章/勾选外，几乎都显得幼稚 |

**唯一值得多花时间的地方**：切页与步骤推进的顺滑度。讲师一天要按几百次，卡一次全班都看得见。
