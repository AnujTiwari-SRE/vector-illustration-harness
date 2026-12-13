"""Scene composer: brief (business + palette) + blueprint -> SVG.

Blueprints are typed slot layouts. The same slot structure
(backdrop / character / focal / info-card / badge / ground) carries
very different businesses; specificity comes from the parts and
palette the brief selects, not from redrawing.
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import parts  # noqa: E402

CANVAS = (880, 495)

BLUEPRINTS = {
    "checkpoint": {
        "slots": ["backdrop", "incoming", "ground", "conveyor", "gate",
                  "beam", "focal", "character", "info-card", "badge"],
        "job": "product gate / verification moment (devtools)",
        "variants": ["pass", "blocked"],
    },
    "storefront": {
        "slots": ["backdrop", "sun", "ground", "focal", "character",
                  "info-card", "chat", "badge", "plants"],
        "job": "local business goes online / first website (warm services)",
        "variants": ["open"],
    },
}

REQUIRED_ROLES = {
    "checkpoint": ["bg", "glow", "silhouette", "card", "card_stroke", "line",
                   "line_soft", "pillar", "pkg_top", "pkg_left", "pkg_right",
                   "pkg_edge", "label", "robot", "robot_dark", "face",
                   "ground", "tray", "conveyor", "roller", "accent",
                   "amber", "star"],
    "storefront": ["bg", "glow", "silhouette", "card", "card_stroke", "line",
                   "line_soft", "wall", "roof", "awning_alt", "window_glow",
                   "door", "skin", "hair", "shirt", "pants", "plant", "pot",
                   "ground", "tray", "accent", "amber", "star"],
}


def _frame(p, title, desc, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS[0]} {CANVAS[1]}" role="img" aria-labelledby="title desc">
<title id="title">{title}</title>
<desc id="desc">{desc}</desc>
<rect width="{CANVAS[0]}" height="{CANVAS[1]}" fill="{p['bg']}"/>
<clipPath id="sky"><rect width="{CANVAS[0]}" height="432"/></clipPath>
<g clip-path="url(#sky)">
<circle cx="440" cy="258" r="216" fill="{p['glow']}" opacity=".55"/>
<circle cx="440" cy="258" r="146" fill="{p['glow']}" opacity=".5"/>
</g>
{body}
</svg>
'''


def checkpoint(p, variant="pass"):
    blocked = variant == "blocked"
    rows = ("check", "cross", "dot") if blocked else ("check", "check", "dot")
    body = "\n".join([
        parts.stars(p),
        parts.backdrop_code_panel(p),
        parts.branch_path(p),
        parts.ground_tray(p),
        parts.conveyor(p),
        parts.gate_arch(p),
        parts.scan_beam(p),
        parts.package_cube(p),
        parts.barrier(p) if blocked else "",
        parts.robot_inspector(p),
        parts.proof_card(p, rows=rows),
        parts.verdict_badge(p, verdict=variant),
    ])
    title = "Checkpoint: package blocked" if blocked else "Checkpoint: package passes"
    desc = ("A package is scanned at a gate by an inspector robot before "
            "entering the repository, with a proof card recording the result.")
    return _frame(p, title, desc, body)


def storefront(p, variant="open"):
    body = "\n".join([
        parts.stars(p),
        parts.sun(p),
        parts.backdrop_map_panel(p),
        parts.ground_tray(p),
        parts.storefront(p),
        parts.plant(p, 306),
        parts.plant(p, 578),
        parts.shopkeeper(p),
        parts.website_card(p),
        parts.chat_bubble(p),
        parts.pin_badge(p),
        parts.sparkles(p),
    ])
    return _frame(
        p, "Storefront goes online",
        "A neighbourhood shop with a striped awning, its keeper waving, "
        "a map pin, a chat bubble and a website preview card.", body)


SCENES = {"checkpoint": checkpoint, "storefront": storefront}


def compose(brief, blueprint, theme="dark", variant=None):
    if blueprint not in SCENES:
        raise ValueError(f"unknown blueprint {blueprint!r}; have {sorted(SCENES)}")
    variants = BLUEPRINTS[blueprint]["variants"]
    variant = variant or variants[0]
    if variant not in variants:
        raise ValueError(f"blueprint {blueprint} variants: {variants}")
    palette = brief["palettes"][theme]
    missing = [r for r in REQUIRED_ROLES[blueprint] if r not in palette]
    if missing:
        raise ValueError(f"brief palette[{theme}] missing roles: {missing}")
    return SCENES[blueprint](palette, variant)


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description="Compose a spot illustration SVG")
    ap.add_argument("--brief", required=True, help="brief JSON path")
    ap.add_argument("--blueprint", required=True, choices=sorted(SCENES))
    ap.add_argument("--theme", default="dark", choices=["dark", "light"])
    ap.add_argument("--variant", default=None)
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    brief = json.loads(pathlib.Path(args.brief).read_text())
    svg = compose(brief, args.blueprint, args.theme, args.variant)
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg)
    print(f"{out} {len(svg)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
