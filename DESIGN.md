---
version: alpha
name: Olly Social
description: Visual identity for Olly Social — AI agent for social media engagement, comment generation, virality prediction, and growth automation.
colors:
  primary: "#0C9488"
  primary-dark: "#0A7A72"
  primary-darker: "#086B64"
  primary-light: "#14B8A6"
  primary-muted: "#50C4AA"
  accent: "#10B981"
  accent-emerald: "#10B981"
  accent-soft: "#A3D0D6"
  accent-purple: "#9089FC"
  accent-coral: "#FA898F"
  surface: "#FFFFFF"
  surface-alt: "#F9FAFB"
  surface-muted: "#F3F4F6"
  surface-hero-from: "#FFFFFF"
  surface-hero-via: "#F9FAFB"
  surface-hero-to: "#FFFFFF"
  on-surface: "#1F2937"
  on-surface-muted: "#6B7280"
  on-surface-light: "#9CA3AF"
  foreground: "#1F2937"
  background: "#FFFFFF"
  border: "#D1D5DB"
  border-light: "#E5E7EB"
  border-subtle: "#E5E7EB"
  white: "#FFFFFF"
  dark: "#030712"
  dark-surface: "#030712"
  dark-surface-alt: "#111827"
  dark-hero-from: "#030712"
  dark-hero-via: "#111827"
  dark-hero-to: "#030712"
  gray-50: "#F9FAFB"
  gray-400: "#9CA3AF"
  gray-500: "#6B7280"
  gray-600: "#4B5563"
  gray-700: "#374151"
  gray-800: "#1F2937"
  gray-900: "#111827"
  gray-950: "#030712"
  teal-500: "#14B8A6"
  teal-600: "#0D9488"
  teal-700: "#0F766E"
  green-500: "#22C55E"
  star: "#FBBF24"
  star-amber: "#FBBF24"
  success: "#10B981"
  error: "#EF4444"
  warning: "#F59E0B"
  indigo-accent: "#4F46E5"
typography:
  headline-display:
    fontFamily: calFont
    fontSize: 56px
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: -0.03em
  headline-lg:
    fontFamily: calFont
    fontSize: 40px
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: -0.02em
  headline-md:
    fontFamily: calFont
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: -0.015em
  headline-sm:
    fontFamily: calFont
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.01em
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 1.6
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
  label-md:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.3
  label-sm:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: 500
    lineHeight: 1.2
  caption:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
  stat:
    fontFamily: calFont
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1
    letterSpacing: -0.02em
  nav-link:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.5
rounded:
  sm: 4px
  md: 8px
  lg: 12px
  xl: 16px
  2xl: 20px
  3xl: 24px
  full: 9999px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 48px
  3xl: 64px
  section-y: 48px
  container-max: 1280px
  gutter: 24px
  card-padding: 16px
shadows:
  sm: "0 1px 2px rgba(0,0,0,0.05)"
  md: "0 4px 6px rgba(0,0,0,0.07)"
  lg: "0 10px 15px rgba(0,0,0,0.08)"
  xl: "0 20px 25px rgba(0,0,0,0.1)"
  card-hover: "0 12px 40px rgba(12,148,136,0.12)"
  dark: "0 4px 24px rgba(0,0,0,0.4)"
gradients:
  hero-page: "linear-gradient(to bottom, #FFFFFF, rgba(249,250,251,0.5), #FFFFFF)"
  hero-page-dark: "linear-gradient(to bottom, #030712, rgba(17,24,39,0.5), #030712)"
  orb-1: "linear-gradient(to top right, #0C9488, #10B981)"
  orb-2: "linear-gradient(to top right, #14B8A6, #0C9488)"
  orb-3: "linear-gradient(to top right, #0C9488, #10B981)"
  cta-hover: "linear-gradient(to right, #0C9488, #14B8A6)"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.white}"
    typography: "{typography.label-md}"
    rounded: "{rounded.lg}"
    padding: 12px 24px
  button-primary-hover:
    backgroundColor: "{colors.primary-light}"
  button-secondary:
    backgroundColor: "{colors.white}"
    textColor: "{colors.gray-900}"
    typography: "{typography.label-md}"
    rounded: "{rounded.lg}"
    padding: 12px 24px
  button-secondary-border:
    borderColor: "{colors.border}"
  button-ghost:
    backgroundColor: transparent
    textColor: "{colors.gray-900}"
    typography: "{typography.nav-link}"
  card:
    backgroundColor: "{colors.white}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.xl}"
    padding: "{spacing.card-padding}"
    borderColor: "{colors.border-light}"
    shadow: "{shadows.sm}"
  card-feature:
    backgroundColor: "{colors.white}"
    rounded: "{rounded.xl}"
    padding: 16px
    borderColor: "{colors.border}"
  card-pricing-featured:
    borderColor: "{colors.primary}"
    shadow: "{shadows.card-hover}"
  badge-popular:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.white}"
    typography: "{typography.label-sm}"
    rounded: "{rounded.full}"
  badge-follower:
    backgroundColor: "{colors.surface-muted}"
    textColor: "{colors.teal-700}"
    typography: "{typography.caption}"
    rounded: "{rounded.full}"
  input-field:
    backgroundColor: "{colors.white}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.lg}"
    padding: 12px 16px
    borderColor: "{colors.border-subtle}"
  gradient-orb:
    backgroundGradient: "{gradients.orb-1}"
    opacity: 0.2
    opacityDark: 0.1
    aspectRatio: "1155/678"
    rotate: 30deg
  avatar:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.white}"
    typography: "{typography.label-sm}"
    rounded: "{rounded.full}"
    size: 32px
  nav-link-hover:
    underlineColor: "{colors.teal-500}"
    underlineHeight: 2px
    transition: "width 300ms ease"
  step-number:
    typography: "{typography.label-md}"
    textColor: "{colors.teal-600}"
  audience-pill:
    backgroundColor: "{colors.surface-muted}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.full}"
  extension-popup:
    backgroundColor: "{colors.white}"
    rounded: "{rounded.lg}"
    shadow: "{shadows.lg}"
  floating-engage-icon:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.white}"
    rounded: "{rounded.full}"
    shadow: "{shadows.md}"
---

# Olly Social Design System

## Overview

Olly Social is the **world's #1 AI agent for social media** — comment generation, auto replies, post ideas, summaries, and virality prediction across LinkedIn, X, Instagram, TikTok, and 8+ more platforms. Delivered primarily as a **Chrome extension** with dashboard, docs, and Olly API.

**Brand personality:** Energetic, approachable, growth-oriented. Credible for B2B founders and agencies; fast and friendly for creators and small businesses.

**Target audience:** Founders, social media managers, marketers, influencers, agencies, students networking, and API integrators.

**Emotional tone:** Modern SaaS with **momentum** — light surfaces, teal-emerald energy, social proof everywhere. Users should feel engagement is **fast** (one click), **scalable** (automation), and **still human** (brand voice, review before post).

**Core product metaphors:**
- **Amplify** — visibility, followers, leads ("impossible to ignore")
- **One click** — highlight → comment; comment box presets
- **AI sidekick** — augments the human; not a faceless bot
- **Virality signal** — predict before publish

**Voice & copy:**
- Outcome-first: "10x More Leads, Followers & Visibility", "Supercharge Your Social Game"
- Feature names: AI Comment Generator, Virality Predictor, Auto Commenter, One Click Comment, Custom Actions
- Trust: "5K+ Active Users", "4.5 Chrome Store Rating", "4.7/5 from 56 reviews"
- Audience labels: creators · small businesses · agencies
- Reassurance: "No credit card required", "Founder Support" on free tier

## Colors

Palette: **teal (#0C9488) → emerald (#10B981)** gradients on **white / gray-50** (light mode first). Built on Tailwind + shadcn-style `background` / `foreground` semantics.

### Core palette

| Token | Hex | Tailwind ref | Usage |
|-------|-----|--------------|-------|
| `primary` | `#0C9488` | custom / teal-600 | CTAs, logo accents, orbs, extension chrome |
| `primary-light` | `#14B8A6` | teal-500 | Hover, orb-2 gradient start, link underline |
| `accent` | `#10B981` | emerald-500 / green-500 | Gradient ends, success |
| `primary-muted` | `#50C4AA` | — | Soft teal fills, icon tints |
| `accent-purple` | `#9089FC` | indigo-adjacent | Illustration accent only |
| `on-surface` | `#1F2937` | gray-800 | Headlines, nav text |
| `on-surface-muted` | `#6B7280` | gray-500 | Body, FAQ answers |
| `on-surface-light` | `#9CA3AF` | gray-400 | Captions, placeholders |
| `surface` | `#FFFFFF` | white | Cards, page base |
| `surface-alt` | `#F9FAFB` | gray-50 | Hero gradient mid, alt sections |
| `border` | `#D1D5DB` | gray-300 | Card borders, dividers |
| `star` | `#FBBF24` | amber-400 | Review stars only |
| `error` | `#EF4444` | red-500 | Form errors |
| `dark` | `#030712` | gray-950 | Dark mode page shell |

### Semantic usage

| Role | Token | Usage |
|------|-------|-------|
| Primary action | `primary` | Get Started for Free, Get Started Now, Upload |
| Hover / active | `primary-light` | Button hover, focus rings |
| Body text | `on-surface` / `foreground` | H1–H3, card titles |
| Secondary text | `on-surface-muted` | Descriptions, pricing subcopy |
| Page background | `surface` + `hero-page` gradient | Marketing sections |
| Card | `white` + `border-light` + `shadow-sm` | Features, pricing, reviews |
| Nav hover | `teal-500` underline | `bg-teal-500` 2px bar, width 0→100% |
| Decorative | `gradient-orb` | Hero only; never on dense UI |
| Teal text accent | `teal-600`, `teal-700` | Links, follower badges, step numbers |

### Dark mode

| Element | Light | Dark |
|---------|-------|------|
| Page gradient | white → gray-50 → white | gray-950 → gray-900 → gray-950 |
| Text | gray-900 | gray-100 / foreground |
| Orbs opacity | 20% / 10% | 10% / 5% |
| Cards | white | gray-900 with subtle border |

Use `dark:` variants on hero orbs and section backgrounds; marketing site is **light-first**.

## Typography

**Dual stack:** Cal Sans (`font-cal`) for display + stats; Inter (`font-sans`, antialiased) for UI and long copy.

| Level | Class / token | Size | Weight | Use |
|-------|---------------|------|--------|-----|
| Display | `text-5xl`–`text-6xl` + calFont | 48–56px | 700 | Hero: "Make your business impossible to ignore" |
| H2 | `text-3xl`–`text-4xl` + calFont | 28–36px | 600–700 | Section titles, pricing header |
| H3 | `text-xl`–`text-2xl` | 20–24px | 600 | Card titles, feature names |
| Body | `text-base` / `text-lg` | 16–18px | 400 | Paragraphs, FAQ |
| Small | `text-sm` | 14px | 400 | Feature blurbs, nav |
| Caption | `text-xs` | 12px | 400–500 | Handles, metadata, badges |
| Stat | calFont `text-4xl`+ | 36–48px | 700 | "5K+", "$9.99", star rating |

**Hero headline pattern:** Mixed weight — key phrase can use `font-bold` emphasis inside calFont line.

**Fallback:** `Inter, system-ui, sans-serif` for body; `Cal Sans, system-ui, sans-serif` for display.

## Layout

**Container:** `max-w-7xl` (1280px), centered, `px-4`–`px-6` (16–24px).

**Section rhythm:**
- Default vertical padding: `py-12` (48px)
- Hero: full viewport min-height feel with centered stack (headline → subcopy → CTA → trust stats)
- Alternating bands: white ↔ `bg-gray-50` or gradient hero

**Hero structure:**
```
[Nav]
[Gradient page bg + 3× gradient orbs]
  H1 + subcopy
  Primary CTA
  Stat row (5K+ users | 4.5 rating)
[Logo strip / Trusted by...]
[Watch Demo]
```

**Grids:**
| Section | Mobile | Desktop |
|---------|--------|---------|
| Feature steps | 1 col | 1 col stacked (numbered 01–06) |
| Creator social proof | 1 col | 2–3 col cards |
| Pricing | 1 col | 2 col (Free + Monthly) |
| FAQ | 1 col accordion | same |
| Testimonials | carousel | 1 card visible, paginated |

**Full-bleed:** Hero orbs use `w-screen` breakout (`left-1/2 -translate-x-1/2`) with large aspect-ratio blobs.

**Extension UI density:** Tighter padding (8–12px), smaller type (`text-sm`), fixed-width popup — not marketing whitespace.

## Elevation & Depth

Depth via **soft shadows + borders**, not heavy neumorphism.

| Level | Treatment |
|-------|-----------|
| 0 — Page | Flat gradient or white / gray-50 |
| 1 — Card | `border` + `shadow-sm`; hover → `shadow-md` |
| 2 — Featured pricing | `shadow-card-hover` teal tint, optional primary border |
| 3 — Dropdown / extension popup | `shadow-lg` or `shadow-xl` on white panel |
| 4 — Floating Auto Engage | `shadow-md` on circular teal FAB |

**Hover motion:**
- Cards: subtle `-translate-y-0.5` or scale `1.01` (optional)
- Nav links: teal underline grow `w-0 → w-full`, 300ms
- Buttons: background shift to `primary-light`

**Gradient orbs (signature):**
- 3 blobs, `aspect-[1155/678]`, rotated ~30°, `bg-gradient-to-tr`
- Orb 1 & 3: `#0C9488 → #10b981`, opacity 20% (10% dark)
- Orb 2: `#14b8a6 → #0C9488`, opacity 10% (5% dark)
- Responsive width: ~36rem mobile → ~72rem desktop

No glassmorphism on marketing pages; extension may use light backdrop on overlays.

## Shapes

| Element | Radius |
|---------|--------|
| Buttons (primary) | `rounded-lg` (8–12px) |
| Cards | `rounded-xl` (16px) |
| Large panels / pricing | `rounded-2xl` |
| Badges (Most Popular) | `rounded-full` |
| Avatars | `rounded-full` |
| Inputs | `rounded-lg` |
| Extension popup | `rounded-lg` |
| Step pills / audience tags | `rounded-full` |

**Avoid:** sharp 0px marketing cards; all-primary CTAs as full pills (reserve `rounded-full` for badges).

## Components

### Buttons

**Primary:** `bg-[#0C9488]` or `bg-teal-600`, `text-white`, `font-semibold`, `rounded-lg`, px-6 py-3. Labels: "Get Started for Free", "Get Started Now", "Post Review".

**Secondary:** White bg, `text-gray-900`, `border border-gray-200`, same radius.

**Ghost / nav:** `text-gray-900`, hover `text-gray-600`, animated `bg-teal-500` underline.

**Text link:** `text-teal-600` / `text-teal-700`, no underline default; underline on hover for "Learn more →".

### Navigation

- Logo: Olly icon (`icon-2.png`) + wordmark
- Links: text-sm, gray-900, underline-on-hover pattern
- Right cluster: secondary link + primary CTA
- Mobile: hamburger → drawer (same tokens)

### Hero trust stats

Inline row below CTA:
- Large calFont number (`5K+`, `4.5`)
- Small muted label (`Active Users`, `Chrome Store Rating`)
- Optional divider between stats

### Feature step cards (01–06)

- Step index: `01`–`06` in `text-teal-600`, calFont or semibold Inter
- Title: calFont H2 pattern
- Body: gray-500/600 paragraph
- Optional: embedded screenshot or browser chrome mock at card bottom

### Audience pills

Segment toggles: **creators** · **small businesses** · **agencies**
- Inactive: `bg-gray-100` `text-gray-800` `rounded-full` px-4 py-2
- Active: primary bg or teal text on white with border

### Feature trio cards (bottom CTA section)

Three columns: AI Comment Generator, Smart Analysis, Lightning-Fast Post Ideas
- Icon + H3 + short description + section-level CTA

### Creator / social proof cards

- Handle (`@username`)
- Follower count badge: uppercase caption, teal-700 on muted pill
- Used in horizontal scroll or grid on homepage

### Pricing cards

**Free Forever:** $0, feature checklist, softer CTA

**Monthly (Most Popular):**
- `badge-popular` on card
- Price: `$9.99` calFont + per-user note
- Subline: "100 LLM Credits"
- User count selector: 1 / 5 / 10 / 20 users
- Feature bullets with checkmarks
- Link: API Cost calculator (secondary)

**Enterprise block:** Darker text panel, consultation CTA, bullet list of enterprise features

### Testimonials

- Star row: `text-amber-400` (5 stars)
- Quote: gray-700 body
- Author + `@handle`
- Carousel controls: Prev / Next, page indicator `1 / 7`
- Inline "Write a Review" form: name, star picker, textarea, submit

### FAQ

- Accordion rows, gray-900 question, gray-600 answer
- Footer link: Contact support → `/contact-sales`
- "Show N More Questions" expander

### Extension & in-product UI

**Chrome popup:**
- Header: logo, settings gear
- Toggles: Enable, Sync
- Model / LLM provider selector
- License key field
- Compact `shadow-lg` panel, Inter `text-sm`

**In-page floating UI:**
- Olly icon docked right edge
- Hover → "Auto Engage" and action menu
- Highlight popup: Comment button + custom action emojis (☺️ indicators)

**Auto Commenter control window:**
- Small top-right panel
- Progress / stop control
- Minimize for background mode (Mac app)

**Comment generator popup:**
- Appears on text selection
- Primary "Comment" action
- Persona / preset chips

### Form inputs

- White bg, `border-gray-200`, `rounded-lg`
- Focus: ring `teal-500` / primary
- Error: `text-red-500` helper below
- Review form on homepage follows same pattern

### Icons

- **Lucide** stroke icons, 1.5–2px weight
- Sizes: 16px inline, 20–24px feature headers
- Color: `text-teal-600` on white cards; white on primary buttons

### Platform mentions (copy, not separate brand colors)

Use platform-neutral Olly chrome when showing multi-platform support; optional small platform logos in grayscale or official colors only in illustrative screenshots — not in core token set.

## Motion

- Nav underline: `transition-all duration-300`
- Orb parallax: subtle (optional), no aggressive animation
- Carousel: slide or fade between testimonials
- CTA: no bounce; prefer color/opacity shift
- Extension: instant popup on selection (snappy, <200ms feel)

## Accessibility

- Contrast: `#0C9488` on `#FFFFFF` for buttons (check AA for small text)
- Body secondary: use `#6B7280` on white, not lighter than `#9CA3AF` for long paragraphs
- Focus visible on all interactive elements (teal ring)
- Don't rely on color alone for "Most Popular" — include label text

## Do's and Don'ts

**Do:**
- Use teal–emerald hero orbs at low opacity for energy
- Lead with growth metrics and real creator handles
- Use Cal Sans for hero, section titles, and pricing numerals
- Use Inter for FAQ, feature body copy, and extension UI
- Keep marketing **light mode first**; support dark hero gracefully
- Show numbered product story steps (01–06)
- Pair automation messaging with human review / brand voice
- Use `text-amber-400` only for star ratings

**Don't:**
- Use legacy deep teal `#264E57` (BGBlur) — Olly primary is `#0C9488`
- Use warm cream page backgrounds (`#FFFFF7`) — use white / gray-50
- Use `accent-purple` as primary CTA color
- Use heavy drop shadows or neon gradients on cards
- Use stock "robot brain" hero art — prefer extension UI and social proof
- Promise zero human oversight on automated comments
- Mix a third display font family on one screen
- Use `rounded-full` for main CTAs (reserve for badges/pills)

## Tailwind quick reference

```html
<!-- Primary CTA -->
<button class="rounded-lg bg-[#0C9488] px-6 py-3 text-sm font-semibold text-white hover:bg-[#14B8A6]">
  Get Started for Free
</button>

<!-- Nav link -->
<a class="text-sm text-gray-900 transition-colors hover:text-gray-600">
  <span class="block">Features</span>
  <span class="h-0.5 w-0 bg-teal-500 transition-all group-hover:w-full" />
</a>

<!-- Hero orb -->
<div class="bg-gradient-to-tr from-[#0C9488] to-[#10b981] opacity-20" />
```

---

*Extracted from [olly.social](https://www.olly.social) and [app.olly.social](https://app.olly.social). Tokens reflect the marketing site and extension-adjacent UI as of May 2026. Confirm Cal Sans and Inter licensing before use outside Olly products.*
