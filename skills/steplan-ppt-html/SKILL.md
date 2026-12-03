---
name: steplan-ppt-html
description: 一个「内容外置」的 Web 幻灯片引擎：只提供设计令牌、17 种版式结构、分步播放与聚光灯等交互，所有文字都来自数据文件，因此同一套引擎可做课件、产品介绍、公司介绍、方案提案。当用户要做 PPT / 课件 / 讲义 / 路演 deck / 提案，或想把已有内容排成可放映的网页时使用。
---

# steplan-ppt-html · 网页幻灯片引擎

**一句话**：引擎只管"长什么样、怎么动"，内容一行不写死。

```
assets/template/
├── deck.html        引擎：设计令牌 + 17 种版式 + 动效 + 交互（不含任何内容）
├── deck.config.js   品牌与界面文案（站点名、页脚、语言）
└── slides-data.js   内容（唯一放文字的地方）
```

三层严格分离，改哪一层很清楚：

| 想改什么 | 改哪里 | 会不会影响别处 |
|---|---|---|
| 文案、数据、页序 | `slides-data.js` | 不影响版式 |
| 品牌名、页脚、界面语言 | `deck.config.js` | 不影响版式与内容 |
| 配色、字体、间距、动画 | `deck.html` 的设计令牌区 | 全篇生效 |
| 新增一种版式 | `deck.html` 的 CSS + `renderBody()` | 只影响新用的页 |

## 硬规则

1. **引擎里不写文案**。任何可见文字都必须来自 `s.*` 或 `CFG.*`；槽位为空则自动隐藏。
2. **版式名、字段名用结构语义**（`cards-3` / `items` / `nodes`），不用内容语义（`pain` / `channels`）。
3. **颜色只用令牌**：`--void` `--bone` `--graphite` `--lime` `--ink` `--dim`。酸性绿一页最多一处。
4. **内容区净高 740px**（1920×1080 画布，上下安全边距固定）。超了就是压页脚。
5. **交付前必须跑 `check-deck.mjs`**：零报错 + 无溢出 + 无压页脚。

## 安装

本技能在 [steplan-skillhub](https://github.com/vines90/steplan-skillhub) 的 `skills/steplan-ppt-html/`。
克隆整个仓库后跑 `./install.sh` 即会被软链到 `~/.claude/skills/`；也可以只把本目录拷到你的 skills 目录。

字体内置在兄弟技能 `steplan-brand/assets/fonts/`（得意黑 / 思源黑体 / JetBrains Mono，SIL OFL），
`subset-fonts.sh` 会自动找到它，不需要再手动指定 `--fonts`。

## 工作流

```bash
./scripts/new-deck.sh ~/Decks/demo "文档标题" "CODE" slug   # 1. 生成骨架
# 2. 改 slides-data.js（槽位见 references/layout-catalog.md）
./scripts/subset-fonts.sh ~/Decks/demo                     # 3. 字体子集化 19MB→650KB
node ./scripts/check-deck.mjs ~/Decks/demo/index.html       # 4. 自检并逐页截图
./scripts/deploy-vercel.sh ~/Decks/demo <项目名> [域名]      # 5. 发布（可选）
```

## 17 种版式（按结构，不按用途）

| 类别 | 版式 | 什么时候用 |
|---|---|---|
| 骨架 | `cover` `section` `closing-split` | 封面 / 章节 / 收尾，任何文档都要 |
| 卡片 | `cards-3` `cards-4` `matrix-2x2` `stairs-3` `checklist-tiers` | 并列要点、分类、分层 |
| 序列 | `rail-steps` `flow-steps` `pipeline-grid` | 有先后顺序、有阶段 |
| 对比 | `table` `compare-split` `bars-compare` | 多维比较、二选一、带权排序 |
| 数据 | `chain-bars` `code-panel` | 阶段责任切分、公式/代码 + 例题 |
| 强调 | `statement` | 一句要钉住的话，全篇最多 1 页 |

同一组版式能撑起完全不同主题，因为槽位是中性的：

- 培训课件：`cards-3`(痛点) → `flow-steps`(流程) → `table`(对比) → `closing-split`(作业)
- 产品介绍：`cards-4`(SKU) → `table`(参数) → `compare-split`(竞品) → `closing-split`(下一步)
- 公司介绍：`rail-steps`(里程碑) → `matrix-2x2`(业务板块) → `bars-compare`(能力对比)
- 方案提案：`compare-split`(现状 vs 方案) → `checklist-tiers`(交付清单) → `code-panel`(测算)

## 交互能力（讲师/演讲者视角）

| 键 | 作用 | 说明 |
|---|---|---|
| `空格` `→` | 下一步 | 本页分步讲完才翻页 |
| `←` | 上一步 | |
| `Shift+→` `↓` | 直接翻页 | 跳过分步 |
| `A` | 展开本页全部 | 临场不想一步步点时用 |
| `B` | 开关分步播放 | 关掉后一次显示全页 |
| `N` | 备注/提词面板 | 数据里的 `notes` |
| `G` | 目录跳转 | 按 `chapter` + `label` 生成 |
| `L` | 激光笔 | 酸性绿光点 + 惯性光环 |
| `T` | 参数面板 | 字号 92–112%、铺满裁切、晕影、网格 |
| `F` | 全屏 | |
| `ESC` | 还原聚光灯 / 关面板 | |

鼠标单击任意卡片 → 其余内容压暗退后（聚光灯），再点还原。

## 自适应规则（别踩）

- 画布固定 1920×1080，等比 `transform: scale`，**不做响应式重排**（重排会让版式错位）
- 页面兜底色 `--cur-bg` 跟随当前页主题 → 16:10 / 21:9 屏上留白与画面同色，**没有黑框**
- 缩放由 `resize` + `visualViewport` + **`ResizeObserver`** 三重触发（只靠 resize 会在全屏切换时算错）
- 想彻底零留白：Tweaks 里开「铺满裁切」，代价是裁掉外缘留白

## 主题与品牌

`deck.html` 顶部 `:root` 里四个色 + 三个 `@font-face` 就是全部视觉身份：

```css
--void: #16171C;  --bone: #F4F5F0;  --graphite: #8A8D94;  --lime: #C8FF2E;
```

换一套品牌只改这四行 + 字体文件名，17 种版式全部跟着变。

## 参考文件

| 需要什么 | 看哪个 |
|---|---|
| 每个版式的槽位与最小示例 | [`references/layout-catalog.md`](references/layout-catalog.md) |
| 令牌、字号阶梯、版心、反模式 | [`references/design-tokens.md`](references/design-tokens.md) |
| 6 个动效机制与调参位置 | [`references/animation-map.md`](references/animation-map.md) |
| 字体子集、宽屏黑边、Vercel 发布、交付清单 | [`references/deploy-notes.md`](references/deploy-notes.md) |
| 从 1.x 版式名迁移到 2.0 | [`references/migration-v1-to-v2.md`](references/migration-v1-to-v2.md) |

## 边界

- **不含图片版式**：除封面点阵插图外全是文字排版。要放产品图/场景图，得先加 `hero-image` / `gallery` 之类版式。
- 内容由人（或模型）写进 `slides-data.js`。这个技能**不负责想内容**，只负责把内容排好、放好、动好。
- 不做实时协作编辑（那是文档工具的事），产物是静态文件。

## 版本

| 版本 | 变更 |
|---|---|
| 2.0.0 | 版式名与字段全部改为结构语义；清空引擎内所有文案；界面文案走 `CFG.ui`；空槽位自动隐藏 |
| 1.0.0 | 从一份真实课件沉淀首个可用版本（版式名带内容语义） |
