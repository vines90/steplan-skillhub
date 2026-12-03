---
title: 版式手册（17 种 layout 的结构与槽位）
category: product
stage: general
visibility: internal
owner: "@xintu1314"
status: active
last_reviewed: 2026-12-03
version: 2.0.0
tags: [skill, layout, 设计系统]
---

# 版式手册：17 种 layout 的结构与槽位

引擎（`index.html`）里**没有一句内容**。每个版式只定义「结构 + 槽位」，
所有文字来自 `slides-data.js`。槽位留空 → 元素自动隐藏，不留空位。

## 0. 通用字段

每页都有的字段：

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | 页码，1 开始，决定页脚编号 |
| `type` | 是 | 下面 17 种之一 |
| `theme` | 是 | `light` / `dark` / `lime` |
| `chapter` | 是 | 页眉右侧的小字（章节名） |
| `label` | 是 | 目录里的可读名 |
| `kicker` | 否 | 标题上方的等宽小标签 |
| `title` | 多数 | 页面主标题 |
| `notes` | 否 | 提词，按 `N` 显示在底部 |
| `footnote` | 否 | 页脚注释（table / rail-steps） |

## 1. 版式速查（按结构分类，不按内容用途）

| 类别 | 版式 | 结构 |
|---|---|---|
| 骨架 | `cover` | 大标题 + 副标题 + 标语 + 点阵插图 |
| 骨架 | `section` | 超大编号 + 章节名 + 一句说明 |
| 骨架 | `closing-split` | 左：可勾选清单；右：下一步卡 + 品牌区 |
| 卡片 | `cards-3` | 三张等宽卡 + 底部结论条 |
| 卡片 | `cards-4` | 四张卡（标签 / 标题 / 副标 / 要点 / 底部强调条） |
| 卡片 | `matrix-2x2` | 深色四宫格，编号 + 标题 + 说明 |
| 卡片 | `stairs-3` | 三张卡逐级抬高，末张深色（强调递进） |
| 卡片 | `checklist-tiers` | 左：白卡清单；右：深色分层条 |
| 序列 | `rail-steps` | 3–7 列逐级升高的轨道，末列强调 |
| 序列 | `flow-steps` | 四步横排 + 箭头 + 角标进度阶梯 |
| 序列 | `pipeline-grid` | 上方 N 步流转 + 下方卡片矩阵 |
| 对比 | `table` | 原生表格，可指定一列高亮 |
| 对比 | `compare-split` | 左浅右深两栏 + 中央圆形箭头 |
| 对比 | `bars-compare` | 若干行 + 进度条 + 右侧大数字结论 |
| 数据 | `chain-bars` | N 个阶段节点 + M 条责任/进度条 |
| 数据 | `code-panel` | 左深色面板放公式/代码，右侧例题拆解 + 备注条 |
| 强调 | `statement` | 整页酸性绿，一句大字 |

## 2. 逐版式槽位表

### `cover` · 封面（骨架）

**槽位**：`title`、`badge`、`subtitle`、`meta`

```js
{"type":"cover","theme":"dark","title":"主标题","badge":"LABEL","subtitle":"副标题","meta":"元信息"}
```

### `section` · 章节过渡（骨架）

**槽位**：`secNo`、`title`、`desc`

```js
{"type":"section","theme":"dark","secNo":"01","title":"章节名","desc":"一句说明"}
```

### `closing-split` · 收尾页（骨架）

**槽位**：`kicker`、`title`、`checklistKicker`、`checklistHint`、`deliverables`、`timeNum`、`timeUnit`、`timerLabel`、`items[]`、`nextStepKicker`、`nextStepTitle`、`nextStepDesc`、`sloganCn`、`sloganEn`

```js
{"type":"closing-split","theme":"dark","title":"收尾","items":["待办一","待办二"],"nextStepTitle":"下一步","nextStepDesc":"说明"}
```

### `cards-3` · 三栏卡片（卡片）

**槽位**：`kicker`、`title`、`items[{no,title,desc}]`、`banner`

```js
{"type":"cards-3","theme":"light","title":"三个要点","items":[{"no":"01","title":"标题","desc":"说明"}],"banner":"结论"}
```

### `cards-4` · 四列卡片（卡片）

**槽位**：`kicker`、`title`、`items[{code,role,cn,scale,points[],hook}]`

```js
{"type":"cards-4","theme":"light","title":"四个","items":[{"code":"01","role":"Role","cn":"中文名","scale":"标签","points":["要点"],"hook":"强调"}]}
```

### `matrix-2x2` · 深色四宫格（卡片）

**槽位**：`kicker`、`title`、`items[{no,title,desc}]`、`footerRight`

```js
{"type":"matrix-2x2","theme":"dark","title":"四条","items":[{"no":"01","title":"标题","desc":"说明"}],"footerRight":"右下角备注"}
```

### `stairs-3` · 三阶递进（卡片）

**槽位**：`kicker`、`title`、`items[{stage,tag,title,desc,out,label}]`

```js
{"type":"stairs-3","theme":"light","title":"三个阶段","items":[{"stage":"第 1 阶","tag":"TAG","title":"标题","desc":"说明","out":"产出"}]}
```

### `checklist-tiers` · 清单 + 分层（卡片）

**槽位**：`kicker`、`title`、`left{kicker,title,items[]}`、`right{kicker,title,tiers[{badge,qty,margin,note}],bottomRule}`

```js
{"type":"checklist-tiers","theme":"light","title":"标准与分层","left":{"kicker":"LIST","title":"清单","items":["条目"]},"right":{"kicker":"TIERS","title":"分层","tiers":[{"badge":"T1","qty":"Q","margin":"M","note":"说明"}],"bottomRule":"底部规则"}}
```

### `rail-steps` · 轨道步骤（序列）

**槽位**：`kicker`、`title`、`nodes[{no,day,title,desc,tag}]`、`footnote`

```js
{"type":"rail-steps","theme":"dark","title":"N 步","nodes":[{"no":"01","day":"DAY 1","title":"标题","desc":"说明","tag":"标签"}],"footnote":"脚注"}
```

### `flow-steps` · 四步流程（序列）

**槽位**：`kicker`、`title`、`steps[{step,stairs,title,desc,meta}]`

```js
{"type":"flow-steps","theme":"light","title":"四步","steps":[{"step":"STEP 01","stairs":1,"title":"标题","desc":"说明","meta":"周期"}]}
```

### `pipeline-grid` · 流程 + 卡片矩阵（序列）

**槽位**：`kicker`、`title`、`flow[{step,detail}]`、`items[{abbr,name,desc}]`

```js
{"type":"pipeline-grid","theme":"light","title":"流程与产出","flow":[{"step":"01","detail":"做什么"}],"items":[{"abbr":"A","name":"卡片","desc":"说明"}]}
```

### `table` · 表格（对比）

**槽位**：`kicker`、`title`、`headers[]`、`rows[][]`、`highlightCol`、`footnote`

```js
{"type":"table","theme":"light","title":"对比","headers":["维度","A","B"],"rows":[["项","值","值"]],"highlightCol":2,"footnote":"口径"}
```

### `compare-split` · 左右对比（对比）

**槽位**：`kicker`、`title`、`left{tag,title,items[]}`、`right{tag,title,items[]}`

```js
{"type":"compare-split","theme":"light","title":"左右","left":{"tag":"LEFT","title":"A","items":["要点"]},"right":{"tag":"RIGHT","title":"B","items":["要点"]}}
```

### `bars-compare` · 条形对比（对比）

**槽位**：`kicker`、`title`、`cycleLabel`、`rows[{name,cost,cycle,trait,score,highlight}]`、`figure`、`figureKicker`、`figureLabel`、`figureLines[]`

```js
{"type":"bars-compare","theme":"light","title":"排序","rows":[{"name":"项","cost":"成本","cycle":"周期","trait":"特征","score":72,"highlight":false}],"figure":"1/10","figureLabel":"结论标题","figureLines":["一段"]}
```

### `chain-bars` · 阶段 + 条带（数据）

**槽位**：`kicker`、`title`、`stages[{code,name,sub}]`、`bars[{term,riskAt,span,highlight,note}]`

```js
{"type":"chain-bars","theme":"dark","title":"阶段与责任","stages":[{"code":"01","name":"阶段","sub":"副标"}],"bars":[{"term":"A","riskAt":"边界","span":3,"highlight":true,"note":"说明"}]}
```

### `code-panel` · 公式/代码 + 例题（数据）

**槽位**：`kicker`、`title`、`panelTitle`、`lines[{label,expr}]`、`panelNote`、`exampleTitle`、`rows[{k,v}]`、`noteLabel`、`pitfall`

```js
{"type":"code-panel","theme":"light","title":"公式","panelTitle":"FORMULA","lines":[{"label":"STEP 1","expr":"a = b + c"}],"exampleTitle":"例题","rows":[{"k":"已知","v":"数值"}],"noteLabel":"提示","pitfall":"注意事项"}
```

### `statement` · 金句页（强调）

**槽位**：`kicker`、`text`、`sub`

```js
{"type":"statement","theme":"lime","kicker":"KEY","text":"一句话\n可换行，[[反白]]","sub":"英文副句"}
```

## 3. 槽位通则

- **留空即隐藏**：`.kicker` `.footnote` `.pitfall-tag` `.ch-cycle` `.stair-out` `.sb-hint` 等可选槽位为空时自动 `display:none`，不会留空白块。
- **`items[]` 长度有弹性**：`cards-3` 建议 3、`cards-4` 建议 4、`rail-steps` 支持 3–7、`bars-compare` 支持 2–6、`pipeline-grid` 的 `items` 支持 3–5。超了会挤，`check-deck.mjs` 会报压页脚。
- **`theme` 决定底色与文字色**：`light`（骨白）/ `dark`（深空黑）/ `lime`（酸性绿，全篇最多 1 页）。
- **`highlight` / `highlightCol`** 是唯一的强调开关，用酸性绿；一页只用一处。

## 4. 加一种新版式

三处改动，都在 `index.html`：

1. **CSS**：在版式区加一段 `.xxx-*`，颜色只用 `var(--void)` / `var(--bone)` / `var(--graphite)` / `var(--lime)` / `var(--ink)` / `var(--dim)`
2. **渲染分支**：`renderBody()` 的 `switch` 里加 `case 'xxx':` —— 只读 `s.*`，不要写任何字面量文案
3. **本文件**：第 1 节表格补一行，第 2 节补槽位表

约定（照抄自动获得交互能力）：

```html
<article class="reveal-unit" data-step="2" data-focusable="1" style="--stagger-i:1;">
```

- `class="reveal-unit"` → 参与分步揭示
- `data-step="n"` → 第 n 步出现
- `data-focusable` → 可点击触发聚光灯
- `--stagger-i:k` → 同一步内错峰（k 从 0 起）
- 进度条用 `style="--target-scale:0.72"`（GPU `scaleX`，不用 width）

## 5. 命名纪律

版式名与字段名用**结构语义**，不用内容语义。这样同一个版式能装任何主题：

| 不要 | 要 |
|---|---|
| `pain-3col` / `painPoints` | `cards-3` / `items` |
| `roadmap` / `milestones` | `rail-steps` / `nodes` |
| `channels` / `buyers` | `bars-compare` / `items` |
| `formula` / `incoterms` | `code-panel` / `chain-bars` |

同理，引擎里不要出现任何具体行业词汇；需要行业语汇时放进数据。
