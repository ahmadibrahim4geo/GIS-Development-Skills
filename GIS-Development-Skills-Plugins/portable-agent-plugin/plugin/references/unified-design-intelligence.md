# Unified Design Intelligence System (UDIES — Web, Mobile, M3 & Bilingual UI)

> Consolidates Plan 01 §5 (`WEB-D01..15`, `M3-01..15`), Elaya AI Design & Redesign workflows, Vida Arabic RTL typography guidance, `UI/UX Pro Max`, `Modern Web Guidance`, and **Impeccable Priority #1** (`IMP-DES v1.0`).

## 1. Visual Architecture Stack & Non-Negotiable Quality Floor

1. **Primary Design Intelligence (`#1 Impeccable`):** Defines layout intent (`Persuade`, `Operate`, `Read`, `Experience`), typographic rhythm, visual hierarchy, color restraint, craft floor bans (no generic SaaS purple-gradient blobs, no multi-accent confetti cards, no clipped containers, no placeholder lorem ipsum).
2. **Browser Engineering Authority (`#2 Modern Web Guidance`):** Semantic landmarks, ARIA roles, keyboard focus visibility + dialog focus return, responsive containers (`min-w-0`), high-contrast themes, Core Web Vitals (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`), offline PWA resilience.
3. **Token & Industry Search (`#3 UI/UX Pro Max`):** Supplies domain palette, pairing, and checklist lookups (`scripts/web_guidance.py check`) once paired readiness is verified.

## 2. Material Design 3 Integration (`M3-01..15` — 13 Core Concepts)

Apply across modern Android, Flutter, and Material web interfaces:
1. Dynamic & semantic color roles (`primary`, `onPrimary`, `secondary`, `tertiary`, `surface`, `surfaceContainerLow..Highest`, `outline`, `error`) with verified WCAG `>= 4.5:1` text / `>= 3:1` UI contrast.
2. M3 Typographic scale (`Display`, `Headline`, `Title`, `Body`, `Label` with `line-height` & `clamp()` fluidity).
3. Shape scale (`none`, `extra-small` .. `full`) & consistent corner nesting radius arithmetic (`outer - padding = inner`).
4. Surface tonal elevation + scrims instead of muddy drop-shadow stacking.
5. State layers (`hover` 8%, `focus` 10%, `pressed` 10%, `dragged` 16%) visible cleanly across mouse/touch/keyboard.
6. Responsive Window Size Classes (`Compact <600px`, `Medium 600–839px`, `Expanded 840+px`) transitioning cleanly from bottom navigation bars to rails/drawers.
7. Expressive M3 spring physics (`spatial` vs `effects` curves) gated by `prefers-reduced-motion`.
8. Accessible Touch Targets (`>= 48x48dp` native, `>= 44x44px` web) with safe inset padding.
9. RTL mirroring for directional icons (arrows, drawers, steppers) while keeping LTR numerals/coordinates (`<bdi dir="ltr">`).

## 3. Elaya Redesign & Vida Arabic RTL Excellence

- **Existing Surface Audits (Elaya Pattern):** Inspect real computed CSS/tokens/layout before redesigning; preserve working domain routes, URLs, accessibility IDs, and owner brand marks (`Brand Kit 3.1`).
- **Arabic RTL Engineering (`WEB-D11..15`):** Pair expressive Latin display/sans with crisp Arabic UI families (`Cairo`, `IBM Plex Sans Arabic`, `Noto Sans Arabic`, `Tajawal`), increase Arabic line-height slightly (`1.55–1.75`) for diacritics/ascenders, wrap coordinates/SHAs/commands in `<bdi dir="ltr">`, test logical CSS (`margin-inline`, `padding-inline`, `inset-inline-start`), and verify live LTR/RTL toggle parity without horizontal overflow at `375px` and `1440px`.

## 4. Verifiable 8-Axis Design Rubric (`0–2` per Axis = `16` Max)

| Axis | `0` (Failing) | `1` (Acceptable Baseline) | `2` (Production Craft) |
|---|---|---|---|
| 1. Goal & Hierarchy | Unclear focal point / visual noise | Clear headline & CTA | Immediate visual hierarchy tuned to Surface Mode (`Persuade/Operate/Read/Experience`) |
| 2. Typography & RTL | Tight/tiny text, broken BiDi | Readable sizes, basic `dir="rtl"` | Harmonious Latin+Arabic scale, clean `<bdi>`, zero clipping |
| 3. Color & Contrast | Fails WCAG AA contrast | Passes 4.5:1 / 3:1 in primary mode | Harmonious semantic surface tokens, dark/light contrast, safe colorblind accents |
| 4. Spacing & Rhythm | Cramped or uneven alignment | Consistent grid gaps | Intentional macro/micro rhythm across desktop and mobile breakpoints |
| 5. Interactive States | Missing focus rings / dead affordances | Focus + hover present | Full focus-visible, keyboard Escape/Tab, loading/empty/error states |
| 6. Responsive Integrity | Horizontal scroll at 375px or broken modals | Wraps without overflow | Adaptive layout tuned across 375px mobile, 768px tablet, 1440px desktop |
| 7. Motion & Perf (`DES-MOTION-01`) | Janky layout-thrashing animations / ignores reduced motion | Compositor transforms + reduced-motion media query | Purposeful choreographed motion + static fallback with zero CLS |
| 8. Domain & Brand Authenticity | Generic template clones / lost brand identity | Domain copy accurate | Preserves Brand Kit / cartographic accuracy / GIS map readability cleanly |
