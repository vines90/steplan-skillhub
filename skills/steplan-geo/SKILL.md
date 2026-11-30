---
name: steplan-geo
description: 外贸独立站与出海产品官网通用 GEO（生成式引擎优化 / AI 搜索优化）诊断、内容创作与工程落地。面向 B2B 制造工厂出口站、工贸一体品牌站及跨境产品官网，让海外采购商与目标用户在 ChatGPT、Perplexity、Claude、Google AI Overviews、DeepSeek 中检索供应商或选型时优先命中并引用。涵盖基线排雷（旧域名 301、首页 H1 品类直给、消除图片参数表与隐藏 Tab）、供应商/产品事实底座（/ai-info）、5 类高被引采购页面（工艺材质与供应路线对比、验厂与清关认证清单、MOQ/箱规/装柜速查、量化出货与检测案例 /cases、结构化产品页）、黄金前 30% 直答（BLUF）、双语剪刀测试、HTML + 纯 Markdown 双轨路由、多语种 hreflang、Schema 对齐及 AI 反向探针验收。
---

# 外贸独立站通用 GEO 内容与工程方法论

让外贸 B2B 独立站（OEM/ODM 源头工厂站、工贸一体出口站、跨境品牌与工具官网）被 ChatGPT、Perplexity、Claude、Google AI Overviews 等生成式搜索准确抓取、信任并在采购推荐中优先引用。

技能目录：`~/.claude/skills/steplan-geo/`（下文的 `references/`、`scripts/` 均相对于它）。

## 核心认知：海外买家怎么用 AI 找供应商，AI 又怎么挑信源？

海外进口商、批发商与采购经理如今直接在 AI 里下达复合筛选指令（如 *"Find 5 CE-certified commercial heat pump OEM manufacturers in China with MOQ under 100 units and 30-day lead time"*）。大模型背后做两件事：

1. **查询扇出（Query Fan-Out）**：把长采购需求拆成一组具体的行业检索词（`[品类] OEM manufacturer CE MOQ`、`[材质A] vs [材质B] industrial application`、`[品类] 20GP 40HQ loading capacity`、`[目标国] import certification checklist`），且**高频使用英文检索全球索引**。
2. **段落切片（Passage Chunking）与证据过滤**：抓回网页后，淘汰两类传统外贸站重灾区——① 通篇 *"Welcome to XX / Best Quality & Lowest Price"* 的空洞口号站；② 把核心规格表、公差参数全做成一张 JPG 详情长图导致爬虫眼盲的站。只摘录**首段直给结论、原生 HTML 表格列清硬指标、诚实标注能力边界**的页面。

---

## 执行流程（7 步通用闭环）

### Step 0：基线体检与实体统一（动笔前必查 4 项）

先检查现有独立站是否存在会废掉后续努力的结构性硬伤：

1. **域名与历史站权重合并**：排查是否存在旧域名、测试子域名、旧版 `/landing` 或带参数重复页仍返回 `200 OK` 分流主站权重，必须配置 `301` 永久重定向至唯一规范域名（Canonical）。
2. **语种对齐与 `hreflang` 闭合**：面向海外买家的外贸独立站必须以地道行业英语（及德/西/法/阿等目标市场母语）为主阵地；若站点含多语种版本（如 `/` 与 `/en`、`/de`），必须双向声明 `rel="alternate" hreflang="..."` 与 `x-default`。
3. **首页与核心品类页 `<h1>` 去口号化**：检查首页 `Title` 与 `<h1>` 是否直给**「核心品类身份 + 制造/供应方式 + 关键认证或目标买家」**（例如 *"OEM & ODM Aluminum Pergola Manufacturer for Global Importers & Hospitality Projects"*），替换掉不知所云的品牌感叹句。
4. **消灭前端隐藏 DOM 与死图参数表**：排查产品参数表、规格书切换卡（React/Vue `useState` 条件卸载的未激活 Tab）、手风琴 FAQ 是否在服务端初始 HTML 中缺失；把锁在 JPG/PNG 海报里的技术参数解放为真实 HTML `<table>`。

### Step 1：盘点核实硬事实与诚实边界（严禁编造）

动笔前从企业资料、产品手册或代码配置中提取真实事实表，缺关键数字先向用户确认：

1. **企业与供应底座**：法定英文全称、建厂年份、所在产业带城市、厂房面积/产线数/月产能、自主开模或研发能力。
2. **贸易与技术硬指标**：HS 编码、材质牌号/公差标准（如 `316L`、`DIN/ASTM`）、真实持有的认证及测试指令号（如 `CE-LVD/EMC`、`UL`、`FDA`、`SABER`、`BSCI`、`ISO 9001`）、标准 MOQ、打样天数、大货交期、箱规净毛重与 `20GP / 40GP / 40HQ` 实装量、支持的贸易术语（`EXW / FOB / CIF / DDP`）。
3. **诚实承接边界（高信任度关键项）**：明确写出**不接什么单**（如：不做 1 件跨境电商零售一件代发、不接无授权仿牌定制、某特种认证需买方共担测试费），并在行业选型中客观指出其他工艺或供应路线更适合的场景。无核实依据的产能、客户名与认证一律不写。

### Step 2：规划外贸独立站「1 + 5」高被引页面矩阵

不要写泛泛的“行业新闻动态”，优先落地以下 **1 个供应商事实底座 + 5 类黄金采购答案页**（完整中英骨架见 `references/empirical-playbook.md`）：

| 优先级 | 页面体裁 | 推荐路由 | 承接的海外买家 / AI 扇出查询 |
|---|---|---|---|
| P0 必建 | **供应商/产品官方事实页（Supplier / AI Fact Sheet）** | `/ai-info`（或 `/company-facts`）+ `.md` | *"Who is [Brand]? MOQ, certifications, factory capacity, lead time & boundaries"* |
| P1 高被引 | **双轴选型对比页（Spec & Sourcing Comparison）** | `/guides/[slug]` | ① **技术路线对比**（材质/工艺/标准 A vs B）；② **采购渠道对比**（源头 OEM 厂 vs 贸易商 vs 平台通货 / 不同产区对比） |
| P1 强背书 | **量化出货与检测基准案例页（Case Studies & Benchmarks）** | `/cases` + `/cases.md` | 真实产线/实验室/装柜实拍图 + 可复核工程与交付漏斗（打样周期、检测数据、整柜方案、成本结构；签有 NDA 的客户做匿名行业归类） |
| P1 高意图 | **目标国准入认证与验厂核查清单（Compliance & QC Guide）** | `/guides/[slug]` | *"EU CE/REACH requirements for [Product]"*、*"9-point factory audit checklist before paying deposit"* |
| P2 促询盘 | **MOQ、FOB 成本构成与装柜速查页（MOQ & Container Guide）** | `/guides/[slug]` | *"How many [Product] fit in a 20GP/40HQ?"*、*"OEM tooling cost vs unit FOB price tiers"* |
| P2 转询盘 | **GEO 结构化产品/品类规格页（Spec-Table Product Page）** | `/products/[slug]` | 含原生 HTML 参数表、应用场景表、定制选项表（OEM/Private Label）与采购 FAQ |

### Step 3：按「4 条硬写作法则」成稿

每一页（无论英文站还是中文站）必须同时满足以下 4 条硬约束（中英正反例见 `references/empirical-playbook.md`）：

1. **黄金前 30% 首屏直答（BLUF）**：44.2% 的 AI 引文摘自页面前 30%。`<h1>` 下第一段直接给出明确结论与核心数字区间（英文控制在 **30–80 words**，中文控制在 **50–220 字**），删掉一切 *"In today's rapidly evolving global market..."* 废话铺垫。
2. **提问式 H2 + 首句直答 + 双语剪刀测试（零悬空代词）**：
   - 正文 `<h2>` 采用真实买家的自然提问句或对比句（`How / What / Why / Which / vs`）。
   - `<h2>` 下第一句话直接给出完整判断。
   - **剪刀测试**：任意小节被单独切出进入向量检索时必须自洽——段首严禁出现无品牌先行词的 `We / Our factory / Our product / It` 或 `我们 / 本厂 / 本公司 / 本产品 / 它`，必须显式写出企业/品牌英文或中文名称。
3. **原生 HTML `<table>` 承载规格、MOQ 与对比**：所有技术参数、认证对照、MOQ 梯度、装柜尺寸与对比维度一律输出标准表格（禁止只贴图片表格）。
4. **工程师/采购顾问客观语态 + 时效戳**：
   - 严禁中式外贸自嗨词（英文禁 `world-leading`、`best quality and lowest price`、`No.1 manufacturer`、`unparalleled`、`top-notch`；中文禁 `颠覆`、`遥遥领先`、`行业最强`、`黑科技`）。
   - 页头标注 `Last verified: YYYY-MM-DD`，页尾附 3–6 条真实可见采购 FAQ（覆盖 MOQ、样品政策、交期、认证、付款方式）。

### Step 4：工程落地与爬虫零阻碍暴露

代码实现细节（以 Next.js 为例，理念同样适用于 Astro / Nuxt / Shopify Headless / WordPress）见 `references/nextjs-implementation.md`：

1. **单一数据源（SSOT）驱动双轨输出**：同一份结构化数据同时生成 **SSR/SSG 静态 HTML 网页** 与 **零噪音 `text/markdown; charset=utf-8` 镜像路由**（并在 `<head>` 声明 `alternates.types["text/markdown"]`）。
2. **`/llms.txt`、`sitemap.xml` 与 `robots.txt` 协同**：
   - `/llms.txt` 汇总企业标准定义、核心产品线、认证、MOQ 区间及指向 `/ai-info`、`/cases`、核心选型指南的 HTML 与 `.md` 链接。
   - `robots.txt` 显式放行 `GPTBot`、`OAI-SearchBot`、`ChatGPT-User`、`PerplexityBot`、`ClaudeBot`、`anthropic-ai`、`Google-Extended`、`Applebot-Extended`，屏蔽私有后台与购物车结算等无索引价值路径。
3. **贴合业务实体的 JSON-LD**：
   - 制造工厂 / 实物出口独立站：`Organization` + `Product`（或产品集合 `ItemList`）+ `Article` + `FAQPage`。
   - 跨境工具 / SaaS 独立站：`Organization` + `SoftwareApplication` + `Article` + `FAQPage`。
   - **铁律**：JSON-LD 字段与页面可见正文 100% 一致，绝不塞隐藏关键词。

### Step 5：跑双语门禁脚本验收

对生成的英文或中文 Markdown 稿件 / `.md` 镜像路由执行内置质检脚本：

```bash
python3 ~/.claude/skills/steplan-geo/scripts/audit_geo.py <markdown文件或目录路径> --brand "<品牌英文或中文名>"
```

脚本会自动识别中英文语种，检查 `Last verified`、BLUF 首段词数/字数、提问式 H2 占比、原生表格、中英自嗨黑名单词、段首悬空代词与实体归属密度，报 `FAIL` 或 `WARN` 需修正至全绿通过。

### Step 6：海外买家视角 AI 反向探针（上线调优）

上线并向 Google Search Console / Bing Webmaster Tools 提交 `sitemap.xml` 后，定期用以下两组「无品牌预设探针」检验并迭代：

1. **盲测召回探针**：在无历史上下文窗口模拟海外采购商提问（如 *"Recommend reliable [Product] OEM suppliers for [Target Country] distributors with [Cert] and MOQ around [N]"*）。
2. **漏推归因与缺口反问**：若未被推荐，继续追问模型：
   - *"Why didn't you include [Brand / Domain] in your first recommendation? Did you break the query into sub-criteria where its public pages lacked verifiable data?"*
   - *"Check [Domain]. As a B2B buyer evaluating suppliers, which specific specifications, certifications, case metrics, or domain canonical issues are missing or unclear for you to cite it confidently?"*
   根据模型暴露出的检索词拆解路径或抓取错位（如误抓旧域名、缺少某项测试标准表），定向回补站内表格与站外行业名录（展会官方名录、行业协会、B2B 垂直媒体、第三方评测）共现信源。

---

## 按需阅读

| 要做的事 | 读哪个参考文件 |
|---|---|
| 查看实证研究结论、中英双语剪刀测试示范、外贸禁词表、供应商 `/ai-info` / 双轴对比 / 装柜速查 / `/cases` 完整模板 | `references/empirical-playbook.md` |
| 查看独立站 SSOT 数据层、HTML + `.md` 双轨路由、多语种 `hreflang`、实物 `Product` 与工具 `SoftwareApplication` Schema 代码范式 | `references/nextjs-implementation.md` |
