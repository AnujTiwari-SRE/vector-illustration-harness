# The system (research rules, enforced)

Source: deep research 13 Dec 2026 into GitHub, Atlassian, Dropbox,
Slack, Duolingo, Shopify, Mailchimp, Airbnb, Notion, Linear, Headspace
illustration systems + AI-SVG literature. Full report with sources was
delivered to the founder; key rules below. Inference is marked.

## How companies actually do it

1. **Types before style.** Spot / hero / mini / pattern / low-fi UI,
   each with a job and size band (Atlassian, Dropbox, GitHub's
   expression "loudness" spectrum).
2. **Owned motif.** GitHub: contribution square + git-lines.
   Duolingo: three rounded shapes. The motif is what makes a scene
   recognizably *that business*.
3. **Modular parts + model sheets** (Slack people library, GitHub
   character sheets). Consistency comes from shared parts, not talent
   per drawing. Slack's library decayed into inconsistency before
   governance (request workflow + quarterly digest) — libraries need
   an owner.
4. **Palette roles + rationing.** Neutrals dominate, accent sparingly,
   colorful vs neutral spot by emotional weight (Atlassian). Few
   colours per piece from a larger palette (Duolingo).
5. **Restraint.** Necessity gate first (icon/copy/pattern may win);
   illustration supports copy, never replaces it; mascots never for
   money/security/apologies (GitHub); Shopify shrank empty-state art
   to 60px and withdrew its illustration guidelines.
6. **Construction specs are mostly internal.** Atlassian/GitHub/
   Dropbox publish usage, keep construction private. Precise-looking
   specs on teardown sites are frequently fabricated — do not copy
   numbers without a primary source.

Numeric anchors that are sourced: Duolingo ~15 shapes/figure (6 too
abstract, 30 too many), ≤4 fingers, pill shadows; Shopify 60px empty
state; IBM Carbon pictograms ≥48px, clearance ≥¼ grid; WCAG 1.4.11
meaningful graphics ≥3:1; GitHub Octocat scene 6–12h human time.

## Why parametric composition, not freehand AI drawing

Freehand LLM SVG fails by coordinate hallucination, primitive
hallucination, occlusion/render-order errors and fragmented
non-semantic paths (StarVector, OmniSVG, Chat2SVG, LLM4SVG papers);
constrained decoding improves compile rate but hurts visual quality,
and VLM self-correction is weak (Pacific Graphics 2026). Vectorizing
AI raster gives path-only, speckled, token-free files with no set
consistency — fallback only, never the core.

[Inference] So: the model chooses metaphor, blueprint and parameters;
geometry comes from tested parts. New parts enter the library only as
constrained primitive compositions that pass gates + human approval.

## Craft rules every scene must pass

One metaphor · silhouette readable at thumbnail · value structure in
greyscale · one focal point, saturation rationed near it · palette
roles only · one shape/radius family · detail budget by size ·
negative space · ≥3:1 focal contrast on both grounds · anti-generic
specificity (competitor-swap test: if a competitor could use the
metaphor unchanged, reject it) · set consistency by token/parts, not
redraws · decorative by default (empty alt), words stay in page copy.

## Licenses (checked 13 Dec 2026)

Open Peeps + Humaaans: CC0 — parts may seed a library. unDraw: custom,
free commercial, but no packs/competing service and explicitly no AI
training. Storyset: attribution required on free tier. Company
guidelines: learn the rules, never reuse artwork or mascots.

## Pipeline

0. System once per business (tokens + motif + parts), human-approved.
1. Brief schema → 2. Necessity/type gate → 3. Metaphor candidates,
   human selects → 4. Blueprint (typed slots) → 5. Assembly from
   parts under tokens → 6. Deterministic SVG emission → 7. Verify
   gates + renders at slot sizes, greyscale, both grounds →
   8. Human picks among 3–4 variants in context → 9. Approved
   scenes/parts join the library with metadata; periodic digest.

Human-decided: motif, cast, palette sign-off, metaphor, final variant,
sensitive-topic exclusions, new-part admission, trademark review.
Automated: validation, candidates, assembly, gates, renders, logging.
