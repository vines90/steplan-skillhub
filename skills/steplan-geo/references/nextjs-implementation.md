# 外贸独立站 GEO 工程落地蓝图（SSR / 双轨 Markdown / 多语种 / Schema）

把外贸独立站改造成「人类采购商看着专业可信、搜索引擎与 AI 爬虫抓起来零阻碍零噪音」的技术标准。以下代码以 Next.js App Router 为例，核心架构原则同样适用于 Astro、Nuxt、Shopify Hydrogen 或定制外贸站。

---

## 一、上线前四大工程排雷（Step 0 必查）

1. **历史域名与重复路径 `301` 归一**：
   若企业曾用过旧域名、二级测试域名或旧版 `/landing`、`/index.php` 路径，必须在 Nginx / Cloudflare / Vercel 层配置 **`301 Permanent Redirect`** 指向唯一主域名，严禁新老域名同时返回 `200 OK` 造成品牌实体分裂。
   ```nginx
   server {
       listen 80;
       listen 443 ssl;
       server_name old-factory-domain.com preview.brand.com;
       return 301 https://www.brand.com$request_uri;
   }
   ```
2. **多语种站点双向 `hreflang` 声明**：
   外贸独立站常有英文主站（`/` 或 `/en`）与德语（`/de`）、西语（`/es`）或中文页。每个对应页面必须在 `<head>` 中互相指向并指定 `x-default`：
   ```ts
   alternates: {
     canonical: `${SITE_URL}/en`,
     languages: {
       en: `${SITE_URL}/en`,
       de: `${SITE_URL}/de`,
       "zh-CN": SITE_URL,
       "x-default": `${SITE_URL}/en`,
     },
     types: {
       "text/markdown": `${SITE_URL}/en.md`,
     },
   }
   ```
3. **禁止用客户端条件卸载隐藏参数表与 FAQ**：
   外贸站常见的「规格参数 / 包装物流 / 认证下载 / 常见问题」多 Tab 组件，**严禁写成 `{activeTab === 1 && <PackagingTable />}`**（会导致其余 Tab 在初始 SSR HTML 中完全消失！）。必须全部渲染进初始 DOM，用原生 `hidden={activeTab !== idx}` 控制显隐：
   ```tsx
   {tabs.map((panel, idx) => (
     <div key={panel.id} role="tabpanel" hidden={activeTab !== idx}>
       {panel.content}
     </div>
   ))}
   ```
4. **告别「一张 JPG 详情长图走天下」**：
   阿里国际站搬过来的独立站最常犯的致命错误是把产品规格表、尺寸图全部切进几兆大小的切片长图里。必须将核心参数抽成原生 HTML `<table><thead><tbody>`，图片仅展示外观、产线、证书与应用场景并填写精准描述性 `alt`。

---

## 二、单一数据源（SSOT）+ HTML / 纯 Markdown 双轨输出

不要在页面组件、`JSON-LD`、`llms.txt` 里分别手抄参数（改一次 MOQ 或价格就会前后矛盾）。统一维护类型安全的数据模块（如 `lib/geo-content.ts`）：

```ts
export const GEO_LAST_VERIFIED = "2026-11-30";

export interface GeoTable {
  headers: string[];
  rows: string[][];
}

export interface GeoSection {
  id: string;
  index: string;
  navLabel: string;
  question: string;      // 自然提问式 H2
  directAnswer: string;  // H2 下首句直答（自带企业/品牌主语）
  image?: string;        // 真实产品/车间/检测/工作台实拍图
  imageAlt?: string;
  paragraphs?: string[];
  table?: GeoTable;      // 同步渲染为 HTML <table> 与 Markdown 管道表
  bullets?: { term: string; text: string }[];
  note?: string;
}

export interface GeoGuide {
  slug: string;
  lang?: "en" | "zh-CN" | "de" | "es";
  category: string;
  title: string;
  metaTitle: string;
  description: string;
  publishedAt: string;
  updatedAt: string;
  readingMinutes: number;
  bluf: string;          // 首屏前 30% 核心结论（英文 30–80 words / 中文 50–220 字）
  keyTakeaways: string[];
  sections: GeoSection[];
  faq: { q: string; a: string }[];
  relatedSlugs: string[];
}
```

### 同步暴露纯 Markdown 镜像路由

同一份数据同时渲染：
- 人类与搜索引擎访问的静态 HTML：`/ai-info`、`/cases`、`/guides/[slug]`
- AI 检索器零噪音读取的纯文本 Markdown：`/ai-info.md`、`/cases.md`、`/guides/[slug]/markdown`

```ts
import { NextResponse } from "next/server";
import { GEO_GUIDES, getGeoGuide, renderGuideMarkdown } from "@/lib/geo-content";

export const dynamic = "force-static";

export function generateStaticParams() {
  return GEO_GUIDES.map(guide => ({ slug: guide.slug }));
}

export async function GET(
  _req: Request,
  { params }: { params: Promise<{ slug: string }> },
) {
  const { slug } = await params;
  const guide = getGeoGuide(slug);
  if (!guide) return new NextResponse("Not Found", { status: 404 });

  return new NextResponse(renderGuideMarkdown(guide), {
    status: 200,
    headers: {
      "Content-Type": "text/markdown; charset=utf-8",
      "Cache-Control": "public, max-age=3600, s-maxage=86400",
    },
  });
}
```

---

## 三、`robots.txt`、`sitemap.xml` 与 `public/llms.txt` 标准配置

1. **`robots.ts` 放行主流 AI 搜索爬虫**：
   明确允许 `GPTBot`、`OAI-SearchBot`、`ChatGPT-User`、`PerplexityBot`、`ClaudeBot`、`anthropic-ai`、`Google-Extended`、`Applebot-Extended` 抓取所有公开产品页、事实页与指南页；同时 `Disallow` 登录后台、API 与内部结算路由避免浪费抓取配额。
2. **`sitemap.ts` 动态聚合真实修订日期**：
   自动遍历首页、多语种入口、核心产品分类页、`/ai-info`、`/cases` 与全部 `GEO_GUIDES`，使用真实的 `updatedAt` 作为 `lastModified`。
3. **`public/llms.txt` 标准结构**：
   - 首段 `>` 一句话写清企业/品牌标准定义（主营品类、认证、MOQ、服务区域与核心优势）。
   - 紧跟 `Last verified: YYYY-MM-DD`。
   - 分点列出核实过的关键事实与不承接边界。
   - 列出指向 `/ai-info`（及 `/ai-info.md`）、`/cases`（及 `/cases.md`）、核心产品目录及选型指南的双轨链接。

---

## 四、按站点类型选用准确的 Schema.org 结构化数据（JSON-LD）

Schema 必须与页面可见文本 100% 对齐，按独立站业务形态二选一：

### A. 实物制造工厂 / 工贸出口独立站（最常见）

- **全站底座 / 首页**：`Organization`（含英文法定名、工厂地址 `PostalAddress`、联系邮箱、官方社媒 `sameAs`）+ `WebSite` + `FAQPage`。
- **产品详情页（`/products/[slug]`）**：`Product` + `BreadcrumbList` + `FAQPage`，利用 `additionalProperty`（`PropertyValue`）结构化声明 MOQ、HS Code、材质、认证与交期：
  ```json
  {
    "@context": "https://schema.org",
    "@type": "Product",
    "name": "6063-T5 Motorized Bioclimatic Aluminum Pergola",
    "sku": "APX-PERG-4030",
    "brand": { "@type": "Brand", "name": "ApexPergola" },
    "manufacturer": { "@id": "https://example.com/#organization" },
    "description": "CE-certified commercial aluminum pergola for hospitality and patio distributors. MOQ 10 sets, 25-day FOB lead time.",
    "additionalProperty": [
      { "@type": "PropertyValue", "name": "HS Code", "value": "9406.90" },
      { "@type": "PropertyValue", "name": "MOQ", "value": "10 sets" },
      { "@type": "PropertyValue", "name": "Certifications", "value": "CE (EN 13659), RoHS, ISO 9001" },
      { "@type": "PropertyValue", "name": "FOB Lead Time", "value": "20-25 days" }
    ]
  }
  ```
- **采购指南与对比页（`/guides/[slug]`）**：`BreadcrumbList` + `Article`（准确标注 `inLanguage` 如 `"en"` 或 `"zh-CN"`）+ `FAQPage`。

### B. 跨境软件 / 工具型独立站

- **首页与 `/en`**：`Organization` + `WebSite` + `SoftwareApplication`（注明 `applicationCategory`、`applicationSubCategory`、免费额度 `offers`、`featureList`）+ `FAQPage`。

---

## 五、视觉排版可读性准则

- **高对比度工程感排版**：指南、规格页与 `/ai-info` 优先采用浅色高可读纸感底色 + 深色正文，首屏 `.geo-bluf` 结论卡用左边框强调，让海外采购经理 5 秒扫完核心指标。
- **若站点属于阶梯计划（Steplan）系产品**：严格遵守 `steplan-brand` 四色规范（骨白 `#F4F5F0` + 深空黑 `#16171C` + 次级灰 `#62656C` + 分割线 `#DEDFD8`，酸性绿 `#C8FF2E` 仅作 `6px` 状态点与细装饰条，绝不用浅底绿字）。
