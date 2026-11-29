# SEO Checklist (must pass before deploy)

## Metadata

- [ ] `app/layout.tsx` defines `metadata.metadataBase = new URL(SITE.url)`.
- [ ] Root `metadata.title` uses `{ default, template: '%s | <Brand>' }`.
- [ ] Every dynamic page implements `generateMetadata` returning:
  - `title`, `description`, `keywords`
  - `alternates: { canonical: '/<full-route>' }`
  - `openGraph` with at least one image
- [ ] Static landing pages (`/products`, `/industries`, `/about`, etc.) export
      a `metadata` constant with their own `canonical`.

## Structured data (JSON-LD)

Inject via `<script type="application/ld+json" dangerouslySetInnerHTML>`.

- [ ] **Root layout**: `Organization` (name, url, logo, sameAs, contactPoint).
- [ ] **Product page**: `Product` (name, image[], description, brand,
      manufacturer, category, offers/AggregateOffer) + `BreadcrumbList`.
- [ ] **Guide page**: `Article` (headline, datePublished, author, publisher,
      mainEntityOfPage, description).
- [ ] **Industry / Solution page**: `BreadcrumbList`.

## Sitemap & robots

- [ ] `app/sitemap.ts` enumerates **every** route including dynamic slugs
      (loop over `PRODUCTS / INDUSTRIES / SOLUTIONS / GUIDES`).
- [ ] `priority` decreases from home (1.0) → category (0.85) → leaf (0.7).
- [ ] `app/robots.ts` allows `/`, disallows `/api/`, references `sitemap.xml`.
- [ ] `public/logo.svg` exists (referenced by Organization JSON-LD).

## Static generation

- [ ] All `[slug]` routes implement `generateStaticParams` and set
      `dynamicParams = false` (so unknown slugs 404 fast).
- [ ] `not-found.tsx` is branded, not the default Next 404.

## Content quality

- [ ] H1 per page is unique and matches `<title>`.
- [ ] At least 300 words of unique copy on each pillar page.
- [ ] Every product page links to ≥2 related industries/guides.
- [ ] Internal anchors use descriptive text, not "click here".

## Images

- [ ] Use `next/image` everywhere; provide `width`, `height`, `alt`.
- [ ] `alt` text describes the scene + brand context, not just file name.
- [ ] `sizes` set on hero/scene images.

## Performance

- [ ] Fonts via `next/font` with `display: 'swap'` and `variable`.
- [ ] No client components without reason — keep listings/details server-rendered.
- [ ] `<Suspense>` wraps any client component using `useSearchParams`
      (otherwise build fails).

## i18n / language

- [ ] `<html lang="<target>">` matches the actual copy language.
- [ ] Currency / units / date formats in copy match the target market.
- [ ] If multi-region: plan `hreflang` and locale routing in v2.

## Post-deploy

- [ ] `NEXT_PUBLIC_SITE_URL` set on Vercel Production = actual host.
- [ ] Redeploy after env var change.
- [ ] Add property in Google Search Console; submit `/sitemap.xml`.
- [ ] (Optional) Add same property in Bing Webmaster Tools.
- [ ] Spot-check 3 pages in [Rich Results Test](https://search.google.com/test/rich-results).
