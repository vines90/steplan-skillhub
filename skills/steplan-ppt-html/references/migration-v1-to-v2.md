---
title: 从 1.x 迁移到 2.0
category: product
stage: general
visibility: internal
last_reviewed: 2026-12-03
tags: [skill, migration, layout]
---

# 从 1.x 迁移到 2.0

2.0 把版式名与字段名从内容语义改成了结构语义，**是破坏性变更**。
手上有 1.x 时代生成的 deck 数据时，按下表改名即可（引擎副本在各自目录里，不受影响）。

## 版式名

| 1.x | 2.0 | 字段变化 |
|---|---|---|
| `cover` | `cover` | 不变 |
| `section` | `section` | 不变 |
| `pain-3col` | `cards-3` | `cards` → `items` |
| `roadmap-7step` | `rail-steps` | `steps` → `nodes` |
| `table` | `table` | 不变 |
| `flow-4step` | `flow-steps` | 不变 |
| `compare-2col` | `compare-split` | 不变（`left` / `right`） |
| `grid-2x2-dark` | `matrix-2x2` | `cards` → `items` |
| `stairs-3col` | `stairs-3` | `steps` → `items` |
| `incoterms-chain` | `chain-bars` | `nodes` → `stages`，`terms` → `bars` |
| `formula-split` | `code-panel` | `formulas` → `lines`，`caseSteps` → `rows`，`formulaTitle/Note` → `panelTitle/Note` |
| `split-cards` | `checklist-tiers` | 不变（`left` / `right`） |
| `cards-4col` | `cards-4` | `buyers` → `items` |
| `channel-bars` | `bars-compare` | `channels` → `rows`，`takeawayBig` → `figure`，`takeawayTitle` → `figureLabel`，`takeawayLines` → `figureLines` |
| `quote-lime` | `statement` | `quote` → `text` |
| `docs-pipeline` | `pipeline-grid` | `pipeline` → `flow`，`docs` → `items` |
| `sandbox-closing` | `closing-split` | `tasks` → `items` |

## 行为变化

| 项 | 1.x | 2.0 |
|---|---|---|
| 引擎内文案 | 含课堂话术（「课堂通关四件事」「避坑铁律」等） | **全部清空**，只读数据 |
| 可选槽位为空 | 仍占位，出现空行 | **自动隐藏** |
| 界面文案 | 写死在 HTML | 走 `CFG.ui`，`data-ui` 批量替换 |
| 数字动画 | 截图会拍到计数中途 | `window.__deckSettleMode = true` 直接落终值 |
| 条形列表 | `space-between`，行少时巨大空隙 | 居中 + 固定间距 |

## 迁移脚本

```bash
# 只需替换 type 与字段名，文字内容不用动
cd <deck目录>
node - <<'JS'
const fs = require('fs');
const M = {
  'pain-3col': ['cards-3', { cards: 'items' }],
  'roadmap-7step': ['rail-steps', { steps: 'nodes' }],
  'flow-4step': ['flow-steps', {}],
  'compare-2col': ['compare-split', {}],
  'grid-2x2-dark': ['matrix-2x2', { cards: 'items' }],
  'stairs-3col': ['stairs-3', { steps: 'items' }],
  'incoterms-chain': ['chain-bars', { nodes: 'stages', terms: 'bars' }],
  'formula-split': ['code-panel', { formulas: 'lines', caseSteps: 'rows', formulaTitle: 'panelTitle', formulaNote: 'panelNote' }],
  'split-cards': ['checklist-tiers', {}],
  'cards-4col': ['cards-4', { buyers: 'items' }],
  'channel-bars': ['bars-compare', { channels: 'rows', takeawayBig: 'figure', takeawayTitle: 'figureLabel', takeawayLines: 'figureLines' }],
  'quote-lime': ['statement', { quote: 'text' }],
  'docs-pipeline': ['pipeline-grid', { pipeline: 'flow', docs: 'items' }],
  'sandbox-closing': ['closing-split', { tasks: 'items' }],
};
let src = fs.readFileSync('slides-data.js', 'utf8');
const parts = src.split(/(?=type:\s*')/);
src = parts.map(seg => {
  const m = seg.match(/type:\s*'([^']+)'/);
  if (!m || !M[m[1]]) return seg;
  const [nt, fields] = M[m[1]];
  let out = seg.replace(m[0], `type: '${nt}'`);
  for (const [a, b] of Object.entries(fields))
    out = out.replace(new RegExp(`\\b${a}:`, 'g'), `${b}:`);
  return out;
}).join('');
fs.writeFileSync('slides-data.js', src);
console.log('迁移完成');
JS
```

跑完用 `node scripts/check-deck.mjs index.html` 验一遍。
