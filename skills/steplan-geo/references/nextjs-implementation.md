# 独立站 GEO 工程接入蓝图（Next.js App Router 范式）

把写好的 GEO 内容放到网站上时，核心目标是：**人类访客读起来清爽克制，搜索引擎与 AI 爬虫抓起来零阻碍、零噪音、零漂移**。以下范式已在 SohoBot（`sohobot.cc`）生产构建验证。

---

## 一、单一数据源（SSOT）架构

不要把同一套事实在页面 JSX、`JSON-LD`、`llms.txt` 和 Markdown 里手工各抄一遍（后续改价格或功能极易前后打架）。统一建一个类型安全的数据模块 `lib/geo-content.ts`：

```ts
export const GEO_LAST_VERIFIED = "2026-11-29";

export interface GeoTable {
  headers: string[];
  rows: string[][];
}

export interface GeoSection {
  id: string;
  index: string;
  navLabel: string;
  question: string;      // 提问式 H2
  directAnswer: string;  // H2 下首句直答（含完整品牌实体名）
  paragraphs?: string[];
  table?: GeoTable;      // 渲染为原生 HTML <table> 与 Markdown 管道表
  bullets?: { term: string; text: string }[];
  note?: string;
}

export interface GeoGuide {
  slug: string;
  category: string;
  title: string;
  metaTitle: string;
  description: string;
  publishedAt: string;
  updatedAt: string;
  readingMinutes: number;
  bluf: string;          // 首屏前 30% 核心直答（60–100 字）
  keyTakeaways: string[];
  sections: GeoSection[];
  faq: { q: string; a: string }[];
  relatedSlugs: string[];
}
```

在同一文件内导出 `renderAiInfoMarkdown()` 和 `renderGuideMarkdown(guide)`，直接把结构化对象序列化为干净的 Markdown 文本。这样 **HTML 页面、JSON-LD 结构化数据、纯 Markdown 接口三者永远严格一致**。

---

## 二、静态 HTML + 纯 Markdown 双轨路由

### 1. HTML 文章页（SSG 静态预渲染）

`app/guides/[slug]/page.tsx` 与 `app/ai-info/page.tsx` 使用默认 **Server Component** 配合 `generateStaticParams()`：

- 在 `generateMetadata` 中同时声明 `canonical` 与 Markdown 替代版本：
  ```ts
  alternates: {
    canonical: `${SITE_URL}/guides/${guide.slug}`,
    types: {
      "text/markdown": `${SITE_URL}/guides/${guide.slug}/markdown`,
    },
  }
  ```
- 页面结构严格遵守语义标签层级：
  - 全页唯一 `<h1>`
  - `<h1>` 下紧接 `Last verified` 徽章与 `.geo-bluf` 首屏核心结论卡
  - 每个章节为 `<section id="...">` + 提问式 `<h2>` + `.geo-direct-answer` 首句直答
  - 表格使用原生 `<table><thead><tbody>`（首列行头用 `<th scope="row">`，移动端横向滚动包裹 `overflow-x: auto`，**不要在窄屏把表格行用 JS 条件卸载**）
  - FAQ 使用原生 `<details><summary>`，首项默认 `open`，所有 `<p>` 答案在服务端初始 HTML 中全部直出

### 2. 纯 Markdown 镜像路由（供大模型与 Agent 零噪音抓取）

- `app/ai-info.md/route.ts` → 暴露 `https://example.com/ai-info.md`
- `app/guides/[slug]/markdown/route.ts` → 暴露 `https://example.com/guides/[slug]/markdown`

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

## 三、`llms.txt`、`sitemap.ts` 与 `robots.ts` 联动清单

1. **`public/llms.txt`**：
   - 开头用 `>` 一句话写明标准定义，紧跟 `Last verified: YYYY-MM-DD`。
   - 列出产品真实关键事实与能力边界。
   - 设立 `## AI Fact Sheet & Selection Guides` 区块，同时贴出 HTML 链接与 Markdown 链接：
     ```markdown
     - [官方事实与边界说明（AI Info）](https://example.com/ai-info) | [Markdown 版](https://example.com/ai-info.md): 标准定义、真实单价与适用边界
     - [2026 XX 工具选型对比](https://example.com/guides/tools-comparison) | [Markdown 版](https://example.com/guides/tools-comparison/markdown): 四款主流工具横向对比与分流建议
     ```
2. **`app/sitemap.ts`**：
   - 自动遍历静态公开路由与 `GEO_GUIDES`，填入每篇文章真实的 `updatedAt` 作为 `lastModified`（不要每次请求都塞无意义的当前秒级时间，保持真实修订时间）。
   - 登录页和后台路由一律不进 `sitemap.xml`。
3. **`app/robots.ts`**：
   - 明确对主流 AI 检索爬虫（`GPTBot`、`OAI-SearchBot`、`ChatGPT-User`、`PerplexityBot`、`ClaudeBot`、`anthropic-ai`、`Google-Extended`、`Applebot-Extended`）设置 `allow: "/"`，同时补上 `disallow: AUTH_GATED_PATHS`（防止爬虫在需登录路由反复抓 `307` 浪费配额）。
4. **站内内链（1 跳可达）**：
   - 官网首页顶栏导航、首页页脚、`/docs` 顶栏/页脚都放上「获客/选型指南（`/guides`）」与「AI 事实说明（`/ai-info`）」真实 `<a href>` 链接。
   - 指南之间通过底部 `relatedSlugs` 用完整描述性标题互链（不用「点击这里」做锚文本）。

---

## 四、JSON-LD 对齐原则

- **首页（`/`）**：`Organization` + `WebSite` + `SoftwareApplication`（可通过 `subjectOf` 指向 `/ai-info`）。
- **事实页（`/ai-info`）**：`WebPage` + `SoftwareApplication` + `FAQPage`。
- **指南中心（`/guides`）**：`CollectionPage` + `ItemList`。
- **单篇指南（`/guides/[slug]`）**：`BreadcrumbList` + `Article`（含 `datePublished`、`dateModified`）+ `FAQPage`。
- **铁律**：`FAQPage` JSON-LD 里的每一道题与答案，必须与页面肉眼可见的 FAQ 区域逐字一致。

---

## 五、阶梯计划（Steplan）系网站排版规范

若目标网站属于阶梯计划（Steplan）或旗下产品（如 SohoBot、Step 1）：
- 遵循 `steplan-brand` 四色规范：文档与指南页以可读性为先，采用 **骨白底 `#F4F5F0` + 深空黑字 `#16171C` + 次级灰 `#62656C` + 细分割线 `#DEDFD8`**。
- **酸性绿 `#C8FF2E` 只做圆点与细装饰条**（如 `eyebrow` 前的 `6px` 圆点、提示条左侧细线），绝不用酸性绿在浅色背景上写字。
- 首屏 `.geo-bluf` 结论卡用纯白底 `#FFFFFF`、细边框加左侧 `4px solid #16171C` 竖线，干净醒目、克制专业。
