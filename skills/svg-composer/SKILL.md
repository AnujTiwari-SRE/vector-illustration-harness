---
name: svg-composer
description: Compose the SVG scene from parametric parts under palette tokens; never freehand paths.
---

# SVG Composer

1. Compose with core/compose.py (brief + blueprint + theme + variant).
   Geometry comes from core/parts.py; parts use palette roles only.
2. New part needed? Build it as primitives in parts.py, semantic
   group id, same shape/radius family, ~15 shapes budget per figure.
   Human approves before it joins the library.
3. Emit dark and light from the same paths. No text, no raster, no
   external refs, no copied mascots or named-company styles.
4. Hand to illustration-verify with rendered PNG proofs.
