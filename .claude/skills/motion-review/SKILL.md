---
name: motion-review
description: >-
  Visual + motion review loop for the private-jetone luxury lander (and any
  static site under D:/PJ1-MASTER/landers). Use when asked to "screenshot the
  lander", "compare to jeskojets / the reference", "scan the image assets for
  brightness/contrast/weight", "check the DOM for duplicate sections / duplicate
  ids / stray pin-spacers", "verify the animation didn't regress", or "review
  the lander visuals/motion". Drives a headless Chrome (Playwright) screenshot
  loop, an asset brightness/weight report, and a structural duplicate + GSAP
  pin-spacer check — the exact loop used to build and light-convert the lander.
metadata:
  type: project
---

# Motion / visual review — private-jetone lander

Runs the four verified tools in `D:\PJ1-MASTER\tools\` against the lander. All
use the project venv `D:\PJ1-MASTER\jet\.venv\Scripts\python.exe` (has Playwright
+ Pillow + Chrome channel). Screenshots land in `D:\PJ1-MASTER\previews\`.

## Commands

**Full capture + reference diff** — 7 scroll-stops of the lander AND
jeskojets.com side by side (`cur-*.png` vs `ref-*.png`), reports preloader
state, both scroll heights, and console errors:
```
& "D:\PJ1-MASTER\jet\.venv\Scripts\python.exe" "D:\PJ1-MASTER\tools\capture.py"
```

**Fast lander-only capture** — 7 stops (`L1.png`..`L7.png`), no reference. Use
during tight iteration:
```
& "D:\PJ1-MASTER\jet\.venv\Scripts\python.exe" "D:\PJ1-MASTER\tools\shot.py"
```

**Asset brightness / weight report** — per-image dimensions, avg RGB, luminance
(LIGHT/MID/DARK), alpha coverage + thumbnails to `previews\thumbs\`. Use to
decide what's reusable in a theme flip or what's too heavy:
```
& "D:\PJ1-MASTER\jet\.venv\Scripts\python.exe" "D:\PJ1-MASTER\tools\assetscan.py"
```

**Structural duplicate + pin-spacer check** — counts sections / navs / footers /
videos / preloaders, lists duplicate ids, and reports the GSAP `.pin-spacer`
count (catches double-init regressions from new plugins / re-entrant ScrollTrigger
setup). Also (re)generates `favicon.ico`. Run after ANY motion/JS change:
```
& "D:\PJ1-MASTER\jet\.venv\Scripts\python.exe" "D:\PJ1-MASTER\tools\favicon_and_dupcheck.py"
```

## How to use the output

- After running, `Read` the PNGs in `D:\PJ1-MASTER\previews\` to actually LOOK at
  the result — a blank/black frame means the page failed to render (check the
  reported `consoleErrors` and `preloader` state).
- A healthy lander reports: 1 nav, 1 footer, 1 preloader, 1 video, **1 pin-spacer**,
  0 duplicate ids, 0 console errors. More than 1 pin-spacer = a double-pin / double
  -init regression — find the duplicate ScrollTrigger.
- exFAT note: these scripts serve the lander on ephemeral ports (8821-8823); if a
  port is stuck, `Get-NetTCPConnection -LocalPort <p> -State Listen | %{ Stop-Process -Id $_.OwningProcess -Force }`.

## Stack the lander uses (don't re-introduce bloat)

GSAP 3.13 + ScrollTrigger + CustomEase + **SplitText + DrawSVG** (all free since
the 2025 Webflow GSAP license), Lenis (smooth scroll), globe.gl (WebGL globe),
built Tailwind, inline feTurbulence film grain. Deliberately NOT used (rejected as
redundant/heavy): Lottie, tsParticles, ScrollSmoother, Draggable/Flip. Keep it lean.
