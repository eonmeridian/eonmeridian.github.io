"""Human Design plates: the BodyGraph (Self), the Penta (Other), the BodyGraph in the Mandala (Cosmos).

Deterministic: fixed geometry, no randomness. Writes
  assets/img/hd-self.svg, hd-other.svg, hd-cosmos.svg
Run: python3 tools/hdplates.py
"""
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img"

# the site's Martens palette (assets/site.css :root): black ink on the yellow plate, IKB fills
INK = "#0a0a0a"
MUTED = "#0a0a0a"
LINE = "#0a0a0a"
BLUE = "#002FA7"   # International Klein Blue, --ikb
PAPER = "#FFD600"  # --yellow, the plate a drawing sits on
MONO = "Courier New, monospace"

# --- BodyGraph ---------------------------------------------------------------
# Centre positions on a 400 x 600 frame and their shapes.
CENTERS = {
    "head":   (200, 62,  "tri_up"),
    "ajna":   (200, 150, "tri_down"),
    "throat": (200, 248, "square"),
    "g":      (200, 345, "diamond"),
    "heart":  (268, 382, "tri_small"),
    "spleen": (64,  452, "tri_right"),
    "sacral": (200, 465, "square"),
    "solar":  (336, 452, "tri_left"),
    "root":   (200, 552, "square"),
}

# Each channel joins two centres; a pair with several channels gets parallel lines.
# (gate, gate, centre, centre), the 36 channels.
CHANNELS = [
    (64, 47, "head", "ajna"), (61, 24, "head", "ajna"), (63, 4, "head", "ajna"),
    (17, 62, "ajna", "throat"), (43, 23, "ajna", "throat"), (11, 56, "ajna", "throat"),
    (31, 7, "throat", "g"), (8, 1, "throat", "g"), (33, 13, "throat", "g"), (20, 10, "throat", "g"),
    (45, 21, "throat", "heart"),
    (16, 48, "throat", "spleen"), (20, 57, "throat", "spleen"),
    (35, 36, "throat", "solar"), (12, 22, "throat", "solar"),
    (20, 34, "throat", "sacral"),
    (25, 51, "g", "heart"),
    (10, 57, "g", "spleen"),
    (15, 5, "g", "sacral"), (2, 14, "g", "sacral"), (46, 29, "g", "sacral"),
    (10, 34, "g", "sacral"),
    (26, 44, "heart", "spleen"),
    (40, 37, "heart", "solar"),
    (27, 50, "sacral", "spleen"), (34, 57, "sacral", "spleen"),
    (59, 6, "sacral", "solar"),
    (42, 53, "sacral", "root"), (3, 60, "sacral", "root"), (9, 52, "sacral", "root"),
    (32, 54, "spleen", "root"), (28, 38, "spleen", "root"), (18, 58, "spleen", "root"),
    (49, 19, "solar", "root"), (55, 39, "solar", "root"), (30, 41, "solar", "root"),
]

# A sample chart, not anyone's: these channels are defined, and so are their centres.
DEFINED = {(8, 1), (2, 14), (42, 53), (18, 58)}


def shape(kind, x, y, s, fill, stroke):
    a = f'fill="{fill}" stroke="{stroke}" stroke-width="1.4" stroke-linejoin="round"'
    if kind == "square":
        return f'<rect x="{x - s:.1f}" y="{y - s:.1f}" width="{2 * s:.1f}" height="{2 * s:.1f}" {a}/>'
    if kind == "diamond":
        d = s * 1.3
        pts = [(x, y - d), (x + d, y), (x, y + d), (x - d, y)]
    elif kind == "tri_up":
        pts = [(x, y - s), (x + s * 1.1, y + s * 0.8), (x - s * 1.1, y + s * 0.8)]
    elif kind == "tri_down":
        pts = [(x - s * 1.1, y - s * 0.8), (x + s * 1.1, y - s * 0.8), (x, y + s)]
    elif kind == "tri_small":
        s *= 0.7
        pts = [(x, y - s), (x + s * 1.1, y + s * 0.8), (x - s * 1.1, y + s * 0.8)]
    elif kind == "tri_right":
        pts = [(x - s * 0.8, y - s * 1.1), (x + s, y), (x - s * 0.8, y + s * 1.1)]
    elif kind == "tri_left":
        pts = [(x + s * 0.8, y - s * 1.1), (x - s, y), (x + s * 0.8, y + s * 1.1)]
    else:
        raise ValueError(kind)
    p = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    return f'<polygon points="{p}" {a}/>'


def bodygraph(tx=0.0, ty=0.0, k=1.0, s=34):
    """The BodyGraph as SVG elements, placed at (tx, ty) and scaled by k."""
    defined_centres = {c for g1, g2, a, b in CHANNELS if (g1, g2) in DEFINED for c in (a, b)}
    pairs = {}
    for ch in CHANNELS:
        pairs.setdefault(tuple(sorted(ch[2:])), []).append(ch)
    out = [f'<g transform="translate({tx:.1f} {ty:.1f}) scale({k:.3f})">']
    for (a, b), chans in sorted(pairs.items()):
        (x1, y1, _), (x2, y2, _) = CENTERS[a], CENTERS[b]
        dx, dy = x2 - x1, y2 - y1
        n = math.hypot(dx, dy)
        nx, ny = -dy / n, dx / n
        for i, (g1, g2, _, _) in enumerate(chans):
            off = (i - (len(chans) - 1) / 2) * 9
            on = (g1, g2) in DEFINED
            out.append(f'<line x1="{x1 + nx * off:.1f}" y1="{y1 + ny * off:.1f}" '
                       f'x2="{x2 + nx * off:.1f}" y2="{y2 + ny * off:.1f}" '
                       f'stroke="{BLUE if on else LINE}" stroke-width="{4 if on else 1.2}" '
                       f'stroke-linecap="round"/>')
    for name, (x, y, kind) in CENTERS.items():
        on = name in defined_centres
        out.append(shape(kind, x, y, s, BLUE if on else PAPER, BLUE if on else INK))
    out.append("</g>")
    return out


# --- Mandala -----------------------------------------------------------------
# The 64 gates around the wheel, starting at gate 41 (2 degrees Aquarius), each 5.625 degrees.
WHEEL = [41, 19, 13, 49, 30, 55, 37, 63, 22, 36, 25, 17, 21, 51, 42, 3, 27, 24, 2, 23, 8, 20,
         16, 35, 45, 12, 15, 52, 39, 53, 62, 56, 31, 33, 7, 4, 29, 59, 40, 64, 47, 6, 46, 18,
         48, 57, 32, 50, 28, 44, 1, 43, 14, 34, 9, 5, 26, 11, 10, 58, 38, 54, 61, 60]
START = 302.0  # ecliptic longitude of gate 41's first degree
SIGNS = ["ARI", "TAU", "GEM", "CAN", "LEO", "VIR", "LIB", "SCO", "SAG", "CAP", "AQU", "PIS"]


def pos(cx, cy, r, lon):
    """Point on the wheel: 0 degrees Aries on the left, longitude running counter-clockwise."""
    a = math.radians(180 - lon)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def mandala(cx, cy, r, lit=()):
    """Rings: zodiac outside, then the 64 gates. Gates in `lit` are marked in blue."""
    r_out, r_sign, r_gate, r_in = r, r * 0.88, r * 0.76, r * 0.66
    out = [f'<g fill="none" stroke="{INK}" stroke-width="1">']
    for rr in (r_out, r_sign, r_in):
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{rr:.1f}"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.62:.1f}" stroke="{LINE}" stroke-dasharray="2 5"/>')
    for i in range(12):  # sign boundaries
        x1, y1 = pos(cx, cy, r_sign, i * 30)
        x2, y2 = pos(cx, cy, r_out, i * 30)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    for i in range(64):  # gate boundaries
        lon = START + i * 5.625
        x1, y1 = pos(cx, cy, r_in, lon)
        x2, y2 = pos(cx, cy, r_sign, lon)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{LINE}" stroke-width="0.7"/>')
    out.append("</g>")
    for i, gate in enumerate(WHEEL):  # blue arcs under lit gates
        if gate in lit:
            a0, a1 = START + i * 5.625, START + (i + 1) * 5.625
            p = [pos(cx, cy, r_in, a0), pos(cx, cy, r_sign, a0), pos(cx, cy, r_sign, a1), pos(cx, cy, r_in, a1)]
            out.append(f'<path d="M{p[0][0]:.1f},{p[0][1]:.1f} L{p[1][0]:.1f},{p[1][1]:.1f} '
                       f'A{r_sign:.1f},{r_sign:.1f} 0 0 1 {p[2][0]:.1f},{p[2][1]:.1f} '
                       f'L{p[3][0]:.1f},{p[3][1]:.1f} A{r_in:.1f},{r_in:.1f} 0 0 0 {p[0][0]:.1f},{p[0][1]:.1f} Z" '
                       f'fill="{BLUE}"/>')
    fs = max(7, r * 0.032)
    out.append(f'<g font-family="{MONO}" font-size="{fs:.1f}" text-anchor="middle" dominant-baseline="central">')
    for i, gate in enumerate(WHEEL):
        x, y = pos(cx, cy, (r_gate + r_in) / 2 + r * 0.03, START + (i + 0.5) * 5.625)
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{PAPER if gate in lit else INK}">{gate}</text>')
    for i, s in enumerate(SIGNS):
        x, y = pos(cx, cy, (r_out + r_sign) / 2, i * 30 + 15)
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{MUTED}" letter-spacing="1">{s}</text>')
    out.append("</g>")
    return out


# --- Penta -------------------------------------------------------------------
# The Penta (a group of three to five) is the throat, the G and the sacral and the six
# channels between them. Gates read left to right, as on the BodyGraph.
PENTA_UPPER = [(31, 7), (8, 1), (33, 13)]   # throat -> G
PENTA_LOWER = [(15, 5), (2, 14), (46, 29)]  # G -> sacral
PENTA_LIT = {(8, 1), (15, 5), (46, 29)}     # a sample group, not anyone's


def penta(cx=400, gap=96):
    """Throat, G and sacral drawn wide, so three channels run side by side between each pair.
    Gate numbers sit inside each centre where its channel ends."""
    hw, hh = 150, 46            # throat and sacral: half width, half height
    gw, gh = 190, 110           # the G diamond: half width, half height
    y_t, y_g, y_s = 30 + hh, 300, 570 - hh
    lit_t = any(c in PENTA_LIT for c in PENTA_UPPER)
    lit_s = any(c in PENTA_LIT for c in PENTA_LOWER)
    fills = {"throat": lit_t, "g": lit_t or lit_s, "sacral": lit_s}

    def g_edge(dx, sign):       # y where x = cx + dx meets the diamond's top (-1) or bottom (+1) edge
        return y_g + sign * gh * (1 - abs(dx) / gw)

    out = []
    for row, (y0, sign) in ((PENTA_UPPER, (y_t + hh, -1)), (PENTA_LOWER, (y_s - hh, 1))):
        for i, ch in enumerate(row):
            dx = (i - 1) * gap
            out.append(f'<line x1="{cx + dx}" y1="{y0:.1f}" x2="{cx + dx}" y2="{g_edge(dx, sign):.1f}" '
                       f'stroke="{BLUE if ch in PENTA_LIT else INK}" stroke-width="12"/>')

    def fill(name):
        return (BLUE, BLUE) if fills[name] else (PAPER, INK)
    for name, y in (("throat", y_t), ("sacral", y_s)):
        f, st = fill(name)
        out.append(f'<rect x="{cx - hw}" y="{y - hh}" width="{2 * hw}" height="{2 * hh}" '
                   f'fill="{f}" stroke="{st}" stroke-width="3"/>')
    f, st = fill("g")
    out.append(f'<polygon points="{cx},{y_g - gh} {cx + gw},{y_g} {cx},{y_g + gh} {cx - gw},{y_g}" '
               f'fill="{f}" stroke="{st}" stroke-width="3" stroke-linejoin="round"/>')

    out.append(f'<g font-family="{MONO}" font-size="22" font-weight="bold" text-anchor="middle" dominant-baseline="central">')

    def label(x, y, gate, centre):
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{PAPER if fills[centre] else INK}">{gate}</text>')
    for i, (a, b) in enumerate(PENTA_UPPER):
        dx = (i - 1) * gap
        label(cx + dx, y_t + hh - 20, a, "throat")
        label(cx + dx, g_edge(dx, -1) + 24, b, "g")
    for i, (a, b) in enumerate(PENTA_LOWER):
        dx = (i - 1) * gap
        label(cx + dx, g_edge(dx, 1) - 24, a, "g")
        label(cx + dx, y_s - hh + 20, b, "sacral")
    out.append("</g>")
    return out


def svg(w, h, label, body):
    return "\n".join([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">',
                      f'<rect width="{w}" height="{h}" fill="{PAPER}"/>', *body, "</svg>", ""])


def plates():
    lit = {g for pair in DEFINED for g in pair}
    return {
        "hd-self.svg": svg(800, 600, "The BodyGraph: nine centers and the channels between them",
                           bodygraph(400 - 200 * 0.97, 8, 0.97)),
        "hd-other.svg": svg(800, 600, "The Penta: the throat, G and sacral centers and the six channels between them",
                            penta()),
        "hd-cosmos.svg": svg(800, 600, "The BodyGraph inside the Mandala",
                             mandala(400, 300, 285, lit) + bodygraph(400 - 200 * 0.56, 300 - 307 * 0.56, 0.56, 30)),
    }


def main():
    for name, text in plates().items():
        (OUT / name).write_text(text)
        print("wrote", OUT / name)


if __name__ == "__main__":
    main()
