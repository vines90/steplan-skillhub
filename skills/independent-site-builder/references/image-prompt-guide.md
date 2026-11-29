# Image Prompt Guide (Seedream / Jimeng)

Visual coherence is the single biggest signal of "real brand". Achieve it
with **one** `BRAND_STYLE` constant appended to every prompt.

**Critical**: The image style must match the product category. Don't use CALMURA's warm editorial style for industrial equipment.

---

## Category-Specific BRAND_STYLE Templates

### Industrial Equipment (机械/设备)
```python
BRAND_STYLE_INDUSTRIAL = (
    "professional industrial product photography, sharp focus throughout, "
    "bright even lighting with soft shadows, "
    "neutral cool color palette (steel blue #2563eb, warning orange #f97316, light grey #f8fafc), "
    "clean workshop or white studio background, "
    "precision engineering aesthetic, "
    "no warm color cast, "
    "no text overlays, no logos, no watermark"
)
```

### Craft Materials (工艺材料/涂料)
```python
BRAND_STYLE_CRAFT = (
    "editorial fine-art photography, magazine cover quality, "
    "soft natural daylight or golden hour lighting, "
    "warm parchment-cream and earthy mineral palette "
    "(moss green #5d6b3a, clay ochre #b08560, warm off-white #f5f4ed, near-black #1a1a17), "
    "no cool blue tones, "
    "shallow depth of field, fine grain texture, "
    "artisan workshop or elegant interior environment, "
    "no text overlays, no logos, no watermark"
)
```

### Tech Electronics (电子/科技)
```python
BRAND_STYLE_TECH = (
    "futuristic product photography, 3D render quality, "
    "dramatic lighting with electric accent glows, "
    "dark background (deep space #0f172a or charcoal #1e293b), "
    "electric blue (#06b6d4) and purple (#6366f1) accent lighting, "
    "glass and metal materials, circuit patterns, "
    "minimalist composition, floating product aesthetic, "
    "no text overlays, no logos, no watermark"
)
```

### Textile Fashion (纺织/时尚)
```python
BRAND_STYLE_FASHION = (
    "high-end fashion editorial photography, "
    "soft directional lighting with subtle shadows, "
    "rich color saturation (rose, amber, or brand-specific tones), "
    "elegant draped fabrics, texture detail visible, "
    "studio or aspirational lifestyle background, "
    "shallow depth of field, "
    "luxury fashion campaign aesthetic, "
    "no text overlays, no logos, no watermark"
)
```

### Food Ingredients (食品/原料)
```python
BRAND_STYLE_FOOD = (
    "professional food and ingredient photography, "
    "bright clean natural lighting, "
    "fresh appetizing color palette (fresh green #16a34a, warm orange #f97316, clean white), "
    "farm-to-lab aesthetic, raw materials in natural state, "
    "laboratory or clean production environment, "
    "high clarity, hygienic presentation, "
    "no text overlays, no logos, no watermark"
)
```

### Medical/Healthcare (医疗/健康)
```python
BRAND_STYLE_MEDICAL = (
    "clinical product photography, "
    "bright even diffused lighting, "
    "clean sterile color palette (medical white #ffffff, trust blue #2563eb, soft green #10b981), "
    "white or light grey clinical background, "
    "precise composition, professional medical device aesthetic, "
    "high detail, reassuring and trustworthy mood, "
    "no text overlays, no logos, no watermark"
)
```

---

## Aspect ratio policy

| Use | Ratio | Pixel target | Notes |
|-----|-------|--------------|-------|
| Page hero | 16:9 | 2848x1600 | Above-the-fold, full-bleed |
| Product portrait | 4:5 | 1600x2000 | Hero of product detail page |
| In-scene shot | 16:9 | 2848x1600 | Product applied in real environment |
| Material swatch / detail | 1:1 | 1600x1600 | Close-up texture / sample chip |
| Brand craft / factory | 4:3 | 2304x1728 | Process / hands-on / capability |
| Tech render | 16:9 or 1:1 | 2848x1600 | 3D product visualization |

---

## Prompt anatomy

```
<subject> + <composition> + <surface/material specifics> + <environmental context>
+ BRAND_STYLE_<CATEGORY>
```

### Category-Specific Examples

**Industrial — Good**
> "A precision CNC machining center in a clean modern factory, front three-quarter view, steel grey body with blue accent panels, polished metal surfaces, control panel visible, organized tool storage in background, " + BRAND_STYLE_INDUSTRIAL

**Craft — Good**
> "A close-up shot of hands rolling slaked lime putty onto a textured plaster wall in a sunlit Mediterranean kitchen, brass utensils blurred in background, organic imperfections visible, " + BRAND_STYLE_CRAFT

**Tech — Good**
> "A sensor circuit board floating against dark gradient background, subtle blue LED glows, microchips and connectors visible, reflective surface beneath, " + BRAND_STYLE_TECH

**Fashion — Good**
> "Luxury silk fabric draped elegantly, soft folds catching directional light, rich rose color with subtle sheen, minimalist studio background, " + BRAND_STYLE_FASHION

**Food — Good**
> "Organic raw ingredients arranged on clean white surface, fresh herbs, grains, and natural powders, laboratory glassware in soft focus background, " + BRAND_STYLE_FOOD

**Bad** (vague, category-mismatched)
> "A nice photo of a machine, " + BRAND_STYLE_CRAFT  # Wrong style for industrial!

---

## Required minimum image set per project

For a 5-product / 4-industry site:

```
Heroes (5)            : home, industries hub, about/factory, service, contact
Per product (3 each)  : portrait + scene + detail/spec  → 5 × 3 = 15
Per industry (1 each) : application scene               → 4
Brand/capability (2)  : factory, process, team        → 2
Total                 : ≥26 images
```

Smaller catalogs scale down proportionally.

---

## Category-Specific Image Requirements

### Industrial Equipment
- **Hero**: Equipment in clean factory setting, operator optional
- **Product portrait**: Front or three-quarter view, white/clean background
- **Scene**: Equipment in operation, production environment
- **Detail**: Control panel, precision parts, specification plates
- **Capability**: Factory floor, QC process, packaging

### Craft Materials
- **Hero**: Atmospheric application scene (room, wall, surface)
- **Product portrait**: Material sample or packaging, texture visible
- **Scene**: Finished application in beautiful interior
- **Detail**: Texture close-up, color swatches, hand applying material
- **Capability**: Artisan at work, raw materials, quality check

### Tech Electronics
- **Hero**: Dark background with product glow, futuristic
- **Product portrait**: Floating product, 3D render style
- **Scene**: Product integrated in system, dashboard, application
- **Detail**: Circuit board, connectors, micro-components
- **Capability**: Clean room, testing lab, engineering team

### Textile Fashion
- **Hero**: Full-bleed fabric or fashion scene, editorial
- **Product portrait**: Draped fabric, texture and color focus
- **Scene**: End product (garment, upholstery), lifestyle context
- **Detail**: Weave pattern, stitching, hardware
- **Capability**: Loom, dyeing process, quality inspection

### Food Ingredients
- **Hero**: Fresh raw materials, farm or clean facility
- **Product portrait**: Product in packaging or natural state
- **Scene**: Application in food production, laboratory
- **Detail**: Texture close-up, granules, purity
- **Capability**: Farm, processing facility, certification docs

---

## Operational rules

- Always pass `watermark=False` and `response_format="url"`.
- Download to `public/images/` with kebab-case filename matching what
  `content/*.ts` expects.
- **Idempotent**: skip generation if file exists and is >1KB.
- Use a `ThreadPoolExecutor` with 4-6 workers — Seedream tolerates this.
- **Category consistency**: Never mix BRAND_STYLE templates within one site.
- After generation, eyeball the set as a contact sheet. If 1-2 outliers
  break visual coherence, re-run only those names: `python scripts/gen_images.py name1.jpg name2.jpg`.

---

## Anti-patterns

- ❌ **Using warm editorial style for industrial equipment** → looks fake
- ❌ **Using dark tech aesthetic for food ingredients** → looks suspicious
- ❌ Different lighting moods across hero images → site looks like a stock-photo collage.
- ❌ Including "logo" or "label" in prompt → Seedream invents fake brand text.
- ❌ Asking for "professional product photo" without scene context → sterile output.
- ❌ Mixing category palettes (warm craft + cool industrial) within one site.
- ❌ Forgetting to specify "no text overlays" → garbled text appears in image.
