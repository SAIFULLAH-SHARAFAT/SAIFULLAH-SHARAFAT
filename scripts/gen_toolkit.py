"""Render the animated 3D toolkit panel (static content) to assets/toolkit.svg."""
import pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "toolkit.svg"
AREAS = [
 ("MACHINE LEARNING", ("#22d3ee", "#16a8c4", "#0e7490"), ["PyTorch", "TensorFlow", "scikit-learn", "Swin / ViT", "DETR detectors", "Self-supervised"]),
 ("TRUSTWORTHY AI", ("#818cf8", "#6366f1", "#4338ca"), ["Calibration", "Robustness", "Shortcut analysis", "Bootstrap eval", "Ablations", "Partial labels"]),
 ("PROGRAMMING", ("#38bdf8", "#2b8fd6", "#1d6aa6"), ["Python", "SQL", "Bash", "Git / GitHub", "Linux", "LaTeX"]),
 ("EMBEDDED &amp; EDGE", ("#c084fc", "#a855f7", "#7e22ce"), ["Raspberry Pi", "ESP32", "Arduino", "FreeRTOS", "UART / I2C / SPI", "Edge inference"]),
]
W, CW, H, DX, DY = 1600, 280, 36, 14, 10
parts = []
for a, (title, (top, front, side), skills) in enumerate(AREAS):
    cx = 60 + a * 375
    # header cube icon + title
    parts.append(f'<g transform="translate({cx},50)"><polygon points="0,14 16,6 32,14 16,22" fill="{top}"/><polygon points="0,14 16,22 16,40 0,32" fill="{front}"/><polygon points="16,22 32,14 32,32 16,40" fill="{side}"/>'
                 f'<text x="46" y="31" class="t">{title}</text></g>')
    for k, s in enumerate(skills):
        x, y = cx, 112 + k * 56
        d = round(a * 0.4 + k * 0.25, 2)
        parts.append(
            f'<g class="c" style="animation-delay:{d}s"><g class="r" style="animation-delay:{round(a*.08+k*.1,2)}s">'
            f'<polygon points="{x},{y} {x+CW},{y} {x+CW},{y+H} {x},{y+H}" fill="#0c1a2e" stroke="{front}" stroke-opacity=".7"/>'
            f'<rect x="{x}" y="{y}" width="6" height="{H}" fill="{front}"/>'
            f'<polygon points="{x+CW},{y} {x+CW+DX},{y-DY} {x+CW+DX},{y+H-DY} {x+CW},{y+H}" fill="{side}"/>'
            f'<polygon points="{x},{y} {x+DX},{y-DY} {x+CW+DX},{y-DY} {x+CW},{y}" fill="{top}"/>'
            f'<text x="{x+22}" y="{y+23}" class="s">{s}</text></g></g>')
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="480" viewBox="0 0 {W} 480" role="img" aria-label="3D toolkit: machine learning, trustworthy AI, programming, embedded and edge">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#050b14"/><stop offset=".6" stop-color="#0a1426"/><stop offset="1" stop-color="#120a26"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22d3ee" stop-opacity="0"/><stop offset=".5" stop-color="#a78bfa" stop-opacity=".18"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#22d3ee" stroke-opacity=".06"/></pattern>
<style>
.t{{font:600 15px 'Courier New',monospace;fill:#e6f7ff;letter-spacing:3px}}
.s{{font:600 16px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#e6f7ff}}
.c{{animation:fl 5s ease-in-out infinite}}
@keyframes fl{{50%{{transform:translateY(-6px)}}}}
.r{{animation:in 1s cubic-bezier(.2,.9,.3,1) backwards}}
@keyframes in{{from{{transform:translateY(30px);opacity:0}}to{{transform:none;opacity:1}}}}
.scan{{animation:sc 8s linear infinite}}@keyframes sc{{from{{transform:translateX(-300px)}}to{{transform:translateX(1700px)}}}}
</style>
</defs>
<rect width="{W}" height="480" rx="18" fill="url(#bg)"/><rect width="{W}" height="480" rx="18" fill="url(#grid)"/>
<rect x=".5" y=".5" width="{W-1}" height="479" rx="18" fill="none" stroke="#22d3ee" stroke-opacity=".35"/>
{''.join(parts)}
<rect class="scan" x="0" y="20" width="300" height="440" fill="url(#beam)"/>
</svg>'''
OUT.write_text(svg, encoding="utf-8")
