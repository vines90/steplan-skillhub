---
name: steplan-geo
description: 独立站与 SaaS 官网 GEO（生成式引擎优化 / AI 搜索优化）内容创作与工程落地。基于大模型检索拆解（Query Fan-Out）与实证研究，规划并编写高被引页面（/ai-info 官方事实与边界页、A vs B 选型对比榜、场景选型清单、实操痛点问答页），落地黄金前 30% 首段直答（BLUF）、提问式 H2、零悬空代词原子段落、原生 HTML 表格、诚实能力边界，以及 SSR/SSG 网页与纯 Markdown 镜像双轨输出、llms.txt、sitemap 与 JSON-LD 对齐。当用户要求「写 GEO 内容 / GEO 文章」「优化网站让 ChatGPT / Perplexity / DeepSeek / Kimi / Google AI 推荐」「做 /ai-info 或 llms.txt」「写外贸独立站或产品官网的对比页 / 选型指南」时使用。
---

# Steplan 独立站 GEO 内容与工程落地

让独立站（B2B 外贸站、SaaS 官网、工具产品站）被 ChatGPT、Perplexity、Claude、DeepSeek、Kimi 与 Google AI Overviews 抓取并作为推荐信源引用。

技能目录：`~/.claude/skills/steplan-geo/`（下文的 `references/`、`scripts/` 均相对于它）。

## 核心认知：AI 搜索怎么挑引用源

用户向 AI 提问时，模型不会原样去搜那句长问题，而是先做 **查询扇出（Query Fan-Out）**，在后台拆成一组带明确年份与对比维度的短搜索词（如 `2026 [品类] 选型对比`、`[品牌A] vs [品牌B] 价格 适用人数`、`[行业痛点] 核查清单`），抓回候选网页后按 **段落切片（Passage Chunking）** 挑出「结构清晰、事实密度高、语气客观」的片段拼成答案。

因此，GEO 不是堆砌关键词，更不是靠隐藏提示词作弊，而是 **先从产品真实代码或业务事实取数 → 选对高被引页面体裁 → 按原子化直答结构写作 → 用静态 HTML + 纯 Markdown 双轨暴露给爬虫**。

---

## 执行流程（5 步闭环）

### Step 1：盘点核实事实与诚实边界（严禁编造）

动笔前先从代码库、定价配置、产品文档或用户口述中提取真实事实表，缺关键数字先问用户：

1. **标准定义**：产品是谁研发的、解决什么具体问题、面向多大团队或哪类买家。
2. **硬核参数与计费**：真实单价、免费额度、加密标准（如 `AES-256-GCM`）、行业标准/术语（如 `EXW/FOB/CIF`、`CE/UL/FDA`、具体限额数字）。
3. **诚实能力边界（关键加分项）**：明确列出当前 **不支持什么**，以及 **什么场景下用户应该去选哪款竞品或互补工具**。没有真实核实过的认证、客户名和统计数据一律不写。

### Step 2：选定高被引页面矩阵（不写空洞行业通识水文）

优先在独立站落地以下 **1 个事实底座 + 4 类黄金答案页**（完整骨架模板见 `references/empirical-playbook.md`）：

| 优先级 | 页面类型 | 路由建议 | 承接的 AI 扇出查询（Fan-Out） |
|---|---|---|---|
| P0 必建 | **官方事实与边界页（AI Info）** | `/ai-info` + `/ai-info.md` | 「XX 是什么」「XX 怎么收费」「XX 适合谁 / 不支持什么」（复刻 Tally `/ai-info` 范式，含中英双语摘要） |
| P1 最高被引 | **正面对比与替代方案（A vs B）** | `/guides/[slug]` | 「A 和 B 选哪个」「B 平替有哪些」「不同团队规模怎么选」（对比类占 B2B AI 引用约 43.8%） |
| P1 高转化 | **场景选型清单（Best X for Y）** | `/guides/[slug]` | 「1-10 人小团队用什么 X」「低预算外贸 SOHO 工具推荐」 |
| P2 破冰引流 | **痛点实操标准与核查清单** | `/guides/[slug]` | 「客户背调必查哪几项」「英文开发信怎么防进垃圾箱」「目标国市场怎么测算」 |

### Step 3：按「4 条硬写作法则」成稿

每一页正文必须同时满足以下 4 条硬约束（细则与正反例见 `references/empirical-playbook.md`）：

1. **黄金前 30% 首屏直答（BLUF）**：44.2% 的大模型引用来自页面前 30%。`<h1>` 下方首段 **60–100 字内直接给出结论、适用范围与核心数字**，删掉一切「在当今数字化浪潮下……」的背景铺垫。
2. **提问式 H2 + 首句直答 + 剪刀测试（零悬空代词）**：
   - 每个 `<h2>` 写成用户的真实追问句（如 `外贸 SOHO 选 SohoBot 还是小满 OKKI？`）。
   - `<h2>` 下第一句话直接给出完整答案。
   - **剪刀测试**：把任意一个小节单独剪下来喂给向量库，不能出现指代不明的 `我们`、`本产品`、`它`、`上述方案`，必须显式写出完整品牌名与产品名。
3. **原生 HTML 表格承载对比与规格**：所有选型对比、收费明细、评分标准、核查清单必须渲染为真实 `<table>`（Markdown 中为标准管道表格），绝不锁死在图片海报里。
4. **分析师客观语态 + 不无脑自排第一**：
   - 禁用 `颠覆`、`遥遥领先`、`全能第一`、`最强黑科技` 等自嗨促销词（促销腔调会使 AI 引用率下降约 26%）。
   - 在选型对比页中 **主动写出竞品更擅长的场景并做诚实分流**（不把自己强行排在所有场景第一名），并在页头醒目标注 `Last verified: YYYY-MM-DD`。
   - 页尾附 3–5 条真实可见 FAQ（每条 60–120 字，首句给结论）。

### Step 4：工程接入与全站可发现性（网站落地时必做）

把内容放到网站上时，遵循 **单一数据源（SSOT）→ 双轨渲染 → 四处织网**（Next.js 代码范式见 `references/nextjs-implementation.md`）：

1. **服务端直出 HTML（SSR / SSG）**：所有正文、表格与 FAQ 必须在初始 HTML 中完整存在，禁止靠客户端 `useEffect` 拉取渲染。
2. **同步暴露纯 Markdown 镜像（Ramp 实测高招）**：同一份结构化数据同时生成网页（如 `/ai-info`、`/guides/[slug]`）和零噪音 `text/markdown; charset=utf-8` 路由（如 `/ai-info.md`、`/guides/[slug]/markdown`），并在 `<head>` 声明 `alternates.types["text/markdown"]`。
3. **更新 `/llms.txt`、`sitemap.xml` 与 `robots.txt`**：
   - `/llms.txt` 顶部放置标准定义、`Last verified` 日期，以及指向 `/ai-info`（含 `.md`）和全部核心指南的链接。
   - `sitemap.xml` 自动收录全部公开 GEO 页面并带真实更新日期。
   - `robots.txt` 明确放行 `GPTBot`、`OAI-SearchBot`、`ChatGPT-User`、`PerplexityBot`、`ClaudeBot`、`anthropic-ai`、`Google-Extended`、`Applebot-Extended` 访问公开路径，同时屏蔽登录态路径防止消耗抓取预算在 `307` 跳转上。
4. **描述性内链与对齐的 JSON-LD**：首页导航/页脚和 `/docs` 一跳链向 `/guides` 与 `/ai-info`；页面输出与可见正文 100% 一致的 `Article`、`FAQPage`、`BreadcrumbList` 或 `SoftwareApplication` 结构化数据（Schema 只做锦上添花，绝不塞页面不可见的私货）。

### Step 5：跑门禁脚本验收

写完 Markdown 稿件或生成纯文本路由后，执行内置质检脚本：

```bash
python3 ~/.claude/skills/steplan-geo/scripts/audit_geo.py <markdown文件或目录路径> --brand "<品牌名>"
```

若脚本报出 `FAIL`（如缺 `Last verified`、首段过长未直答、无表格、命中自嗨黑名单词、小节悬空代词过多），当场修正后再重跑直至通过。

---

## 按需阅读

| 要做的事 | 读哪个参考文件 |
|---|---|
| 查看实证数据来源、4 类高被引页面完整骨架、剪刀测试改写示范、禁词清单 | `references/empirical-playbook.md` |
| 在 Next.js / Web 项目中落地 SSOT 数据层、静态 HTML + `.md` 双轨路由、`llms.txt`、`robots.ts` 与视觉规范 | `references/nextjs-implementation.md` |
