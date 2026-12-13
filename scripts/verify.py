#!/usr/bin/env python3
"""Measurable gates for a composed spot illustration.

Gates (research-derived, see core/SYSTEM.md):
 1 valid XML, viewBox 880x495, title+desc present
 2 self-contained: no script, raster embed, external href, foreignObject
 3 file size <= 15 KB
 4 element count <= 140 (scene budget; parts stay semantic, not fragmented)
 5 distinct fill/stroke colours <= 24 (neutral token ramp counts;
    saturated accents are rationed by the palette itself) and all
    from the brief palette
    (+ pure white highlight) when --brief/--theme are given
 6 accent vs background contrast >= 3:1 (WCAG 1.4.11 meaningful graphics)
 7 semantic groups present: character, info-card, badge, ground
 8 no text elements (words belong to the page copy, not the artwork)
Exit 0 = all pass. Prints one line per gate.
"""
import argparse
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

NS = "{http://www.w3.org/2000/svg}"


def luminance(hex_color):
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def verify(path, brief=None, theme=None):
    text = pathlib.Path(path).read_text()
    results = []

    def gate(name, ok, detail=""):
        results.append((name, ok, detail))

    try:
        root = ET.fromstring(text)
        gate("valid-xml", True)
    except ET.ParseError as e:
        gate("valid-xml", False, str(e))
        return results
    gate("viewbox", root.get("viewBox") == "0 0 880 495", root.get("viewBox") or "")
    gate("title-desc", root.find(f"{NS}title") is not None
         and root.find(f"{NS}desc") is not None)
    bad = [t for t in ("script", "image", "foreignObject") if f"<{t}" in text]
    gate("self-contained", not bad and "href=" not in text, ",".join(bad))
    size = len(text.encode())
    gate("size<=15KB", size <= 15_000, f"{size} bytes")
    elements = list(root.iter())
    gate("elements<=140", len(elements) <= 140, str(len(elements)))
    colours = sorted(set(c.upper() for c in
                         re.findall(r'(?:fill|stroke)="(#[0-9A-Fa-f]{6})"', text)))
    gate("colours<=24", len(colours) <= 24, f"{len(colours)} distinct")
    if brief and theme:
        palette = {v.upper() for v in brief["palettes"][theme].values()}
        palette.add("#FFFFFF")
        off = [c for c in colours if c not in palette]
        gate("palette-only", not off, ",".join(off))
        ratio = contrast(brief["palettes"][theme]["accent"],
                         brief["palettes"][theme]["bg"])
        gate("accent-contrast>=3", ratio >= 3.0, f"{ratio:.2f}:1")
    ids = {el.get("id") for el in elements}
    need = {"character", "info-card", "badge", "ground"}
    gate("semantic-groups", need <= ids, ",".join(sorted(need - ids)))
    gate("no-text", root.find(f".//{NS}text") is None)
    return results


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("svg", nargs="+")
    ap.add_argument("--brief")
    ap.add_argument("--theme", choices=["dark", "light"])
    args = ap.parse_args(argv)
    brief = json.loads(pathlib.Path(args.brief).read_text()) if args.brief else None
    failed = 0
    for svg in args.svg:
        print(f"== {svg}")
        for name, ok, detail in verify(svg, brief, args.theme):
            print(f"  {'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
            failed += 0 if ok else 1
    print("ALL PASS" if failed == 0 else f"{failed} GATE(S) FAILED")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
