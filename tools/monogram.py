#!/usr/bin/env python3
"""Draw the Eon Meridian monogram as plain geometry: no font, so it looks the same everywhere.

Writes three files into assets/:
  monogram.svg       the full mark: EM in a heavy border, eonmeridian.com beneath
  monogram-mark.svg  the border and EM only, for the masthead, where the address would be
                     too small to read
  favicon.svg        the mark on a field, for the browser tab

Every letter is built from rectangles, polygons and elliptical rings, in a unit grid where the
square badge is 240 wide. Run: python3 tools/monogram.py
"""
import math, pathlib

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
BLUE = "#002FA7"     # International Klein Blue, flat
PAPER = "#efeadf"    # --paper in assets/site.css

S = 240              # badge side
B = 22               # border thickness: heavy
R_OUT, R_IN = 7, 2   # small corner radii, outside and inside

# EM: narrow, sharp, architectural
C = 100              # cap height
T = 17               # stem thickness
E_W, M_W, GAP = 56, 84, 13
ARM = 15             # E arm thickness (a little lighter than the stem, so the counters stay open)

# eonmeridian.com: a monoline geometric lowercase, about 30% smaller than the old mark's
X = 8.4              # x-height
ASC = 11.6           # ascender (d)
ST = 1.45            # stroke
BOWL = 6.6           # bowl width
TRACK = 2.15         # tracking between letters
URL_GAP = 19         # space between the EM baseline and the top of the address


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def rect(x, y, w, h):
    return f"M{f(x)} {f(y)}h{f(w)}v{f(h)}h{f(-w)}z"


def poly(pts):
    return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts) + "z"


def rrect(x, y, w, h, r):
    if r <= 0:
        return rect(x, y, w, h)
    return (f"M{f(x + r)} {f(y)}h{f(w - 2 * r)}a{f(r)} {f(r)} 0 0 1 {f(r)} {f(r)}"
            f"v{f(h - 2 * r)}a{f(r)} {f(r)} 0 0 1 {f(-r)} {f(r)}h{f(-(w - 2 * r))}"
            f"a{f(r)} {f(r)} 0 0 1 {f(-r)} {f(-r)}v{f(-(h - 2 * r))}a{f(r)} {f(r)} 0 0 1 {f(r)} {f(-r)}z")


def ellipse(cx, cy, rx, ry):
    return (f"M{f(cx - rx)} {f(cy)}a{f(rx)} {f(ry)} 0 1 0 {f(2 * rx)} 0"
            f"a{f(rx)} {f(ry)} 0 1 0 {f(-2 * rx)} 0z")


def arc_band(cx, cy, rx, ry, t, a0, a1):
    """A band of an elliptical ring from angle a0 to a1 (degrees, 0 = right, counter-clockwise
    on screen), t thick, with square ends."""
    def pt(a, k):
        r = math.radians(a)
        return cx + (rx - k) * math.cos(r), cy - (ry - k) * math.sin(r)
    big = 1 if (a1 - a0) % 360 > 180 else 0
    (x0, y0), (x1, y1) = pt(a0, 0), pt(a1, 0)
    (x2, y2), (x3, y3) = pt(a1, t), pt(a0, t)
    return (f"M{f(x0)} {f(y0)}A{f(rx)} {f(ry)} 0 {big} 0 {f(x1)} {f(y1)}"
            f"L{f(x2)} {f(y2)}A{f(rx - t)} {f(ry - t)} 0 {big} 1 {f(x3)} {f(y3)}z")


# ---- capitals: each returns (paths, advance); y is the baseline, caps go up to y - C

def cap_E(x, y):
    top = y - C
    mid = top + (C - ARM) / 2
    return [rect(x, top, T, C), rect(x, top, E_W, ARM), rect(x, mid, E_W - 5, ARM),
            rect(x, y - ARM, E_W, ARM)], E_W


def cap_M(x, y):
    top = y - C
    dw = T * 1.12                      # horizontal width of each diagonal
    half = M_W / 2
    # the V meets the baseline at a point; its inner notch sits on the parallel inner edges
    notch = top + (half - dw) * C / half
    v = poly([(x, top), (x + dw, top), (x + half, notch), (x + M_W - dw, top), (x + M_W, top),
              (x + half, y)])
    return [rect(x, top, T, C), rect(x + M_W - T, top, T, C), v], M_W


# ---- lowercase: each returns (paths, fill-rule-evenodd paths, advance); y is the baseline

def lc(ch, x, y):
    rx, ry = BOWL / 2, X / 2
    cy = y - ry
    if ch == "o":
        return [], [ellipse(x + rx, cy, rx, ry) + ellipse(x + rx, cy, rx - ST, ry - ST)], BOWL
    if ch == "e":
        return [arc_band(x + rx, cy, rx, ry, ST, 0, 325),
                rect(x + ST / 2, cy - ST / 2, BOWL - ST / 2, ST)], [], BOWL
    if ch == "c":
        return [arc_band(x + rx, cy, rx, ry, ST, 40, 320)], [], BOWL - 0.7
    if ch == "a":
        return [rect(x + BOWL - ST, y - X, ST, X)], \
               [ellipse(x + rx, cy, rx, ry) + ellipse(x + rx, cy, rx - ST, ry - ST)], BOWL
    if ch == "d":
        return [rect(x + BOWL - ST, y - ASC, ST, ASC)], \
               [ellipse(x + rx, cy, rx, ry) + ellipse(x + rx, cy, rx - ST, ry - ST)], BOWL
    if ch == "n":
        w = BOWL
        return [rect(x, y - X, ST, X), arc_band(x + w / 2, y - X + w / 2, w / 2, w / 2, ST, 0, 180),
                rect(x + w - ST, y - X + w / 2, ST, X - w / 2)], [], w
    if ch == "m":
        w = BOWL * 0.78
        out = [rect(x, y - X, ST, X)]
        for k in (0, 1):
            ox = x + k * (w - ST)
            out += [arc_band(ox + w / 2, y - X + w / 2, w / 2, w / 2, ST, 0, 180),
                    rect(ox + w - ST, y - X + w / 2, ST, X - w / 2)]
        return out, [], 2 * w - ST
    if ch == "r":
        w = BOWL * 0.62
        return [rect(x, y - X, ST, X), arc_band(x + w, y - X + w, w, w, ST, 55, 180)], [], w * 0.95
    if ch == "i":
        return [rect(x, y - X, ST, X), rect(x, y - X - ST * 2.1, ST, ST)], [], ST
    if ch == ".":
        return [rect(x, y - ST, ST, ST)], [], ST
    raise ValueError(ch)


def url_width(word):
    return sum(lc(ch, 0, 0)[2] for ch in word) + TRACK * (len(word) - 1)


def write_url(word, x, y):
    paths, odd = [], []
    for ch in word:
        p, o, adv = lc(ch, x, y)
        paths += p
        odd += o
        x += adv + TRACK
    return paths, odd


def svg(paths, odd, field, label):
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" role="img" '
           f'aria-label="{label}">']
    if field:
        out.append(f'  <path fill="{PAPER}" d="{rrect(0, 0, S, S, R_OUT)}"/>')
    # one element per shape: shapes overlap, and inside one path their windings would cancel
    out.append(f'  <g fill="{BLUE}">')
    out += [f'    <path fill-rule="evenodd" d="{d}"/>' for d in odd]
    out += [f'    <path d="{d}"/>' for d in paths]
    out.append("  </g>")
    out.append("</svg>\n")
    return "\n".join(out)


def build(with_url):
    border = rrect(0, 0, S, S, R_OUT) + rrect(B, B, S - 2 * B, S - 2 * B, R_IN)
    em_w = E_W + GAP + M_W
    word = "eonmeridian.com"
    block = C + (URL_GAP + X if with_url else 0)
    # centre vertically on the visible ink: the address has no descenders, its baseline is the
    # bottom of the block
    base = (S - block) / 2 + C
    x0 = (S - em_w) / 2
    paths, w = cap_E(x0, base)
    m, _ = cap_M(x0 + w + GAP, base)
    paths += m
    odd = [border]
    if with_url:
        uw = url_width(word)
        p, o = write_url(word, (S - uw) / 2, base + URL_GAP + X)
        paths += p
        odd += o
    return paths, odd


def main():
    p, o = build(True)
    (ASSETS / "monogram.svg").write_text(svg(p, o, True, "EM, eonmeridian.com"))
    p, o = build(False)
    (ASSETS / "monogram-mark.svg").write_text(svg(p, o, True, "EM"))
    (ASSETS / "favicon.svg").write_text(svg(p, o, True, "EM"))
    print("wrote assets/monogram.svg, assets/monogram-mark.svg, assets/favicon.svg")


if __name__ == "__main__":
    main()
