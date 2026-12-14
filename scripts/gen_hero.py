"""Generate the hero banner: Sense -> Edge -> Perceive -> Trust -> Decide (IoT + computer vision)."""
import math, random, itertools, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "MD_Saifullah_Sharafat.svg"
W, H = 1600, 600
random.seed(11)
C1, C2, C3, C4, C5 = "#22d3ee", "#a78bfa", "#6dff9c", "#ff7ad9", "#fb923c"

def P(cx, cy, x, y, z): return (cx + (x - y) * .866, cy + (x + y) * .5 - z)
def poly(pts, fill, extra=""): return '<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="{fill}" {extra}/>'
def box(cx, cy, wx, wy, w, d, h, top, left, right, z0=0, extra=""):
    p = lambda x, y, z: P(cx, cy, wx + x, wy + y, z + z0)
    return (poly([p(0, d, 0), p(w, d, 0), p(w, d, h), p(0, d, h)], left) + poly([p(w, 0, 0), p(w, d, 0), p(w, d, h), p(w, 0, h)], right)
            + poly([p(0, 0, h), p(w, 0, h), p(w, d, h), p(0, d, h)], top, extra))

# ---------- rotating wireframes (precomputed 3D) ----------
NF = 48
def rot(v, axis, th):
    n = math.sqrt(sum(a * a for a in axis)); ax = [a / n for a in axis]
    c, s = math.cos(th), math.sin(th); d = sum(a * b for a, b in zip(ax, v))
    cr = (ax[1]*v[2]-ax[2]*v[1], ax[2]*v[0]-ax[0]*v[2], ax[0]*v[1]-ax[1]*v[0])
    return [v[i]*c + cr[i]*s + ax[i]*d*(1-c) for i in range(3)]
def proj(v, cx, cy, r):
    k = 1 / (1 - v[2] * .18); return cx + v[0]*r*k, cy + v[1]*r*k
def wire(verts, edges, cx, cy, r, axis, color, dur):
    fr = []
    for f in range(NF + 1):
        pts = [proj(rot(v, axis, 2*math.pi*f/NF), cx, cy, r) for v in verts]
        fr.append("".join(f"M{pts[i][0]:.1f} {pts[i][1]:.1f}L{pts[j][0]:.1f} {pts[j][1]:.1f}" for i, j in edges))
    return (f'<path d="{fr[0]}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round" filter="url(#glow)">'
            f'<animate attributeName="d" dur="{dur}s" repeatCount="indefinite" values="{";".join(fr)}"/></path>')
def vox_cube(cx, cy, r, color, dur):
    verts = [(x, y, z) for x in (-.6, .6) for y in (-.6, .6) for z in (-.6, .6)]
    edges = [(i, j) for (i, a), (j, b) in itertools.combinations(enumerate(verts), 2) if abs(math.dist(a, b) - 1.2) < 1e-6]
    # inner slice planes (3 stacked layers like SPECT slices)
    out = wire(verts, edges, cx, cy, r, (1, .8, .25), color, dur)
    for zz in (-.2, .2):
        v2 = [(x, y, zz) for x in (-.6, .6) for y in (-.6, .6)]
        e2 = [(0, 1), (1, 3), (3, 2), (2, 0)]
        out += wire(v2, e2, cx, cy, r, (1, .8, .25), C2, dur).replace('stroke-width="2"', 'stroke-width="1.2" opacity=".7"')
    return out
def globe(cx, cy, r, n=56, dur=18):
    out = []
    for i in range(n):
        y = 1 - 2*(i+.5)/n; rad = math.sqrt(1 - y*y); a = math.pi*(3-5**.5)*i; v = (rad*math.cos(a), y, rad*math.sin(a))
        X, Y, O, R = [], [], [], []
        for f in range(NF + 1):
            w = rot(v, (.12, 1, .08), 2*math.pi*f/NF); px, py = proj(w, cx, cy, r); t = (w[2]+1)/2
            X.append(f"{px:.1f}"); Y.append(f"{py:.1f}"); O.append(f"{.12+.88*t:.2f}"); R.append(f"{.8+1.6*t:.2f}")
        col = C1 if i % 3 else C2
        out.append(f'<circle r="1.5" fill="{col}"><animate attributeName="cx" dur="{dur}s" repeatCount="indefinite" values="{";".join(X)}"/>'
                   f'<animate attributeName="cy" dur="{dur}s" repeatCount="indefinite" values="{";".join(Y)}"/>'
                   f'<animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" values="{";".join(O)}"/>'
                   f'<animate attributeName="r" dur="{dur}s" repeatCount="indefinite" values="{";".join(R)}"/></circle>')
    return f'<g filter="url(#glow)">{"".join(out)}</g><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.28:.1f}" fill="none" stroke="{C1}" stroke-opacity=".3"/>'

parts = []
# ---------- headings ----------
STAGES = [(150, "01", "SENSE", "Soil NPK · weather"), (440, "02", "EDGE", "Pi · ESP32 · telemetry"),
          (790, "03", "PERCEIVE", "Self-supervised · Swin · DETR"), (1230, "04", "TRUST", "Calibration · shift"),
          (1464, "05", "DECIDE", "Crop · disease")]
# stage 4 & 5 centres are close; shift headings slightly
HX = {0: 150, 1: 440, 2: 790, 3: 1225, 4: 1464}
for i, (cx, num, name, sub) in enumerate(STAGES):
    x = HX[i]
    parts.append(f'<text x="{x}" y="58" text-anchor="middle" class="hd"><tspan fill="{C2}">{num}</tspan> {name}</text><text x="{x}" y="86" text-anchor="middle" class="sb">{sub}</text>')

# ---------- stage 1: isometric field with IoT soil probes ----------
fx, fy, T = 150, 232, 38
tiles, plants, probes = [], [], []
dis = {(0, 2), (2, 1), (3, 3)}
probe_at = {(1, 1): "NPK", (2, 3): "pH", (3, 0): "T·RH"}
for s in range(7):
    for i in range(4):
        j = s - i
        if not 0 <= j < 4: continue
        top = "#12304a" if (i + j) % 2 else "#0f2740"
        tiles.append(box(fx, fy, i*T, j*T, T-2, T-2, 8, top, "#0a1a2c", "#0c2036", extra=f'stroke="{C1}" stroke-opacity=".25"'))
        sx, sy = P(fx, fy, i*T + T/2, j*T + T/2, 8)
        if (i, j) in probe_at:
            hx, hy = sx, sy - 66
            probes.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#9fb8cc" stroke-width="3"/>'
                          f'<ellipse class="ring" cx="{sx:.1f}" cy="{sy:.1f}" rx="18" ry="10" fill="none" stroke="{C1}" stroke-width="2" style="animation-delay:{random.uniform(0,2):.1f}s"/>'
                          f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="6" fill="{C1}" filter="url(#glow)" class="blink"/>'
                          f'<text x="{hx:.1f}" y="{hy-14:.1f}" text-anchor="middle" class="tg">{probe_at[(i, j)]}</text>')
            tiles.append("")
        else:
            bad = (i, j) in dis
            col, dk = ("#34d399", "#059669")
            plants.append(f'<g class="sway" style="animation-delay:{random.uniform(0,2):.1f}s"><polygon points="{sx-11:.1f},{sy:.1f} {sx:.1f},{sy-34:.1f} {sx+11:.1f},{sy:.1f}" fill="{col}"/>'
                          f'<polygon points="{sx:.1f},{sy-34:.1f} {sx+11:.1f},{sy:.1f} {sx+2:.1f},{sy+2:.1f}" fill="{dk}"/>'
                          + (f'<circle cx="{sx-1:.1f}" cy="{sy-14:.1f}" r="5" fill="{C5}" class="blink"/>' if bad else "") + '</g>')
# draw back-to-front: tiles then plants/probes interleaved roughly by depth is fine (plants are small)
parts.append("".join(tiles) + "".join(plants) + "".join(probes))
parts.append(f'<text x="150" y="435" text-anchor="middle" class="lb">FIELD NODES</text>')

# ---------- stage 2: Raspberry Pi + ESP32 ----------
# ESP32 (behind)
ex, ey = 520, 205
parts.append(box(ex, ey, 0, 0, 90, 56, 6, "#134e4a", "#0b2f2d", "#0e3b38"))
parts.append(box(ex, ey, 12, 14, 34, 28, 6, "#1b2a3c", "#101a28", "#142133", z0=6))
parts.append(f'<polyline points="' + " ".join(f"{P(ex,ey,60+k*5,10+(k%2)*10,6)[0]:.1f},{P(ex,ey,60+k*5,10+(k%2)*10,6)[1]:.1f}" for k in range(7)) + f'" fill="none" stroke="{C1}" stroke-width="2"/>')
wx, wy = P(ex, ey, 70, 28, 6)
for k, r in enumerate((16, 30, 44)):
    parts.append(f'<path class="arc" style="animation-delay:{k*.35}s" d="M{wx-r*.8:.1f} {wy-12-r*.6:.1f} A{r} {r} 0 0 1 {wx+r*.8:.1f} {wy-12-r*.6:.1f}" fill="none" stroke="{C1}" stroke-width="3" stroke-linecap="round"/>')
parts.append(f'<text x="{ex-58}" y="{ey+34}" text-anchor="end" class="lb">ESP32</text>')
# Raspberry Pi
px_, py_ = 432, 280
parts.append(box(px_, py_, 0, 0, 150, 100, 8, "#0f6a5c", "#0a3f38", "#0c4f46", extra=f'stroke="#34d399" stroke-opacity=".5"'))
parts.append(box(px_, py_, 52, 30, 42, 42, 8, "#223247", "#121c2b", "#18263a", z0=8))
for k in range(20):
    parts.append(box(px_, py_, 12 + k*6.4, 5, 4, 4, 5, "#fbbf24", "#a16207", "#ca8a04", z0=8))
parts.append(box(px_, py_, 112, 52, 30, 24, 14, "#94a3b8", "#475569", "#64748b", z0=8))
parts.append(box(px_, py_, 112, 20, 30, 24, 14, "#94a3b8", "#475569", "#64748b", z0=8))
lx, ly = P(px_, py_, 18, 80, 8)
parts.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="4" fill="{C3}" filter="url(#glow)" class="blink"/><circle cx="{lx+14:.1f}" cy="{ly+7:.1f}" r="4" fill="{C5}" class="blink2"/>')
parts.append(f'<text x="{px_+20}" y="{py_+168}" text-anchor="middle" class="lb">RASPBERRY PI</text>')
# telemetry links
for d in ("M270 320 C 300 340, 320 330, 350 330", "M575 300 C 610 300, 625 330, 650 335"):
    parts.append(f'<path d="{d}" fill="none" stroke="{C1}" stroke-width="2.5" stroke-dasharray="6 10" class="flow"/>')

# ---------- stage 3: exploded layer stack ----------
sx0, sy0, PW, PD = 765, 335, 150, 110
Z = [0, 62, 124, 186]
leaf = "M18 55 C45 8 110 8 138 55 C110 102 45 102 18 55Z"
def plane(z, idx, body, fillop):
    return (f'<g class="bob" style="animation-delay:{-idx*1.1}s"><g transform="matrix(.866 .5 -.866 .5 {sx0} {sy0 - z})">'
            f'<rect width="{PW}" height="{PD}" rx="4" fill="#07192b" fill-opacity="{fillop}" stroke="{C1}" stroke-opacity=".8" stroke-width="1.6"/>{body}</g></g>')
corner = lambda u, v, z: P(sx0, sy0, u, v, z)
for (u, v) in ((PW, PD), (0, PD), (PW, 0)):
    a, b = corner(u, v, 0), corner(u, v, Z[-1])
    parts.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{C1}" stroke-opacity=".45" stroke-dasharray="4 6" class="flow"/>')
l0 = f'<path d="{leaf}" fill="#2f9e5a"/><path d="M22 55 H134" stroke="#bbf7d0" stroke-opacity=".6" stroke-width="2"/><circle cx="62" cy="44" r="7" fill="#92400e"/><circle cx="96" cy="64" r="6" fill="#b45309"/><circle cx="84" cy="36" r="4" fill="#92400e"/>'
l1 = f'<path d="{leaf}" fill="{C1}" fill-opacity=".45" stroke="{C1}" stroke-width="2"/><circle cx="62" cy="44" r="9" fill="{C4}" fill-opacity=".85"/><circle cx="96" cy="64" r="8" fill="{C4}" fill-opacity=".85"/><circle cx="84" cy="36" r="6" fill="{C4}" fill-opacity=".85"/>'
cells = ""
for r in range(7):
    for c in range(10):
        hot = (c in (3, 4) and r in (2, 3)) or (c in (6, 7) and r in (3, 4)) or (c == 5 and r == 2) or random.random() < .07
        x, y = c*15, r*15.7
        cells += f'<rect x="{x}" y="{y:.1f}" width="15" height="15.7" fill="none" stroke="{C1}" stroke-opacity=".35"/>'
        if hot: cells += f'<rect x="{x}" y="{y:.1f}" width="15" height="15.7" fill="{C2 if c>5 else C1}" class="hot" style="animation-delay:{random.uniform(0,2.5):.1f}s"/>'
l2 = cells
l3 = (f'<rect x="50" y="28" width="30" height="28" fill="none" stroke="{C3}" stroke-width="2.5"/><rect x="82" y="48" width="28" height="28" fill="none" stroke="{C3}" stroke-width="2.5"/>'
      f'<rect x="72" y="22" width="26" height="18" fill="none" stroke="{C3}" stroke-width="2.5"/>'
      f'<rect width="150" height="4" fill="{C3}" fill-opacity=".8" filter="url(#glow)"><animate attributeName="y" values="0;106;0" dur="3.6s" repeatCount="indefinite"/></rect>')
for idx, (z, body, fo) in enumerate(zip(Z, (l0, l1, l2, l3), (.95, .6, .5, .35))):
    parts.append(plane(z, idx, body, fo))
labels = ["RGB · self-supervised", "Segmentation", "Attention · Swin / ViT", "Detection · DETR"]
for z, t in zip(Z, labels):
    cx_, cy_ = corner(PW, 0, z)
    parts.append(f'<line x1="{cx_:.1f}" y1="{cy_:.1f}" x2="{cx_+22:.1f}" y2="{cy_:.1f}" stroke="{C1}" stroke-opacity=".7"/><text x="{cx_+28:.1f}" y="{cy_+6:.1f}" class="lb2">{t}</text>')

# ---------- stage 4: trust (calibration) + 3D volume ----------
parts.append(f'<g><rect x="1125" y="112" width="215" height="215" rx="14" fill="#081425" fill-opacity=".85" stroke="{C1}" stroke-opacity=".55" stroke-width="1.6"/>'
             f'<text x="1143" y="142" class="lb">RELIABILITY</text>'
             f'<path d="M1150 300 V168 M1150 300 H1318" stroke="#5f7691" stroke-width="2" fill="none"/>'
             f'<path d="M1150 300 L1318 168" stroke="#7d93ad" stroke-dasharray="5 6" stroke-width="2"/>'
             f'<path d="M1150 300 C1190 292, 1230 270, 1318 190" fill="none" stroke="{C2}" stroke-width="3" stroke-dasharray="3 7" opacity=".8"/>'
             f'<path d="M1150 300 C1190 268, 1245 222, 1318 170" fill="none" stroke="{C1}" stroke-width="4" stroke-linecap="round" class="draw" filter="url(#glow)"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{C3}" class="blink" style="animation-delay:{k*.3}s"/>' for k, (x, y) in enumerate(((1185, 262), (1225, 232), (1268, 202), (1305, 177))))
             + f'<text x="1234" y="320" text-anchor="middle" class="sb2">confidence → accuracy</text></g>')
parts.append(f'<g class="bob2">{vox_cube(1232, 418, 44, C1, 14)}</g><text x="1232" y="486" text-anchor="middle" class="lb">3D SPECT VOLUME</text>')

# ---------- stage 5: decision dashboard ----------
parts.append(f'<rect x="1362" y="112" width="206" height="215" rx="14" fill="#081425" fill-opacity=".85" stroke="{C3}" stroke-opacity=".55" stroke-width="1.6"/>'
             f'<text x="1380" y="142" class="lb">LIVE DECISION</text><circle cx="1546" cy="136" r="6" fill="{C3}" class="blink" filter="url(#glow)"/>')
bars = []
for k, (hgt, nm, col) in enumerate(((46, "N", (C1, "#16a8c4", "#0e7490")), (70, "P", (C2, "#6366f1", "#4338ca")), (32, "K", (C3, "#34d399", "#059669")))):
    b = box(1412, 200, k*42, 0, 28, 28, hgt, col[0], col[1], col[2])
    lx_, ly_ = P(1412, 200, k*42 + 14, 28, 0)
    bars.append(f'<g class="up" style="animation-delay:{k*.25}s">{b}</g><text x="{lx_:.1f}" y="{ly_+20:.1f}" text-anchor="middle" class="lb">{nm}</text>')
parts.append("".join(bars))
parts.append(f'<text x="1464" y="306" text-anchor="middle" class="sb2">recommended crop</text>')
parts.append(f'<g class="bob">{globe(1464, 412, 46)}</g><text x="1464" y="486" text-anchor="middle" class="lb">CLOUD MONITOR</text>')

# ---------- data bus ----------
bus = "M40 520 H1560"
nodes = "".join(f'<circle cx="{x}" cy="520" r="9" fill="#06111f" stroke="{C1}" stroke-width="2.5"/><circle cx="{x}" cy="520" r="9" fill="none" stroke="{C1}" class="ring2" style="animation-delay:{i*.6}s"/>' for i, x in enumerate((150, 440, 790, 1225, 1464)))
pk = "".join(f'<circle r="5" fill="{C1 if k%2 else C3}" filter="url(#glow)"><animateMotion dur="8s" begin="-{k*1.6}s" repeatCount="indefinite" path="{bus}"/></circle>' for k in range(5))
parts.append(f'<path d="{bus}" stroke="url(#ln)" stroke-width="3" stroke-opacity=".5" fill="none"/><path d="{bus}" stroke="{C1}" stroke-width="3" stroke-dasharray="4 14" fill="none" class="flow"/>{nodes}{pk}')

# ---------- ticker ----------
parts.append(f'<text x="800" y="578" text-anchor="middle" class="tk">IoT <tspan fill="{C2}">·</tspan> EDGE AI <tspan fill="{C2}">·</tspan> COMPUTER VISION <tspan fill="{C2}">·</tspan> SELF-SUPERVISED LEARNING <tspan fill="{C2}">·</tspan> TRUSTWORTHY AI <tspan fill="{C2}">·</tspan> PRECISION AGRICULTURE</text>')

# ---------- particles ----------
pts = ""
for i in range(40):
    layer = random.choice((1, 2, 3)); r = (.9, 1.5, 2.3)[layer-1]; d = (16, 10, 6.5)[layer-1] * random.uniform(.8, 1.3)
    pts += f'<circle class="pt" cx="{random.uniform(20,1580):.0f}" cy="{random.uniform(110,500):.0f}" r="{r}" fill="{random.choice((C1,C2,C3,C4))}" style="animation-duration:{d:.1f}s;animation-delay:-{random.uniform(0,d):.1f}s;--d:{(-40,-80,-140)[layer-1]}px"/>'

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Sense, edge, perceive, trust, decide</title>
<desc id="d">An animated isometric pipeline: field sensors feed Raspberry Pi and ESP32 edge devices, whose data flows into a layered computer-vision stack, a calibration check and a live crop decision dashboard.</desc>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#040a14"/><stop offset=".55" stop-color="#091426"/><stop offset="1" stop-color="#120a26"/></linearGradient>
<linearGradient id="ln" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C1}"/><stop offset=".5" stop-color="{C2}"/><stop offset="1" stop-color="{C3}"/></linearGradient>
<linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#9fe9ff" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{C1}" stroke-opacity=".06"/></pattern>
<filter id="glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
<clipPath id="clip"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="28"/></clipPath>
<style>
.hd{{font:700 26px 'Courier New',monospace;fill:#e6f7ff;letter-spacing:3px}}
.sb{{font:400 18px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#9fb3c8}}
.sb2{{font:400 15px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#8aa0b8}}
.lb{{font:700 16px 'Courier New',monospace;fill:{C1};letter-spacing:2px}}
.lb2{{font:600 18px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#e6f7ff}}
.tg{{font:700 17px 'Courier New',monospace;fill:#e6f7ff;paint-order:stroke;stroke:#050b14;stroke-width:5px;stroke-linejoin:round}}
.tk{{font:700 19px 'Courier New',monospace;fill:#cfe9f5;letter-spacing:1px}}
.bob{{animation:bob 6s ease-in-out infinite}}.bob2{{animation:bob 7.5s ease-in-out -2s infinite}}@keyframes bob{{50%{{transform:translateY(-9px)}}}}
.sway{{transform-box:fill-box;transform-origin:50% 100%;animation:sway 3.5s ease-in-out infinite}}@keyframes sway{{0%,100%{{transform:rotate(-4deg)}}50%{{transform:rotate(4deg)}}}}
.ring{{transform-box:fill-box;transform-origin:center;animation:ring 2.4s ease-out infinite}}@keyframes ring{{from{{transform:scale(.3);opacity:1}}to{{transform:scale(1.8);opacity:0}}}}
.ring2{{transform-box:fill-box;transform-origin:center;animation:ring 2.4s ease-out infinite}}
.blink{{animation:bl 1.8s ease-in-out infinite}}.blink2{{animation:bl 1.1s steps(1,end) infinite}}@keyframes bl{{50%{{opacity:.25}}}}
.arc{{animation:arc 1.6s ease-in-out infinite}}@keyframes arc{{0%,100%{{opacity:.15}}50%{{opacity:1}}}}
.hot{{animation:hot 2.5s ease-in-out infinite}}@keyframes hot{{0%,100%{{opacity:.15}}50%{{opacity:.75}}}}
.flow{{stroke-dasharray:6 12;animation:fl 1.4s linear infinite}}@keyframes fl{{to{{stroke-dashoffset:-36}}}}
.draw{{stroke-dasharray:260;animation:dr 4s ease-in-out infinite}}@keyframes dr{{0%{{stroke-dashoffset:260}}60%,100%{{stroke-dashoffset:0}}}}
.up{{transform-box:fill-box;transform-origin:50% 100%;animation:up 3.4s ease-in-out infinite}}@keyframes up{{0%,100%{{transform:scaleY(.82)}}50%{{transform:scaleY(1)}}}}
.pt{{animation:ptr linear infinite;opacity:0}}@keyframes ptr{{0%{{transform:translateY(0);opacity:0}}15%{{opacity:.8}}85%{{opacity:.5}}100%{{transform:translateY(var(--d));opacity:0}}}}
.sw{{animation:sw 9s linear infinite}}@keyframes sw{{from{{transform:translateX(-400px) skewX(-18deg)}}to{{transform:translateX(1800px) skewX(-18deg)}}}}
</style></defs>
<g clip-path="url(#clip)">
<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#grid)"/>
<ellipse cx="200" cy="300" rx="360" ry="260" fill="#0e7490" opacity=".18" filter="url(#soft)"/>
<ellipse cx="800" cy="330" rx="420" ry="260" fill="#6d28d9" opacity=".16" filter="url(#soft)"/>
<ellipse cx="1420" cy="300" rx="340" ry="260" fill="#059669" opacity=".13" filter="url(#soft)"/>
<g fill="none" stroke="{C1}" opacity=".12"><path d="M0 600L800 470L1600 600M-300 600L800 470L1900 600M200 600L800 470L1400 600"/><path d="M0 540H1600M0 575H1600"/></g>
<g class="pts">{pts}</g>
{"".join(parts)}
<rect class="sw" x="0" y="0" width="360" height="{H}" fill="url(#sw)"/>
</g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="28" fill="none" stroke="{C1}" stroke-opacity=".5" stroke-width="2"/>
<path d="M24 76V28Q24 24 28 24H84M1516 24H1572Q1576 24 1576 28V76M24 524V572Q24 576 28 576H84M1516 576H1572Q1576 576 1576 572V524" fill="none" stroke="#76f4ff" stroke-width="2" opacity=".55"/>
</svg>'''
OUT.write_text(svg, encoding="utf-8")
print(OUT.stat().st_size)
