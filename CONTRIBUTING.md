# Contributing

Thanks for helping improve the vector illustration harness.

## Ground rules

These come from `AGENTS.md` and are not negotiable in a contribution:

1. **Never freehand a scene.** Compose from `core/parts.py` via a
   blueprint in `core/compose.py`.
2. **Feeling + metaphor first.** One metaphor per scene, built from
   objects only that business has. If a competitor could use it
   unchanged, it is generic — reject it.
3. **Palette roles only.** Parts never contain raw hex; light/dark and
   rebranding are palette swaps in the brief.
4. **No copied mascots, no "in the style of X".** Describe constraints
   instead. External parts only from CC0 sources (Open Peeps, Humaaans)
   with provenance logged. Never unDraw or Storyset assets.
5. **Words stay out of the artwork.** No text elements in scenes.
6. **Necessity gate.** If an icon, copy, or pattern does the job, say so
   instead of illustrating.

## Workflow

1. Fork, branch from `main`.
2. Make the change. New part? One function in `core/parts.py`,
   `palette -> SVG group string`, semantic group id, primitives only.
   New blueprint? Declare slots, variants, and required palette roles.
3. Regenerate examples and run the gates:

   ```bash
   bash scripts/test.sh
   ```

   Expected ending: `TEST SUITE PASS`. Every scene must pass all
   10 verify gates.
4. Render PNG proofs, look at them at full size, 96px, and 60px, in
   both themes. Gates check craft, not beauty — include the proofs in
   your merge/pull request.
5. Open the request with: what changed, why, proof images, gate output.

## Reporting issues

Open an issue with the brief, blueprint, theme, the command you ran,
and the generated SVG or a screenshot. For security issues, see
`SECURITY.md` — do not open a public issue.
