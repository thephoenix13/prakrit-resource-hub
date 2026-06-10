# prakrit.ai — Brand & UI Style Guide

> Design language for the **public marketing site**, established in the Landing
> redesign (artera.io-inspired). Use this when building or editing the other
> public pages so the whole marketing surface stays consistent.
>
> **Last updated:** 2026-06-10 · **Reference build:** `src/pages/Landing.tsx`

---

## 1. Brand

- **Name:** **prakrit.ai** — always lowercase `prakrit` with the `.ai` in the
  terracotta secondary color (`text-secondary`). Never "Prakrit AI" in the logo lockup.
- **Product:** AI-powered personal & family health management — scan lab reports,
  get plain-language AI summaries, track medications and trends, in Hindi & English.
- **Maker / partner:** Digital 5 Inc. (footer: "In partnership with Digital 5 Inc.").
- **Tagline (hero):** "Understand your health, in plain language."
- **Voice:** Warm, clear, reassuring, jargon-free. Speak to "the common man" and
  caregivers, not clinicians. Short sentences. Lead with the human benefit, then the tech.

---

## 2. Design principles (artera.io-inspired)

1. **Clean white canvas.** White / off-white backgrounds, generous whitespace.
   Let content breathe — no heavy gradients or busy backgrounds.
2. **Bold sans, not serif.** Marketing headings are bold **sans-serif** (DM Sans),
   tight tracking. (The *app* keeps serif headings — see §8.)
3. **Forest green is the brand.** Deep forest green is the single primary accent,
   used sparingly on a white field. Terracotta is a secondary highlight only.
4. **Understated depth.** Thin borders + soft shadows on hover. Moderate radius.
   Avoid the old heavy "glow" / `shadow-health` treatment on marketing pages.
5. **Trust forward.** Lead with metrics, privacy, testimonials, and the FLM story.

---

## 3. ⚠️ Theme scoping (important)

The **authenticated app** uses a warm-sand background + serif headings, defined by
the global `:root` tokens in `src/index.css`. **Do not change those tokens** to
restyle marketing — it would re-theme the entire product.

Instead, the **marketing pages opt into the white/sans look locally** with explicit
Tailwind classes:

- Page root: `min-h-screen bg-white text-warm-900 font-sans`
- Headings: add `font-sans font-bold tracking-tight` (overrides the global serif `h1..h6` rule)
- Backgrounds: `bg-white` / `bg-warm-50` (never rely on `bg-background`, which is warm sand)

**Marketing pages:** `Landing`, `JoinWaitlist`, `PrakritGPT`, `Auth`, `DoctorAuth`.

---

## 4. Color palette

All colors already exist as Tailwind utilities (mapped to CSS vars in `index.css`).
Use the utility names — hex values are listed for reference only.

### Primary — Forest Green (the brand accent)
| Token | Utility | Hex | Use |
|---|---|---|---|
| primary / forest-800 | `bg-primary` `text-primary` `forest-800` | `#0d3b2e` | Primary buttons, logo, headings accent, dark bands |
| forest-700 | `forest-700` | `#145040` | — |
| forest-600 / glow | `forest-600` / `bg-primary-glow` | `#1c6852` | Button/link hover |
| forest-200 | `forest-200` | `#a8dccb` | Quote marks, subtle accents |
| forest-100 | `forest-100` | `#d6f0e7` | Chip/badge borders |
| forest-50 | `forest-50` | `#edf8f3` | Icon tiles, hero halo, light tint sections |

### Secondary — Terracotta (highlight only, used sparingly)
| Token | Utility | Hex | Use |
|---|---|---|---|
| secondary / terracotta-600 | `bg-secondary` `text-secondary` | `#c85b2a` | `.ai` in logo, eyebrow labels, accent CTA on dark |
| terracotta-500 | `terracotta-500` | `#d97445` | Accent button hover |

### Neutrals — Warm Stone (text, borders, surfaces)
| Token | Utility | Hex | Use |
|---|---|---|---|
| warm-900 | `text-warm-900` | `#1a1714` | Headings, primary text; dark footer bg |
| warm-600 | `text-warm-600` | `#5a544b` | Body copy |
| warm-500 | `text-warm-500` | `#756f64` | Muted / captions |
| warm-200 | `border-warm-200` | `#d4d0c8` | Card & section borders |
| warm-100 | `border-warm-100` | `#eae7e0` | Inner dividers |
| warm-50 | `bg-warm-50` | `#f6f4f0` | Alternating section bands, card headers |
| white | `bg-white` | `#ffffff` | Default page & card surface |

### Semantic — Health status (data only, never decoration)
| Utility | Hex | Use |
|---|---|---|
| `text-health-good` / `bg-health-good-light` | `#2a7a4b` / `#e8f5ee` | Normal / good values |
| `text-health-warning` / `bg-health-warning-light` | `#b87c0a` / `#fef6e0` | Borderline values |
| `text-health-critical` | `#b82a2a` | Critical values |
| `text-destructive` | `#b82a2a` | "✗" in comparisons, errors |

---

## 5. Typography

Fonts load in `index.css` (Google Fonts: DM Sans, DM Serif Display, DM Mono).

| Role | Family | Tailwind | Notes |
|---|---|---|---|
| Marketing headings | **DM Sans**, bold | `font-sans font-bold tracking-tight` | Must set `font-sans` to override the global serif heading rule |
| Body | DM Sans | `font-sans` (default on marketing) | `text-warm-600`, `leading-relaxed` |
| Data / metric values | DM Mono | `font-mono` | Lab values, numbers in the hero demo |
| Eyebrow label | DM Sans | `text-sm font-semibold uppercase tracking-wide text-secondary` | Sits above each section H2 |

**Heading scale (marketing):**
- Hero H1: `text-4xl md:text-5xl lg:text-6xl leading-[1.1]`
- Section H2: `text-3xl md:text-4xl`
- Card title: `text-lg` / `text-base`

---

## 6. Layout & spacing

- **Container:** `container mx-auto max-w-7xl px-4` (narrower content uses `max-w-4xl`/`max-w-5xl`).
- **Section rhythm:** `py-24` vertical padding. Alternate surfaces: white → `bg-warm-50 border-y border-warm-200` → white …
- **Section header block:** eyebrow label → H2 → one-line `text-lg text-warm-600` subhead, left-aligned in a `max-w-2xl` (team/CTA are centered).
- **Radius:** cards `rounded-2xl`, buttons/chips/icon-tiles `rounded-lg`/`rounded-xl`, big bands `rounded-3xl`. (Base `--radius` is `10px`.)
- **Grid gaps:** `gap-6` for card grids, `gap-5` for tighter module grids.

---

## 7. Component recipes

Copy these class patterns for consistency across pages.

**Primary button** (forest green): `<Button>` default variant — `bg-primary text-primary-foreground hover:bg-primary-glow`. Large CTA: add `size="lg" className="rounded-lg h-12 px-7 text-base"`.

**Secondary button** (outline): `<Button variant="outline">` — forest border on transparent.

**Accent button on dark bands:** `<Button variant="accent">` (terracotta), or glass: `bg-white/10 text-white border border-white/25 hover:bg-white/20`.

**Eyebrow label:**
```tsx
<p className="text-sm font-semibold uppercase tracking-wide text-secondary mb-3">Features</p>
```

**Chip / pill badge:**
```tsx
<div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-forest-50 text-primary text-sm font-medium border border-forest-100">
```

**Feature / content card:**
```tsx
<div className="group h-full rounded-2xl border border-warm-200 bg-white p-7 hover:border-forest-200 hover:shadow-md transition-all">
  <div className="w-12 h-12 rounded-xl bg-forest-50 flex items-center justify-center text-primary mb-5 group-hover:bg-primary group-hover:text-white transition-colors">
    {icon}
  </div>
  <h3 className="font-sans font-bold text-lg text-warm-900 mb-2">{title}</h3>
  <p className="text-warm-600 text-sm leading-relaxed">{desc}</p>
</div>
```

**Metric (stat):** icon + `text-2xl md:text-3xl font-bold tracking-tight text-warm-900` value, `text-sm text-warm-500` label, on a `bg-warm-50 border-y` band.

**Comparison (✗ vs ✓):** two cards — neutral `bg-warm-50 border-warm-200` with `<X className="text-destructive">`; highlighted `border-2 border-primary bg-forest-50` with `<Check className="text-health-good">`.

**Testimonial:** `rounded-2xl border border-warm-200 bg-white p-7`, `<Quote className="text-forest-200">`, initials avatar `bg-forest-50 text-primary`.

**Dark band (CTA / footer):** `bg-primary` (forest) for CTA with `gradient-mesh opacity-20` overlay; `bg-warm-900 text-warm-300` for the footer. White text, `text-forest-200` for muted-on-forest.

**Nav:** fixed; transparent at top → on scroll `bg-white/90 backdrop-blur-md border-b border-warm-200`. Logo left, links + Login + "Join Waitlist" CTA right, mobile `Sheet`.

---

## 8. Marketing vs. app — quick contrast

| | Marketing site | Authenticated app |
|---|---|---|
| Background | White / `warm-50` | Warm sand (`bg-background`) |
| Headings | **Sans** (DM Sans, `font-sans`) | Serif (DM Serif Display, default) |
| Shadows | Soft, hover-only (`shadow-md`) | Richer (`shadow-card`, `shadow-health`) |
| Source of style | Local Tailwind classes per page | Global `:root` tokens |

Keep them distinct on purpose — do not bleed the marketing white/sans look into app screens, or vice-versa.

---

## 9. Motion

- Use `ScrollReveal` (`@/components/ui/scroll-reveal`) for section entrances:
  `variant="fade-up" | "fade-left" | "fade-right" | "scale"`, stagger with `delay={index * 70}` (~60–100ms).
- Keep it subtle — reduced-motion is already honored globally in `index.css`.
- Retain the scroll-progress bar and scroll-to-top button patterns from `Landing.tsx`.

---

## 10. Iconography

- Library: **lucide-react**. Sizes: `w-4 h-4` (inline/buttons), `w-5 h-5` (cards/modules), `w-6 h-6` (feature tiles).
- Health icons live inside forest-tinted tiles (`bg-forest-50 text-primary`), flipping to `bg-primary text-white` on hover.

---

## 11. Page status

| Page | Route | Status |
|---|---|---|
| Landing | `/` | ✅ Redesigned (reference) |
| JoinWaitlist | `/join-waitlist` | ⬜ To restyle |
| PrakritGPT | `/prakrit-gpt` | ⬜ To restyle |
| Auth | `/auth` | ⬜ To restyle |
| DoctorAuth | `/doctor/auth` | ⬜ To restyle |

---

## 12. Placeholder content to replace before launch

- **Testimonials** in `Landing.tsx` are placeholders (marked with a code comment).
- **Social links** point to bare `linkedin.com` / `twitter.com` / `instagram.com`.
- **Privacy Policy** / **Terms of Service** footer links are inert (no pages yet).
- Hero demo lab values are illustrative.
