"""Render the calm, animated toolkit panel: four lanes (Learn / Evaluate / Build / Deploy)."""
import pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "toolkit.svg"
W, H = 1600, 600
LANES = [
 ("LEARN", "models", "#5eead4", ["PyTorch", "TensorFlow", "scikit-learn", "Swin / ViT", "DETR"]),
 ("EVALUATE", "trust", "#93a3ff", ["Calibration", "Robustness", "Shortcut tests", "Bootstrap CIs", "Ablations"]),
 ("BUILD", "code", "#86efac", ["Python", "SQL", "Bash", "Git", "LaTeX"]),
 ("DEPLOY", "hardware", "#fda4af", ["Raspberry Pi", "ESP32", "Arduino", "FreeRTOS", "Edge inference"]),
]
XS = [430, 670, 910, 1150, 1390]
YS = [150, 270, 390, 510]
X0, X1 = 360, 1500
p = []
# vertical stack bus per column
for k, x in enumerate(XS):
    p.append(f'<line x1="{x}" y1="{YS[0]}" x2="{x}" y2="{YS[-1]}" stroke="#cbd5e1" stroke-opacity=".08" stroke-width="2"/>')
    p.append(f'<circle r="3.5" fill="#e2e8f0" opacity=".75"><animateMotion dur="9s" begin="-{k*1.9:.1f}s" repeatCount="indefinite" path="M{x} {YS[0]} V{YS[-1]}"/>'
             f'<animate attributeName="opacity" values="0;.8;.8;0" dur="9s" begin="-{k*1.9:.1f}s" repeatCount="indefinite"/></circle>')
for li, (name, sub, col, items) in enumerate(LANES):
    y = YS[li]
    p.append(f'<text x="60" y="{y+2}" class="ln" fill="{col}">{name}</text><text x="60" y="{y+30}" class="ls">{sub}</text>')
    p.append(f'<line x1="{X0}" y1="{y}" x2="{X1}" y2="{y}" stroke="{col}" stroke-opacity=".28" stroke-width="2"/>')
    p.append(f'<line x1="{X0}" y1="{y}" x2="{X1}" y2="{y}" stroke="{col}" stroke-opacity=".55" stroke-width="2" stroke-dasharray="2 14" class="fl"/>')
    # travelling signal
    p.append(f'<circle r="6" fill="{col}" filter="url(#g)"><animateMotion dur="12s" begin="-{li*3}s" repeatCount="indefinite" path="M{X0} {y} H{X1}"/></circle>')
    for k, (x, it) in enumerate(zip(XS, items)):
        d = round(li * .7 + k * .5, 2)
        p.append(f'<g><circle cx="{x}" cy="{y}" r="11" fill="none" stroke="{col}" stroke-width="2" class="pl" style="animation-delay:{d}s"/>'
                 f'<circle cx="{x}" cy="{y}" r="7" fill="#0b1220" stroke="{col}" stroke-width="2.5"/><circle cx="{x}" cy="{y}" r="3" fill="{col}"/>'
                 f'<text x="{x}" y="{y-26}" text-anchor="middle" class="it">{it}</text></g>')
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Toolkit in four lanes: learn (PyTorch, TensorFlow, scikit-learn, Swin/ViT, DETR), evaluate (calibration, robustness, shortcut tests, bootstrap CIs, ablations), build (Python, SQL, Bash, Git, LaTeX), deploy (Raspberry Pi, ESP32, Arduino, FreeRTOS, edge inference)">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1220"/><stop offset="1" stop-color="#101a30"/></linearGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#94a3b8" stroke-opacity=".05"/></pattern>
<filter id="g" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
<style>
.ln{{font:700 26px 'Courier New',monospace;letter-spacing:3px}}
.ls{{font:400 18px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#8aa0b8}}
.it{{font:500 22px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#dbe7f3}}
.hd{{font:600 18px 'Courier New',monospace;fill:#64748b;letter-spacing:4px}}
.fl{{animation:fl 3s linear infinite}}@keyframes fl{{to{{stroke-dashoffset:-32}}}}
.pl{{transform-box:fill-box;transform-origin:center;animation:pl 4.5s ease-out infinite}}
@keyframes pl{{0%{{transform:scale(.7);opacity:.9}}70%,100%{{transform:scale(1.9);opacity:0}}}}
</style></defs>
<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/><rect width="{W}" height="{H}" rx="18" fill="url(#grid)"/>
<ellipse cx="400" cy="200" rx="260" ry="160" fill="#14b8a6" opacity=".13" filter="url(#soft)"><animate attributeName="cx" values="400;700;400" dur="26s" repeatCount="indefinite"/></ellipse>
<ellipse cx="1200" cy="420" rx="300" ry="170" fill="#6366f1" opacity=".13" filter="url(#soft)"><animate attributeName="cx" values="1200;900;1200" dur="30s" repeatCount="indefinite"/></ellipse>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="#94a3b8" stroke-opacity=".25"/>
<text x="60" y="58" class="hd">TECHNICAL STACK</text>
{''.join(p)}
</svg>'''
OUT.write_text(svg, encoding="utf-8")
