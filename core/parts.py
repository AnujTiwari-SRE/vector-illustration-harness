"""Parametric parts library.

Every part is a function palette -> SVG group string. Parts use ONLY
palette roles (never raw hex), so a scene recolours light/dark and
rebrands by swapping the brief's palette. Geometry is fixed and tested;
the agent composes parts, it does not freehand scene paths.
Research basis: Slack modular library, Duolingo shape budgets,
GitHub model sheets (see core/SYSTEM.md).
"""


def stars(p):
    pts = [(96, 70, 2.2, .8), (168, 44, 1.6, .6), (262, 84, 1.8, .5),
           (612, 52, 1.8, .6), (806, 66, 2.2, .8), (758, 118, 1.5, .5),
           (52, 150, 1.6, .5), (836, 210, 1.7, .45), (330, 48, 1.5, .45),
           (540, 70, 1.6, .5)]
    return '<g id="ambient">' + "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{p["star"]}" opacity="{o}"/>'
        for x, y, r, o in pts) + "</g>"


def backdrop_code_panel(p):
    return f'''<g id="backdrop-panel">
  <rect x="62" y="118" width="158" height="112" rx="14" fill="{p['silhouette']}"/>
  <circle cx="84" cy="138" r="4" fill="{p['line']}"/>
  <circle cx="100" cy="138" r="4" fill="{p['line']}"/>
  <circle cx="116" cy="138" r="4" fill="{p['accent']}" opacity=".7"/>
  <rect x="82" y="160" width="86" height="9" rx="4.5" fill="{p['line_soft']}"/>
  <rect x="98" y="180" width="104" height="9" rx="4.5" fill="{p['line_soft']}"/>
  <rect x="98" y="200" width="58" height="9" rx="4.5" fill="{p['accent']}" opacity=".45"/>
</g>'''


def backdrop_map_panel(p):
    grid = "".join(
        f'<path d="M{x} 118 V230" stroke="{p["line_soft"]}" stroke-width="3"/>'
        for x in (102, 142, 182)) + "".join(
        f'<path d="M62 {y} H220" stroke="{p["line_soft"]}" stroke-width="3"/>'
        for y in (156, 194))
    return f'''<g id="backdrop-panel">
  <rect x="62" y="118" width="158" height="112" rx="14" fill="{p['silhouette']}"/>
  {grid}
  <path d="M82 212 C 116 212, 118 176, 152 168" fill="none" stroke="{p['accent']}"
    stroke-width="4" stroke-dasharray="1 9" stroke-linecap="round"/>
  <circle cx="82" cy="212" r="6" fill="{p['card']}" stroke="{p['line']}" stroke-width="3"/>
  <path d="M152 138 c-11 0 -18 8 -18 17 c0 13 18 27 18 27 s18 -14 18 -27 c0 -9 -7 -17 -18 -17 Z"
    fill="{p['accent']}"/>
  <circle cx="152" cy="155" r="6.5" fill="{p['card']}"/>
</g>'''


def branch_path(p):
    return f'''<g id="incoming-path">
  <path d="M48 356 C 104 356, 120 318, 180 324" fill="none" stroke="{p['line']}"
    stroke-width="3" stroke-dasharray="1 9" stroke-linecap="round"/>
  <circle cx="48" cy="356" r="6" fill="{p['bg']}" stroke="{p['line']}" stroke-width="3"/>
  <circle cx="180" cy="324" r="6" fill="{p['bg']}" stroke="{p['accent']}" stroke-width="3"/>
</g>'''


def ground_tray(p):
    sand = "".join(
        f'<circle cx="{x}" cy="{y}" r="2" fill="{p["line"]}" opacity=".55"/>'
        for x, y in [(250, 414), (318, 420), (402, 413), (486, 419),
                     (566, 414), (638, 420), (356, 423), (524, 424)])
    return f'''<g id="ground">
  <ellipse cx="440" cy="430" rx="336" ry="27" fill="{p['ground']}"/>
  <path d="M176 398 H704 L728 428 Q730 438 718 438 H162 Q150 438 152 428 Z" fill="{p['tray']}"/>
  {sand}
</g>'''


def conveyor(p):
    rollers = "".join(
        f'<circle cx="{x}" cy="381" r="5" fill="{p["roller"]}"/>'
        for x in range(232, 668, 36))
    return f'''<g id="conveyor">
  <rect x="204" y="372" width="472" height="18" rx="9" fill="{p['conveyor']}"/>
  {rollers}
  <path d="M640 381 l-11 -6 v12 Z" fill="{p['accent']}" opacity=".85"/>
</g>'''


def gate_arch(p, blocked=False):
    barrier = ""
    if blocked:
        stripes = "".join(
            f'<path d="M{x} 316 l14 -20 h16 l-14 20 Z" fill="{p["bg"]}" opacity=".85"/>'
            for x in range(356, 520, 44))
        barrier = (f'<g id="barrier"><rect x="344" y="296" width="192" height="20" rx="10" '
                   f'fill="{p["amber"]}"/><clipPath id="barrier-clip">'
                   f'<rect x="344" y="296" width="192" height="20" rx="10"/></clipPath>'
                   f'<g clip-path="url(#barrier-clip)">{stripes}</g></g>')
    return f'''<g id="gate">
  <rect x="322" y="166" width="27" height="210" rx="11" fill="{p['pillar']}"/>
  <rect x="531" y="166" width="27" height="210" rx="11" fill="{p['pillar']}"/>
  <rect x="308" y="136" width="264" height="38" rx="19" fill="{p['pillar']}"/>
  <circle cx="340" cy="155" r="5" fill="{p['accent']}"/>
  <circle cx="360" cy="155" r="5" fill="{p['line']}"/>
  <circle cx="540" cy="155" r="5" fill="{p['amber']}"/>
  <rect x="414" y="174" width="52" height="17" rx="8.5" fill="{p['robot_dark']}"/>
  <circle cx="440" cy="182" r="5.5" fill="{p['accent']}"/>
  {barrier}
</g>'''


def scan_beam(p):
    return f'''<g id="scan-beam">
  <polygon points="424,191 456,191 508,372 372,372" fill="{p['accent']}" opacity=".10"/>
  <path d="M424 191 L372 372 M456 191 L508 372" stroke="{p['accent']}"
    stroke-width="2" opacity=".35" stroke-dasharray="5 7"/>
</g>'''


def package_cube(p):
    return f'''<g id="package">
  <g stroke="{p['pkg_edge']}" stroke-width="2" stroke-linejoin="round">
    <polygon points="440,260 494,287 440,314 386,287" fill="{p['pkg_top']}"/>
    <polygon points="386,287 440,314 440,370 386,343" fill="{p['pkg_left']}"/>
    <polygon points="440,314 494,287 494,343 440,370" fill="{p['pkg_right']}"/>
  </g>
  <path d="M440 260 V314 V370" fill="none" stroke="{p['accent']}" stroke-width="9" opacity=".9"/>
  <polygon points="454,324 480,311 480,333 454,346" fill="{p['label']}" opacity=".92"/>
  <path d="M459 329 L475 321 M459 337 L475 329" stroke="{p['line']}" stroke-width="3" stroke-linecap="round"/>
  <line x1="368" y1="322" x2="512" y2="322" stroke="{p['accent']}" stroke-width="3.5" stroke-linecap="round"/>
  <circle cx="368" cy="322" r="5" fill="{p['accent']}"/>
  <circle cx="512" cy="322" r="5" fill="{p['accent']}"/>
</g>'''


def robot_inspector(p):
    return f'''<g id="character">
  <line x1="248" y1="240" x2="248" y2="216" stroke="{p['line']}" stroke-width="5" stroke-linecap="round"/>
  <circle cx="248" cy="208" r="7" fill="{p['amber']}"/>
  <rect x="200" y="262" width="14" height="30" rx="7" fill="{p['robot_dark']}"/>
  <rect x="282" y="262" width="14" height="30" rx="7" fill="{p['robot_dark']}"/>
  <rect x="208" y="236" width="80" height="66" rx="27" fill="{p['robot']}"/>
  <rect x="220" y="248" width="56" height="42" rx="17" fill="{p['face']}"/>
  <circle cx="248" cy="269" r="10" fill="{p['accent']}"/>
  <circle cx="252" cy="265" r="3.2" fill="#FFFFFF"/>
  <path d="M224 302 H272 L280 362 H216 Z" fill="{p['robot_dark']}"/>
  <circle cx="248" cy="326" r="6" fill="{p['accent']}"/>
  <rect x="232" y="342" width="32" height="7" rx="3.5" fill="{p['line_soft']}"/>
  <path d="M220 314 C 204 330, 200 344, 202 358" fill="none" stroke="{p['robot']}"
    stroke-width="14" stroke-linecap="round"/>
  <path d="M274 314 C 296 306, 308 298, 320 290" fill="none" stroke="{p['robot']}"
    stroke-width="14" stroke-linecap="round"/>
  <line x1="320" y1="290" x2="346" y2="278" stroke="{p['line']}" stroke-width="6" stroke-linecap="round"/>
  <circle cx="350" cy="276" r="5" fill="{p['accent']}"/>
  <path d="M362 264 a20 20 0 0 1 8 20 M374 254 a34 34 0 0 1 13 34" fill="none"
    stroke="{p['accent']}" stroke-width="3.5" stroke-linecap="round" opacity=".75"/>
  <rect x="228" y="362" width="13" height="30" rx="6" fill="{p['robot_dark']}"/>
  <rect x="256" y="362" width="13" height="30" rx="6" fill="{p['robot_dark']}"/>
  <rect x="218" y="390" width="30" height="11" rx="5.5" fill="{p['robot']}"/>
  <rect x="248" y="390" width="30" height="11" rx="5.5" fill="{p['robot']}"/>
</g>'''


def proof_card(p, rows=("check", "check", "dot")):
    widths = [84, 64, 74]
    out = ""
    for i, kind in enumerate(rows):
        y = 128 + i * 24
        if kind == "check":
            mark = (f'<circle cx="644" cy="{y}" r="8" fill="{p["accent"]}" opacity=".18"/>'
                    f'<path d="M640 {y} l3 3 l5 -6" fill="none" stroke="{p["accent"]}" '
                    f'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
        elif kind == "cross":
            mark = (f'<circle cx="644" cy="{y}" r="8" fill="{p["amber"]}" opacity=".2"/>'
                    f'<path d="M641 {y-3} l6 6 M647 {y-3} l-6 6" stroke="{p["amber"]}" '
                    f'stroke-width="2.4" stroke-linecap="round"/>')
        else:
            mark = f'<circle cx="644" cy="{y}" r="4" fill="{p["amber"]}"/>'
        out += mark + (f'<rect x="660" y="{y-4}" width="{widths[i]}" height="8" rx="4" '
                       f'fill="{p["line_soft"]}"/>')
    return f'''<g id="info-card">
  <rect x="620" y="82" width="172" height="116" rx="16" fill="{p['card']}"
    stroke="{p['card_stroke']}" stroke-width="2"/>
  <circle cx="644" cy="106" r="5" fill="{p['accent']}"/>
  <rect x="658" y="101" width="62" height="10" rx="5" fill="{p['line']}"/>
  {out}
</g>'''


def verdict_badge(p, verdict="pass"):
    if verdict == "pass":
        inner = (f'<path d="M660 322 l8 8 l16 -17" fill="none" stroke="{p["accent"]}" '
                 f'stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
        ring = p["accent"]
    else:
        inner = (f'<path d="M663 313 l18 18 M681 313 l-18 18" stroke="{p["amber"]}" '
                 f'stroke-width="5" stroke-linecap="round"/>')
        ring = p["amber"]
    return f'''<g id="badge">
  <circle cx="672" cy="322" r="24" fill="{p['glow']}" stroke="{ring}" stroke-width="3"/>
  {inner}
</g>'''


# ---- warm / local-services parts ----

def sun(p):
    rays = "".join(
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{p["amber"]}" '
        f'stroke-width="5" stroke-linecap="round"/>'
        for x1, y1, x2, y2 in [(806, 44, 806, 30), (838, 62, 848, 52),
                               (774, 62, 764, 52), (846, 94, 860, 94)])
    return f'<g id="sun">{rays}<circle cx="806" cy="78" r="22" fill="{p["amber"]}"/></g>'


def storefront(p):
    stripes = ""
    for i in range(6):
        x = 338 + i * 34
        fill = p["accent"] if i % 2 == 0 else p["awning_alt"]
        stripes += f'<path d="M{x} 236 h34 l5 30 h-44 Z" fill="{fill}"/>'
    scallops = "".join(
        f'<circle cx="{355 + i * 34}" cy="266" r="17" fill="'
        f'{p["accent"] if i % 2 == 0 else p["awning_alt"]}"/>'
        for i in range(6))
    return f'''<g id="focal">
  <rect x="330" y="196" width="220" height="202" rx="14" fill="{p['wall']}" stroke="{p['card_stroke']}" stroke-width="2"/>
  <rect x="314" y="168" width="252" height="40" rx="14" fill="{p['roof']}"/>
  <circle cx="344" cy="188" r="7" fill="{p['accent']}"/>
  <rect x="362" y="182" width="96" height="12" rx="6" fill="{p['awning_alt']}"/>
  <rect x="470" y="182" width="52" height="12" rx="6" fill="{p['line_soft']}"/>
  {stripes}{scallops}
  <rect x="330" y="266" width="220" height="10" fill="{p['roof']}" opacity=".12"/>
  <rect x="352" y="292" width="88" height="78" rx="10" fill="{p['window_glow']}"/>
  <path d="M352 318 H440 M396 292 V370" stroke="{p['wall']}" stroke-width="7"/>
  <circle cx="374" cy="306" r="8" fill="{p['amber']}"/>
  <rect x="406" y="300" width="24" height="12" rx="4" fill="{p['accent']}"/>
  <rect x="362" y="336" width="28" height="22" rx="5" fill="{p['accent']}" opacity=".75"/>
  <circle cx="418" cy="346" r="11" fill="{p['amber']}" opacity=".8"/>
  <path d="M472 292 h52 v106 h-52 Z" fill="{p['door']}"/>
  <path d="M472 292 l-26 14 v92 h26 Z" fill="{p['window_glow']}" opacity=".55"/>
  <circle cx="512" cy="348" r="5" fill="{p['amber']}"/>
  <rect x="340" y="392" width="200" height="12" rx="6" fill="{p['tray']}"/>
</g>'''


def shopkeeper(p):
    return f'''<g id="character">
  <path d="M272 300 C 292 284, 302 268, 306 250" fill="none" stroke="{p['skin']}"
    stroke-width="15" stroke-linecap="round"/>
  <circle cx="308" cy="244" r="10" fill="{p['skin']}"/>
  <path d="M224 302 C 208 318, 202 334, 204 350" fill="none" stroke="{p['skin']}"
    stroke-width="15" stroke-linecap="round"/>
  <rect x="196" y="344" width="22" height="36" rx="6" fill="{p['roof']}"
    transform="rotate(-12 207 362)"/>
  <rect x="201" y="350" width="12" height="18" rx="3" fill="{p['accent']}"
    transform="rotate(-12 207 362)"/>
  <path d="M222 292 h52 l8 72 h-68 Z" fill="{p['shirt']}"/>
  <rect x="238" y="318" width="22" height="30" rx="6" fill="{p['awning_alt']}" opacity=".9"/>
  <circle cx="248" cy="256" r="30" fill="{p['skin']}"/>
  <path d="M218 254 a30 30 0 0 1 60 0 Z" fill="{p['hair']}"/>
  <circle cx="238" cy="264" r="3.4" fill="{p['roof']}"/>
  <circle cx="258" cy="264" r="3.4" fill="{p['roof']}"/>
  <path d="M239 276 q9 8 18 0" fill="none" stroke="{p['roof']}" stroke-width="3.5"
    stroke-linecap="round"/>
  <rect x="228" y="364" width="16" height="30" rx="7" fill="{p['pants']}"/>
  <rect x="254" y="364" width="16" height="30" rx="7" fill="{p['pants']}"/>
  <rect x="220" y="392" width="28" height="10" rx="5" fill="{p['roof']}"/>
  <rect x="250" y="392" width="28" height="10" rx="5" fill="{p['roof']}"/>
</g>'''


def website_card(p):
    return f'''<g id="info-card">
  <rect x="620" y="82" width="172" height="150" rx="16" fill="{p['card']}"
    stroke="{p['card_stroke']}" stroke-width="2"/>
  <circle cx="640" cy="100" r="4" fill="{p['amber']}"/>
  <circle cx="654" cy="100" r="4" fill="{p['line']}"/>
  <circle cx="668" cy="100" r="4" fill="{p['accent']}"/>
  <rect x="636" y="116" width="140" height="52" rx="10" fill="{p['silhouette']}"/>
  <path d="M676 156 v-24 h60 v24 Z" fill="{p['wall']}"/>
  <path d="M670 132 h72 l6 12 h-84 Z" fill="{p['accent']}"/>
  <circle cx="706" cy="122" r="7" fill="{p['amber']}"/>
  <rect x="636" y="180" width="96" height="10" rx="5" fill="{p['line']}"/>
  <rect x="636" y="198" width="70" height="9" rx="4.5" fill="{p['line_soft']}"/>
  <rect x="716" y="194" width="60" height="22" rx="11" fill="{p['accent']}"/>
  <circle cx="736" cy="205" r="4" fill="{p['card']}"/>
  <rect x="746" y="201" width="20" height="8" rx="4" fill="{p['card']}"/>
</g>'''


def chat_bubble(p):
    return f'''<g id="chat-bubble">
  <path d="M566 118 h64 a14 14 0 0 1 14 14 v22 a14 14 0 0 1 -14 14 h-40 l-18 16 v-16 h-6 a14 14 0 0 1 -14 -14 v-22 a14 14 0 0 1 14 -14 Z"
    fill="{p['accent']}"/>
  <circle cx="582" cy="143" r="5" fill="{p['card']}"/>
  <circle cx="598" cy="143" r="5" fill="{p['card']}"/>
  <circle cx="614" cy="143" r="5" fill="{p['card']}"/>
</g>'''


def plant(p, cx):
    return f'''<g id="plant-{cx}">
  <path d="M{cx} 398 c0 -22 -12 -30 -24 -34 c2 16 10 28 24 34 Z" fill="{p['plant']}"/>
  <path d="M{cx} 398 c0 -26 10 -38 24 -44 c0 20 -8 36 -24 44 Z" fill="{p['plant']}" opacity=".75"/>
  <path d="M{cx-16} 398 h32 l-5 34 h-22 Z" fill="{p['pot']}"/>
</g>'''


def pin_badge(p):
    return f'''<g id="badge">
  <circle cx="672" cy="322" r="27" fill="{p['glow']}" stroke="{p['accent']}" stroke-width="3"/>
  <path d="M672 302 c-10 0 -16 7 -16 15 c0 12 16 25 16 25 s16 -13 16 -25 c0 -8 -6 -15 -16 -15 Z"
    fill="{p['accent']}"/>
  <circle cx="672" cy="317" r="6" fill="{p['card']}"/>
</g>'''


def sparkles(p):
    pts = [(120, 292), (584, 262), (706, 262), (160, 84)]
    out = ""
    for x, y in pts:
        out += (f'<path d="M{x} {y-12} L{x+3.5} {y-3.5} L{x+12} {y} L{x+3.5} {y+3.5} '
                f'L{x} {y+12} L{x-3.5} {y+3.5} L{x-12} {y} L{x-3.5} {y-3.5} Z" '
                f'fill="{p["amber"]}" opacity=".9"/>')
    return f'<g id="sparkles">{out}</g>'


def barrier(p):
    """Striped stop-bar; drawn AFTER the focal package so it reads in front."""
    stripes = "".join(
        f'<path d="M{x} 316 l14 -20 h16 l-14 20 Z" fill="{p["bg"]}" opacity=".85"/>'
        for x in range(356, 520, 44))
    return (f'<g id="barrier"><rect x="344" y="296" width="192" height="20" rx="10" '
            f'fill="{p["amber"]}"/><clipPath id="barrier-clip">'
            f'<rect x="344" y="296" width="192" height="20" rx="10"/></clipPath>'
            f'<g clip-path="url(#barrier-clip)">{stripes}</g></g>')
