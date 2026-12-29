# Impeccable Integration Guide — Primary Design Intelligence (#1)

> Canonical specification for Addendum 04 (`IMP-DES v1.0`). Integrates [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (`d0a9235405a0e7878f6dc674679806d580fd5d8e`, `Apache-2.0`, `4.12.1`) as **PRIMARY DESIGN INTELLIGENCE (Priority #1)** across UDIES (`CONDITIONAL_SHARED`) while preserving `WEB-UI-PAIR-01`, `gis-ui-ux-design-testing` acceptance ownership, Brand Kit 3.1, WCAG 2.2 AA, Arabic RTL typography, security, and GIS scientific/cartographic correctness.

## 1. Precedence & Non-Overridable Safety Hierarchy (`IMP-ARCH-01..02`)

1. **User Requirements & Explicit Approved Design Brief (`The brief wins`)**
2. **Domain / Scientific / Cartographic Truth & GIS Layout Constraints**
3. **Security Guardian (`IMPECCABLE_LIVE_COPY_AGENT=off`, strict CSP, zero unsafe sinks)**
4. **Accessibility (`WCAG 2.2 AA`) & Bilingual Arabic RTL / LTR Readability**
5. **Approved Brand Kit (`Brand Kit 3.1`, official SVG logos, colors, owner credits)**
6. **Impeccable — Primary Design Intelligence (#1)** (design direction, hierarchy, critique, refinement, motion quality floor)
7. **Modern Web Guidance (`#2`)** — browser DOM, ARIA, CSS layout/focus, Core Web Vitals, PWA correctness
8. **UI/UX Pro Max (`#3`)** — secondary design-token / industry pattern catalog search (`scripts/web_guidance.py check`)

## 2. Routing, Exclusions & Surface Modes (`IMP-ROUTE`, `IMP-CONTEXT`)

- **Auto-Triggered (`CONDITIONAL_SHARED`) For:** Landing pages (`Persuade`), web apps/dashboards/GIS sidebars (`Operate`), documentation/changelogs (`Read`), 3D/canvas showcases (`Experience`), responsive websites, UI redesigns, component polish, motion design, UX copy, and native iOS/Android UI screens (`*.swift`, `*.kt`, XML/Compose, React Native/Flutter).
- **Explicit Exclusions (`NOT_APPLICABLE`):** Backend-only routes, SQL migrations, CLI scripts, `.pyt`/Processing headless geometry algorithms, and non-design typo/rename edits.
- **Native vs Desktop Host Boundary (`IMP-RT-01..06`):**
  - Upstream `audit.native.md` and `adapt.native.md` cover **iOS and Android** screens only.
  - Windows **WPF (`XAML`) and Qt (`.ui` / `PySide6`)** desktop GIS apps apply Impeccable *principles* (typography, spacing, visual hierarchy, restraint) while keeping Windows UI Automation (`gis-desktop-e2e-testing`) and `gis-ui-command-audit` as runtime authority — web detector scans stay `NOT_RUN`.

## 3. Complete 24-Command & Utility Crosswalk (`IMP-CAP`)

| Category | Commands & Utilities | Canonical Mapping in Repository |
|---|---|---|
| Context & Discovery (`4+1`) | `init` (`teach` alias), `shape`, `document`, `extract` | Aligns with `PRODUCT.md`/`DESIGN.md`, `adaptive-controller.md` (`Direct/Guided/Deep`), and existing UI component boundaries. |
| Evaluation (`2`) | `critique`, `audit` (`audit.native.md` for iOS/Android) | Maps directly to UDIES 8-axis `0–2` scoring (`critique`) + WCAG/perf/integrity (`audit`) under `gis-ui-ux-design-testing`. |
| Refinement (`6`) | `polish`, `bolder`, `quieter`, `distill`, `harden`, `onboard` | Executes targeted design refinement while banning silent copy overwrites (`Refinement preserves; redesign replaces`). |
| Enhancement (`6`) | `animate`, `colorize`, `typeset`, `layout`, `delight`, `overdrive` | Enforces `DES-MOTION-01` (`prefers-reduced-motion`, GPU transforms, 1-dominant visual anchor) + RTL typography scales. |
| Fix & Adaptation (`3`) | `clarify`, `adapt` (`adapt.native.md`), `optimize` | UX error/microcopy clarity (`Humanizer` bounded prose), mobile/responsive adaptation, UI frame budget optimization. |
| Iteration (`2+1`) | `live`, `generate`, deprecated `craft` alias -> `new-work` | **CONVERSATION-ONLY IN THIS REPO:** interactive live DOM tweaks happen via reviewed diffs inside the active conversation. |
| Utilities (`4`) | `pin`/`unpin`, `hooks`, `doctor`, `foundations` | Mapped via optional read-only readiness checks; never silently auto-enabled or used to bypass host security. |

## 4. Security Hardening Gate (`IMPECCABLE_LIVE_COPY_AGENT=off`)

Per [impeccable-live-security-gate.md](security/impeccable-live-security-gate.md):
- Live CLI fallback paths spawning external agents with bypass flags are **disabled by default (`IMPECCABLE_LIVE_COPY_AGENT=off`)**.
- Never weaken production CSP or inject HMR scripts into live HTTPS URLs.
- Detector rules (62 anti-slop rules across upstream `reference/craft-floor.md` + `hooks.md`) act as non-blocking design quality signals unless a project explicitly enables a waiver with rationale.
