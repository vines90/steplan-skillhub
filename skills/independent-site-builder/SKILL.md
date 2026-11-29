---
name: independent-site-builder
description: B2B 外贸独立站（出海品牌站 / 产品目录站）差异化建站全流程：市场调研与竞品 IA 分析 → 按产品类别、目标市场、买家角色推导视觉方向（design matrix）→ 品牌命名 → AI 批量出图 → Next.js + Tailwind 内容与组件 → SEO（metadata / JSON-LD / sitemap / robots）→ Resend 询盘表单 → Vercel 部署与交付清单。刻意让每个站长得不一样，避免所有站都长成同一套暖色编辑风。当用户说「开发一个 XXX 的 B2B 外贸独立站 / 品牌站 / 产品站」「帮我做一个 XXX 行业的出海站」「用 Next.js + Vercel 搭一个 SEO 友好的产品站」「再做一个独立站，要跟之前完全不同的风格」时使用。
---

# Independent Site Builder (B2B 外贸独立站)

技能目录：`~/.claude/skills/independent-site-builder/`（下文的 `references/`、`scripts/` 均相对于它）。

**Differentiated workflow** that creates unique sites based on:
- **Product category** (industrial equipment vs craft materials vs tech electronics)
- **Target markets** (cultural preferences, trust signals, content depth)
- **Buyer personas** (procurement vs engineer vs brand manager)

Reference implementations (study for patterns, don't clone visuals):
- **CALMURA Coatings** — craft materials aesthetic (warm, editorial, organic)
- **Jiamendexin Machinery** — industrial equipment aesthetic (precise, data-dense, modular)

## When to use

Trigger when the user asks for any of:

- 「开发一个 XXX 的 B2B 外贸独立站 / 品牌站 / 产品站」
- 「帮我做一个 XXX 行业的独立站 / 出海站」
- 「用 Next.js + Vercel 搭一个 SEO 友好的产品站」
- 「再做一个独立站，要跟之前完全不同的风格」

## Critical shift from CALMURA approach

**OLD (CALMURA-only)**: Every site looked like warm editorial paint catalog
**NEW (Differentiated)**: 
- Industrial equipment → sharp, data-dense, geometric
- Craft materials → warm, editorial, organic  
- Tech electronics → dark, minimal, futuristic
- Textile fashion → visual-first, fluid, asymmetric
- Food ingredients → fresh, certified, trust-forward

See **[design-matrix.md](references/design-matrix.md)** for the complete category-to-design mapping.

## High-level workflow (must follow in order)

```
1. Discover     → product category, target markets, buyer personas, tone
2. Research     → docs/market-research.md (market + competitor IA analysis)
3. Differentiate→ docs/design-strategy.md (category-based design decisions)
4. Brand        → trade name + tagline + positioning
5. Design       → docs/design-system.md (via awesome-design-md, BUT customized per matrix)
6. Visuals      → public/images/* (via seedream-imaging, category-appropriate style)
7. Content      → content/*.ts (structure varies by buyer persona)
8. Build        → Next.js + Tailwind, SEO-first, category-appropriate components
9. SEO          → metadata, JSON-LD, sitemap.ts, robots.ts
10. Form        → /api/contact + Resend (fields vary by persona)
11. Deploy      → vercel link → vercel deploy --prod
12. Handoff     → docs/待办-运营与配置.md
```

## Step 1-3: The Differentiation Phase (NEW)

Before any design decisions, complete this analysis:

### 1. Product Category Qualification
Ask: 产品属于哪个大类？
- **工业设备/机械** → sharp geometric, data-dense, blue-grey + orange accents
- **化工/涂料/建材** → warm editorial, organic curves, earth tones
- **电子/半导体** → dark futuristic, glassmorphism, electric accents
- **纺织/服装/皮革** → visual-first, fluid, fashion-forward colors
- **食品/农产品** → fresh, certified, trust-forward, green + warm
- **医疗器械** → clinical, reassuring, clean blues + soft whites
- **包装/印刷** → creative, portfolio-style, showcase-centric
- **SaaS/软件** → minimal, dashboard-inspired, gradient accents

### 2. Target Market Mapping
Ask: 主要卖给哪些地区？
- **北美** → bold, high-contrast, ROI-focused, action-oriented
- **西欧** → minimal, data-dense, sustainability-first, compliance-heavy
- **北欧** → extremely clean, natural materials, low-saturation
- **中东** → luxury, gold accents, large imagery, premium cases
- **东南亚** → energetic, growth-focused, flexible terms
- **东亚** → detail-obsessed, quality proof, precise specs

### 3. Buyer Persona Prioritization
Ask: 谁是主要决策者？
- **采购经理** → price/MOQ/lead time upfront, quick quote CTA
- **技术工程师** → specs/CAD/samples, download-focused
- **品牌经理** → visual quality/customization, portfolio CTA
- **企业主** → one-stop capability, trust stories, call scheduling
- **QA/合规经理** → certifications front and center, audit requests

### 4. Output: docs/design-strategy.md
Create this document before design-system.md:

```markdown
# Design Strategy — {Brand}

## Strategic Decisions
| Dimension | Choice | Rationale |
|-----------|--------|-----------|
| Product Category | {category} | Drives visual metaphor |
| Primary Market | {market} | Drives trust signals |
| Buyer Persona | {persona} | Drives IA priority |
| Brand Archetype | {archetype} | Drives tone |

## Design Direction
- **Visual Metaphor**: {e.g., "engineering blueprint", "material sample book", "tech dashboard"}
- **Color Family**: {e.g., "industrial blue-grey", "warm earth tones", "dark tech"}
- **Font Personality**: {e.g., "geometric precision", "craft heritage", "futuristic clean"}
- **Layout Density**: {e.g., "high (engineer-friendly)", "low (breathing room)"}
- **Component Style**: {e.g., "sharp corners", "organic curves", "glass panels"}

## Unique Components Needed
- {component 1 for this category}
- {component 2 for this buyer}
- {component 3 for this market}

## Content Structure
Different from CALMURA's default:
- Home: {different section priority}
- Products: {different card design}
- Contact: {different form fields}
```

## Required external skills

1. **awesome-design-md** — pick a base system, THEN customize via design-matrix
2. **seedream-imaging** (or `jimeng-t2i-v40`) — generate visuals matching the category aesthetic

## Category-specific component variations

Don't reuse the same components. Adapt by category:

### Industrial Equipment
```typescript
// components/SpecTable.tsx — data-dense, technical
// components/ProductCard.tsx — thumbnail + key specs visible
// components/Hero.tsx — equipment photo + floating spec cards
// contact form fields: machine_model, production_volume, power_requirements
```

### Craft Materials
```typescript
// components/SwatchStrip.tsx — color samples horizontal
// components/ProductCard.tsx — large image + texture focus
// components/Hero.tsx — atmospheric scene + elegant copy
// contact form fields: project_type, color_preference, sample_quantity
```

### Tech Electronics
```typescript
// components/DataSheet.tsx — downloadable PDFs prominent
// components/ProductCard.tsx — minimal + status indicators
// components/Hero.tsx — dark background + product renders
// contact form fields: integration_requirements, volume_forecast, technical_contact
```

## Critical defaults that are non-obvious

### A. Path with Chinese characters → use Webpack, not Turbopack

Next.js 16 defaults to Turbopack, which **panics on UTF-8 paths** (e.g.
`独立站/环保艺术漆`). Always set scripts to:

```json
{
  "scripts": {
    "dev": "next dev --webpack -p 3000",
    "build": "next build --webpack"
  }
}
```

And in `vercel.json` set `"buildCommand": "npm run build"` so production also
uses Webpack.

### B. China network can't reach `next/font/google` at build time

Local `npm run build` fails with `ECONNRESET` to fonts.googleapis.com.
**Vercel build is fine** (US region). For purely local builds in China, either
switch to a self-hosted font or run from a VPN. Never block on local build —
deploy to Vercel to verify.

### C. `npm install` from China to npmjs.org also unstable

Use the China mirror for installs:

```bash
npm install --registry=https://registry.npmmirror.com --no-audit --no-fund
```

Vercel's build environment uses the default registry without issue.

### D. Symlink to ASCII path if local Next dev still chokes

```bash
ln -sfn "/Users/<user>/.../独立站/<project>" /Users/<user>/<project-ascii>
```

Then `cd /Users/<user>/<project-ascii> && npm run dev`.

### E. `NEXT_PUBLIC_SITE_URL` must be set on Vercel Production

Otherwise `canonical`, OG, sitemap, and JSON-LD will use the wrong host.
Add it before the first deploy that anyone shares.

## Image generation conventions

**Critical**: The image style must match the design category, not reuse CALMURA's warm editorial look.

| Category | Image Style | Lighting | Color Treatment |
|----------|-------------|----------|-----------------|
| Industrial | Sharp product photography, workshop scenes | Bright even | Neutral, slight cool |
| Craft Materials | Texture close-ups, atmospheric interiors | Warm natural | Warm tones, soft |
| Tech Electronics | 3D renders, macro circuit shots, dark field | Dramatic contrast | Electric accents on dark |
| Textile Fashion | Draped fabrics, runway, detail shots | Fashion editorial | Saturation varies by brand |
| Food Ingredients | Farm-to-lab, raw materials, certifications | Bright clean | Fresh, appetizing |

See [image-prompt-guide.md](references/image-prompt-guide.md) for prompt patterns.

## SEO checklist

Every site MUST satisfy [seo-checklist.md](references/seo-checklist.md) before deploy.
Key items:

- `metadataBase` set; per-page `generateMetadata` with `canonical`.
- JSON-LD: Organization (root), Product + BreadcrumbList (product pages),
  Article (guide pages), BreadcrumbList (industry/solution pages).
- `app/sitemap.ts` covers all dynamic slugs; `app/robots.ts` references it.
- Real `public/logo.svg` exists (referenced by Organization JSON-LD).
- `lang="en"` (or whatever target market), `<main id="main">`.

## Contact form & data persistence

Default = **email-only via Resend**, no database. The route is at
`app/api/contact/route.ts`.

**Category-specific form fields** (don't copy CALMURA's paint-focused fields):

```typescript
// Industrial equipment
{ company, contact, email, machine_interest, production_volume, power_available, timeline }

// Craft materials
{ company, contact, email, project_type, color_preference, sample_quantity, application_area }

// Tech electronics
{ company, contact, email, product_interest, integration_requirements, volume_forecast, technical_specs }

// Textile
{ company, contact, email, material_interest, end_use, quantity_needed, delivery_market }
```

## Deployment recipe

```bash
cd <project>
vercel link --yes --project <slug>          # links to your Vercel team/project scope
vercel deploy --prod --yes                  # production
# then in Vercel dashboard, set:
#   NEXT_PUBLIC_SITE_URL, RESEND_API_KEY, LEAD_EMAIL_TO, LEAD_EMAIL_FROM
# and Redeploy once
```

After deploy, always write `docs/待办-运营与配置.md` for the user.

## Anti-patterns

- ❌ **Copying CALMURA's warm editorial aesthetic for industrial equipment** — engineers want data, not atmosphere
- ❌ **Using the same nav structure for every site** — industrial sites need "Specs" prominent; fashion sites need "Collections"
- ❌ **Same contact form fields regardless of product** — MOQ matters for commodities, integration specs matter for tech
- ❌ **Generic "Get a Quote" CTA for all** — engineers want "Download Spec", brand managers want "Request Sample"
- ❌ **Using Turbopack on Chinese paths** → Turbopack panic.
- ❌ **Hardcoding the production URL in `content/site.ts`** instead of reading `process.env.NEXT_PUBLIC_SITE_URL`.
- ❌ **Returning `{ ok: true }` from the contact API when email actually failed** — user thinks form works while leads silently drop.
- ❌ **Generating images one-by-one without category-appropriate style** — batch via Python script with category-specific `BRAND_STYLE`.
- ❌ **Skipping `generateStaticParams`** — those pages won't pre-render and hurt both SEO and TTFB.
- ❌ **Writing all content inline in JSX** — Always lift to `content/*.ts` so copy reviewers can edit without touching components.

## When in doubt

1. **Read [design-matrix.md](references/design-matrix.md)** — find your product category's design direction
2. **Study the CALMURA reference** — for infrastructure patterns (JSON-LD, contact API, sitemap)
3. **Don't clone CALMURA's visuals** — they were specific to craft materials category

## Reference implementations (for code patterns only)

参考实现放在本机「独立站」工作区里（例如 `环保艺术漆`、`铝型材冲压设备`），按下面的目录结构取代码模式；只学结构与工程做法，不要照抄它的配色与版式：

```
<独立站项目>/
├── docs/
│   ├── market-research.md
│   ├── design-system.md          # Study format, not colors
│   └── 待办-运营与配置.md
├── content/{site,products,industries,solutions,guides}.ts
├── components/                     # Study structure, customize visuals
├── app/                            # Study JSON-LD patterns, routing
├── scripts/gen_images.py           # Study batch script pattern
└── tailwind.config.ts / next.config.mjs / vercel.json
```
