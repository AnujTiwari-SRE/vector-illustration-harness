---
name: illustration-verify
description: Verify a spot illustration: measurable gates plus rendered visual critique at real sizes.
---

# Illustration Verify

1. Run scripts/verify.py with the brief and theme: all 10 gates pass.
2. Render PNG proofs (headless Chrome screenshot of the SVG) at full
   size and small (96px, 60px). Look at them yourself.
3. Critique: one focal point? silhouette reads? accent rationed?
   overlaps, dead contrast, hidden subject, generic stock feel?
   Fix by changing parts/parameters, not by hand-editing output SVG.
4. Greyscale check: value structure must survive without colour.
5. Present 3-4 variants in context (headline + CTA mock); human picks.
   Log the pick and rejections.
