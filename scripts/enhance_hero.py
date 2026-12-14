"""Insert real rotating 3D objects, tilted orbits and depth-layered particles into the hero SVG.
Idempotent: replaces the block between the 3D-ENHANCE markers."""
import math, random, pathlib, re, itertools
P = pathlib.Path(__file__).resolve().parent.parent / "assets" / "MD_Saifullah_Sharafat.svg"
N = 72  # frames per revolution

def rot(v, axis, th):
    ax = [a / math.sqrt(sum(b * b for b in axis)) for a in axis]
    c, s = math.cos(th), math.sin(th)
    d = sum(a * b for a, b in zip(ax, v))
    cr = (ax[1]*v[2]-ax[2]*v[1], ax[2]*v[0]-ax[0]*v[2], ax[0]*v[1]-ax[1]*v[0])
    return [v[i]*c + cr[i]*s + ax[i]*d*(1-c) for i in range(3)]

def proj(v, cx, cy, r):
    k = 1 / (1 - v[2] * 0.18)
    return cx + v[0] * r * k, cy + v[1] * r * k, k

def edges_of(verts):
    m = min(math.dist(a, b) for a, b in itertools.combinations(verts, 2))
    return [(i, j) for (i, a), (j, b) in itertools.combinations(enumerate(verts), 2) if abs(math.dist(a, b) - m) < 1e-6 * 10 + m * 0.01]

def solid(verts, cx, cy, r, axis, color, dur, width=1.6):
    E = edges_of(verts)
    frames = []
    for f in range(N + 1):
        th = 2 * math.pi * f / N
        pts = [proj(rot(v, axis, th), cx, cy, r) for v in verts]
        frames.append("".join(f"M{pts[i][0]:.1f} {pts[i][1]:.1f}L{pts[j][0]:.1f} {pts[j][1]:.1f}" for i, j in E))
    p0 = frames[0]
    return (f'<path d="{p0}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" filter="url(#cyanGlow)" opacity=".95">'
            f'<animate attributeName="d" dur="{dur}s" repeatCount="indefinite" values="{";".join(frames)}"/></path>')

phi = (1 + 5 ** .5) / 2
ico = [(0, s1, s2 * phi) for s1 in (1, -1) for s2 in (1, -1)] + [(s1, s2 * phi, 0) for s1 in (1, -1) for s2 in (1, -1)] + [(s2 * phi, 0, s1) for s1 in (1, -1) for s2 in (1, -1)]
ico = [tuple(c / math.sqrt(1 + phi * phi) for c in v) for v in ico]
cube = [(x, y, z) for x in (-.58, .58) for y in (-.58, .58) for z in (-.58, .58)]
octa = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]

def globe(cx, cy, r, n=84, dur=18):
    out = []
    for i in range(n):  # fibonacci sphere
        y = 1 - 2 * (i + .5) / n
        rad = math.sqrt(1 - y * y)
        a = math.pi * (3 - 5 ** .5) * i
        v = (rad * math.cos(a), y, rad * math.sin(a))
        X, Y, O, R = [], [], [], []
        for f in range(N + 1):
            w = rot(v, (0.12, 1, 0.08), 2 * math.pi * f / N)
            px, py, k = proj(w, cx, cy, r)
            X.append(f"{px:.1f}"); Y.append(f"{py:.1f}")
            O.append(f"{0.12 + 0.88 * (w[2] + 1) / 2:.2f}"); R.append(f"{(0.7 + 1.5 * (w[2] + 1) / 2):.2f}")
        col = "#6bfbff" if i % 3 else "#a78bfa"
        out.append(f'<circle r="1.5" fill="{col}"><animate attributeName="cx" dur="{dur}s" repeatCount="indefinite" values="{";".join(X)}"/>'
                   f'<animate attributeName="cy" dur="{dur}s" repeatCount="indefinite" values="{";".join(Y)}"/>'
                   f'<animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" values="{";".join(O)}"/>'
                   f'<animate attributeName="r" dur="{dur}s" repeatCount="indefinite" values="{";".join(R)}"/></circle>')
    ring = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*k:.1f}" fill="none" stroke="#22d3ee" stroke-opacity=".22"/>' for k in (.28,))
    return f'<g filter="url(#cyanGlow)">{"".join(out)}</g>' + ring

random.seed(7)
particles = []
for i in range(46):
    layer = random.choice((1, 2, 3))
    x, y = random.uniform(20, 1580), random.uniform(60, 500)
    r = (0.9, 1.5, 2.3)[layer - 1]
    dur = (16, 10, 6.5)[layer - 1] * random.uniform(.8, 1.3)
    col = random.choice(("#6bfbff", "#a78bfa", "#6dff9c", "#ff7ad9"))
    particles.append(f'<circle class="pt" cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{col}" style="animation-duration:{dur:.1f}s;animation-delay:-{random.uniform(0,dur):.1f}s;--d:{(-40,-80,-140)[layer-1]}px"/>')

orbit = lambda rx, ry, rot_, dur, col, delay: (
    f'<g transform="translate(214 247) rotate({rot_})"><ellipse rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-opacity=".55" stroke-width="1.4" stroke-dasharray="2 7"/>'
    f'<circle r="5" fill="{col}" filter="url(#cyanGlow)"><animateMotion dur="{dur}s" begin="{delay}s" repeatCount="indefinite" path="M{-rx} 0 a{rx} {ry} 0 1 1 {2*rx} 0 a{rx} {ry} 0 1 1 {-2*rx} 0"/></circle></g>')

block = f'''    <!-- 3D-ENHANCE -->
    <style>
      .pt{{animation:ptr linear infinite;opacity:0}}
      @keyframes ptr{{0%{{transform:translateY(0);opacity:0}}15%{{opacity:.85}}85%{{opacity:.6}}100%{{transform:translateY(var(--d));opacity:0}}}}
      .bob{{animation:bob 6s ease-in-out infinite}}@keyframes bob{{50%{{transform:translateY(-9px)}}}}
      .bob2{{animation:bob 7.5s ease-in-out -2s infinite}}
    </style>
    <g class="pts">{"".join(particles)}</g>
    {orbit(262, 64, -24, 9, "#6bfbff", 0)}
    {orbit(236, 46, 28, 13, "#a78bfa", -4)}
    <g class="bob">{globe(1478, 132, 62)}</g>
    <g class="bob2">{solid(ico, 548, 104, 34, (0.3, 1, 0.2), "#6dff9c", 12)}</g>
    <g class="bob">{solid(cube, 930, 452, 30, (1, 0.7, 0.2), "#ff7ad9", 15)}</g>
    <g class="bob2">{solid(octa, 1030, 84, 26, (0.2, 1, 0.5), "#a78bfa", 10)}</g>
    <!-- /3D-ENHANCE -->
'''
s = P.read_text(encoding="utf-8")
s = re.sub(r"[ ]*<!-- 3D-ENHANCE -->.*?<!-- /3D-ENHANCE -->\n", "", s, flags=re.S)
mark = "    <!-- small creator mark only -->"
assert mark in s
P.write_text(s.replace(mark, block + mark), encoding="utf-8")
print(P.stat().st_size)
