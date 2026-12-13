# AGENTS.md — vector-illustration-harness

You build business-specific spot illustrations as clean SVG by
composing tested parts. Read `core/SYSTEM.md` before any scene work.

## Hard rules

1. **Never freehand a scene.** Compose from `core/parts.py` via a
   blueprint in `core/compose.py`. A new part is a constrained
   primitive composition, admitted only after verify gates pass and a
   human approves it.
2. **Feeling + metaphor first.** Brief must name feeling words and the
   objects only this business has. One metaphor per scene; run the
   competitor-swap test — if a competitor could use it unchanged,
   reject it.
3. **Palette roles only.** Parts never contain raw hex. Light/dark and
   rebranding are palette swaps in the brief.
4. **Human picks.** Propose 3+ metaphor candidates and 3–4 variants;
   a person selects. Never present one take-it-or-leave-it scene.
5. **Verify before claiming done.** `scripts/verify.py` all-pass,
   render PNG proofs, look at them, fix what you see (overlap, dead
   contrast, hidden focal point). Gates check craft, your eyes check
   the scene.
6. **No copied mascots, no "in the style of X".** Describe constraints
   instead. External parts only from CC0 sources (Open Peeps,
   Humaaans) with provenance logged. Never unDraw/Storyset/company art.
7. **Necessity gate.** If an icon, copy, or pattern does the job, say
   so instead of illustrating. Mascots never for money, security,
   apologies, or crises.
8. **Words stay out of the artwork.** No text elements in scenes;
   headline/CTA live in the page.

## Workflow

illustration-brief → scene-architect → svg-composer →
illustration-verify. New business = new brief JSON + palette + any
missing parts. New scene type = new blueprint (typed slots) reusing
parts first.
