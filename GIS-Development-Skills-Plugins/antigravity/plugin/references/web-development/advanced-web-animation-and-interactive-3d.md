# Advanced Web Animation, Scroll Storytelling & Interactive 3D (`ANIM` §5.9 & `DES-MOTION-01`)

> Authoritative specification for Plan 01 v1.2 §4.9/§5.9 and Plan 04 `DES-MOTION-01` across `web-design-development` and `gis-ui-ux-design-testing`. Ensures high-craft interactive motion with strict accessibility, performance, and graceful fallback.

## 1. Library & Technology Governance

| Layer | Curated Pinned Options (2026-12-01) | Role & Guardrail |
|---|---|---|
| Core Motion & CSS | Native CSS `@keyframes` / Web Animations API (`WAAPI`), View Transitions API | Default zero-dependency motion layer; animate GPU compositor properties only (`transform`, `opacity`, `clip-path`). |
| Motion Libraries | [`motion`](https://github.com/motiondivision/motion) (`6390e6d2`, MIT), [`GSAP`](https://github.com/greensock/GSAP) (`5e6c35ff`, verify Standard/Club license) | Spring/timeline choreography cleanly gated by reduced motion. |
| Smooth Scroll / Scrollytelling | [`Scrollama`](https://github.com/russellsamora/scrollama) (`afab8ab2`, MIT), native `IntersectionObserver` (`a001b855`), [`Lenis`](https://github.com/darkroomengineering/lenis) (`22b309bf`, MIT) | Never hijack native keyboard PageUp/Down, screen readers, or map canvas wheel zoom! |
| Vector / Rive / Lottie | [`dotlottie-web`](https://github.com/LottieFiles/dotlottie-web) (`aca80fc1`), [`rive-wasm`](https://github.com/rive-app/rive-wasm) (`2e98d5b6`) | Interactive state-machine illustrations with static SVG fallback. |
| 2D Canvas & 3D WebGL | Native HTML5 `<canvas>`, [`three.js`](https://github.com/mrdoob/three.js) (`36c5602d`), [`drei`](https://github.com/pmndrs/drei) (`bf6f4add`), [`globe.gl`](https://github.com/vasturiano/globe.gl) (`6820a9c7`), [`tsparticles`](https://github.com/tsparticles/tsparticles) (`814efd3b`), [`meshoptimizer`](https://github.com/zeux/meshoptimizer) (`2111560a`) | Dynamic import (`import()`), `WEBGL_CONTEXT_LOST` handling, non-GIS decorative scenes kept distinct from GIS projection precision (`CesiumJS`/`MapLibre`). |

## 2. Hard Invariants (`DES-MOTION-01` & `AN-01..12`)

1. **Reduced Motion Supreme:** Respect `@media (prefers-reduced-motion: reduce)` and `window.matchMedia('(prefers-reduced-motion: reduce)')` plus an explicit user Play/Pause toggle inside interactive motion showcases.
2. **No Scroll/Zoom Hijacking:** Keep `Lenis`/scroll triggers completely disabled inside scrollable map canvases or nested overflow panels unless intentionally scoped cleanly without breaking keyboard scrolling.
3. **One Dominant Spatial Anchor:** Limit hero sections to **one** focal motion centerpiece (`AN-02`) paired with calm readable typography (`Impeccable` `animate.md` & `overdrive.md` discipline).
4. **Hardware & Headless Fallback:** Detect missing WebGL/Canvas context gracefully and render a clean static SVG/HTML visualization cleanly without throwing uncaught exceptions (`AN-07`).
5. **Frame & Memory Hygiene:** Disconnect `IntersectionObserver`, cancel `requestAnimationFrame`, and call `.dispose()` on geometries/materials/textures upon unmount (`SPA`/`React`/`Vanilla`).
6. **Honest Browser Verification Boundaries:** Static DOM/Node ESM tests verify state transitions, math, reduced-motion branches, and fallback paths (`T1`); live `60fps` GPU timing and Playwright visual capture (`T3`) remain explicitly `NOT_RUN` when Chromium/Playwright are absent.
