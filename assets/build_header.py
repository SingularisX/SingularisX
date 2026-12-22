"""Draw the profile header (dark and light, animated and still). Run: python assets/build_header.py"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1200, 340
LOOP = 16.0
FONT = "font-family=\"-apple-system,'Segoe UI',Helvetica,Arial,sans-serif\""
MONO = "font-family=\"ui-monospace,SFMono-Regular,Menlo,Consolas,monospace\""
THEMES = {
    "dark": dict(bg="#0e151c", ink="#e8edf2", mut="#93a1b0", line="#1d2a36", grid="#253341", blue="#338ced", orange="#e76624"),
    "light": dict(bg="#f6f8fa", ink="#191919", mut="#59636e", line="#e3e8ed", grid="#d5dce3", blue="#257de0", orange="#d9591a"),
}
# Search lanes on the right: x from 700 to 1150, y from 60 to 280
LANES = [700, 775, 850, 925, 1000, 1075, 1150]
PEOPLE = [(700, 130), (850, 205), (1000, 110), (1075, 235)]


def contours(t):
    """Terrain contour lines: noisy rings around two hills."""
    out = []
    for cx, cy, r0, n, ph in ((980, 190, 26, 9, 0.4), (560, 330, 30, 6, 2.1)):
        for k in range(n):
            r = r0 + k * 30
            pts = []
            for a in range(0, 360, 10):
                q = math.radians(a)
                rr = r * (1 + 0.13 * math.sin(2 * q + ph + k * .22) + 0.07 * math.sin(3 * q - ph + k * .3))
                pts.append(f"{cx + 1.35 * rr * math.cos(q):.0f},{cy + rr * math.sin(q):.0f}")
            out.append(f'<path d="M{"L".join(pts)}Z"/>')
    return f'<g fill="none" stroke="{t["line"]}" stroke-width="1.2" stroke-linejoin="round">{"".join(out)}</g>'


def sweep():
    pts = []
    for i, x in enumerate(LANES):
        pts += [(x, 60), (x, 280)] if i % 2 == 0 else [(x, 280), (x, 60)]
    return pts


def build(theme, animated):
    t = THEMES[theme]
    pts = sweep()
    cum = [0.0]
    for a, b in zip(pts, pts[1:]):
        cum.append(cum[-1] + math.dist(a, b))
    d = "M" + "L".join(f"{x},{y}" for x, y in pts)
    fly = .82                       # share of the loop spent flying, then hold

    def when(px, py):
        for (a, b, c) in zip(pts, pts[1:], cum):
            if a[0] == b[0] == px:
                return (c + abs(py - a[1])) / cum[-1] * fly

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="Sutirtha Halder. Drones that find people and bring them help, without internet.">',
         f'<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="12"/></clipPath></defs><g clip-path="url(#c)">',
         f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>', contours(t),
         f'<text x="56" y="138" font-size="52" font-weight="650" letter-spacing="-1" fill="{t["ink"]}" {FONT}>Sutirtha Halder</text>',
         f'<text x="58" y="182" font-size="21" fill="{t["mut"]}" {FONT}>Drones that find people and bring them help,</text>',
         f'<text x="58" y="210" font-size="21" fill="{t["mut"]}" {FONT}>without internet.</text>',
         f'<rect x="58" y="240" width="44" height="3" rx="1.5" fill="{t["orange"]}"/>',
         f'<path d="{d}" fill="none" stroke="{t["grid"]}" stroke-width="1.5" stroke-dasharray="3 6"/>']
    line = f'<path d="{d}" fill="none" stroke="{t["blue"]}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
    if animated:
        o.append(line + f' pathLength="1" stroke-dasharray="1 1"><animate attributeName="stroke-dashoffset" values="1;0;0" '
                 f'keyTimes="0;{fly};1" dur="{LOOP}s" repeatCount="indefinite"/></path>')
    else:
        o.append(line + "/>")
    for x, y in PEOPLE:
        k = when(x, y)
        show = (f'<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{k:.4f};{k + .012:.4f};1" '
                f'dur="{LOOP}s" repeatCount="indefinite"/>') if animated else ""
        ping = (f'<circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{t["orange"]}" stroke-width="2" opacity="0">'
                f'<animate attributeName="r" values="9;9;34;34" keyTimes="0;{k:.4f};{k + .09:.4f};1" dur="{LOOP}s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="0;0;.9;0;0" keyTimes="0;{k:.4f};{k + .001:.4f};{k + .09:.4f};1" dur="{LOOP}s" repeatCount="indefinite"/>'
                f'</circle>') if animated else ""
        o.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{t["mut"]}"/>{ping}'
                 f'<circle cx="{x}" cy="{y}" r="7" fill="{t["orange"]}" stroke="{t["bg"]}" stroke-width="2.5">{show}</circle>')
    body = (f'<g fill="none" stroke="{t["ink"]}" stroke-width="2"><path d="M-9,-9L9,9M-9,9L9,-9"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{t["bg"]}"/>' for x in (-10, 10) for y in (-10, 10))
            + f'</g><circle r="4.5" fill="{t["ink"]}"/>')
    if animated:
        o.append(f'<g><animateMotion path="{d}" keyPoints="0;1;1" keyTimes="0;{fly};1" calcMode="linear" dur="{LOOP}s" repeatCount="indefinite"/>{body}</g>')
    else:
        x, y = pts[-1]
        o.append(f'<g transform="translate({x} {y})">{body}</g>')
    o.append("</g></svg>\n")
    name = f"header-{theme}{'' if animated else '-still'}.svg"
    with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(o))
    print(name)


for th in THEMES:
    for an in (True, False):
        build(th, an)
