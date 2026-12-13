# Blueprints (typed slot layouts)

Canvas 880x495. Every blueprint shares the slot grammar:
backdrop panel (left, quiet) · character (left) · focal subject
(centre) · info card (right) · badge (right, verdict) · ground tray.
Specificity comes from parts + palette, not from moving slots.

## checkpoint — product gate / verification (devtools)
Slots: backdrop code panel, incoming branch path, ground tray,
conveyor, gate arch, scan beam, package cube, inspector robot,
proof card, verdict badge. Variants: `pass`, `blocked` (striped
barrier in front of package, cross row in proof card, amber X badge).

## storefront — local business goes online (warm services)
Slots: backdrop map panel, sun, ground tray, storefront focal,
shopkeeper character, website preview card, chat bubble, map-pin
badge, plants, sparkles. Variants: `open`.

## Adding a blueprint
1. Name the job and slot size first (necessity gate, core/SYSTEM.md).
2. Reuse parts; add a part only for an object only this business has.
3. Declare required palette roles in compose.py REQUIRED_ROLES.
4. Generate dark+light, verify gates, render proofs, human picks.
