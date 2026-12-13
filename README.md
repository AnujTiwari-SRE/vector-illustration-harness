# vector-illustration-harness

An AI-agent harness that builds **business-specific vector spot
illustrations** (empty states, achievements, onboarding, verdicts) as
clean, editable SVG — by parametric composition from a tested parts
library, not by freehand path generation.

Built 13 Dec 2026 after deep research into how GitHub, Atlassian,
Dropbox, Slack, Duolingo, Shopify and others systematize illustration
(see `core/SYSTEM.md`). It replaces the retired logo-harness: logos
live or die on one perfect mark; spot illustration is a system, and
systems are what a harness can enforce.

## The idea in one line

Brief (business + feeling + palette roles) → metaphor (human picks) →
scene blueprint (typed slots) → assembly from parametric parts →
deterministic SVG → measurable verify gates → human selects variant.

The agent never freehands a scene. Geometry comes from parts in
`core/parts.py`; every part uses only palette roles, so light/dark and
rebranding are palette swaps.

## Quick start

```sh
python3 core/compose.py --brief briefs/pr-sandbox.json \
  --blueprint checkpoint --theme dark --out out.svg
python3 core/compose.py --brief briefs/pr-sandbox.json \
  --blueprint checkpoint --theme dark --variant blocked --out blocked.svg
python3 core/compose.py --brief briefs/localcraft.json \
  --blueprint storefront --theme light --out shop.svg
python3 scripts/verify.py --brief briefs/localcraft.json --theme light shop.svg
bash scripts/test.sh        # regenerate + verify every example
bash scripts/install-kit.sh # copy skills into ~/workspace/custom-skills/
```

No dependencies beyond Python 3. Rendering proofs needs any
Chromium/Chrome headless screenshot of the SVG.

## What's inside

- `core/SYSTEM.md` — research rules the harness enforces, with sources
- `core/parts.py` — parametric parts library (robot, package, gate,
  storefront, shopkeeper, cards, badges…)
- `core/compose.py` — blueprints (slot layouts) + composer CLI
- `core/brief-schema.json` — business brief format
- `briefs/` — worked briefs: pr-sandbox (dark devtools), LocalCraft
  (warm local services) — the two-business proof
- `scripts/verify.py` — 10 measurable gates
- `skills/` — agent skills: illustration-brief, scene-architect,
  svg-composer, illustration-verify
- `examples/` — generated SVG + PNG proofs, all gates green

## Proof it is business-specific

Same slot structure, opposite businesses: pr-sandbox gets a checkpoint
gate, inspector robot and proof card in black/neon; LocalCraft gets a
striped-awning storefront, waving shopkeeper, map pin and website card
in cream/emerald. Swap the brief, the scene changes identity — that is
the competitor-swap test from the research.

## Honest limits

- Flat geometric spot scenes: yes. Detailed characters, faces, hands,
  painterly hero art: no — that is illustrator work (GitHub's Octocat
  scenes took 6–12 hours each).
- A new business needs a brief + palette + maybe 2–5 new parts. The
  harness amortizes that across every scene after.
- Taste stays human: the agent proposes metaphors and variants, a
  person picks. Verify gates check craft, not beauty.

## License

MIT. Parts are original to this repo. Do not copy other companies'
mascots or artwork into the parts library; CC0 libraries (Open Peeps,
Humaaans) are the only external parts safe to seed from. unDraw's
license bans AI training and pack redistribution; Storyset free tier
requires attribution.
