"""Render an animated isometric-style 3D contribution skyline + stats (self-hosted SVG).

Data: GitHub GraphQL contributionsCollection (needs GH_TOKEN / GITHUB_TOKEN, or `gh` CLI locally).
Falls back to the cached assets/activity.json if the API call fails.
"""
import json, os, subprocess, sys, datetime, pathlib, urllib.request

LOGIN = "SAIFULLAH-SHARAFAT"
ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = ROOT / "assets" / "activity.json"
OUT = ROOT / "assets" / "activity.svg"
Q = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date contributionCount weekday}}}}}}"""

def token():
    t = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if t: return t
    return subprocess.check_output(["gh", "auth", "token"], text=True).strip()

def fetch():
    req = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query": Q, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"bearer {token()}", "Content-Type": "application/json", "User-Agent": "profile-activity"})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    cal = d["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return {"total": cal["totalContributions"],
            "weeks": [[(x["date"], x["contributionCount"]) for x in w["contributionDays"]] for w in cal["weeks"]]}

def stats(data):
    days = [c for w in data["weeks"] for c in w]
    counts = [c for _, c in days]
    longest = cur = 0
    for c in counts:
        cur = cur + 1 if c else 0
        longest = max(longest, cur)
    seq = counts[:]
    if seq and seq[-1] == 0: seq = seq[:-1]  # today not over yet
    cs = 0
    for c in reversed(seq):
        if c: cs += 1
        else: break
    return {"total": data["total"], "current": cs, "longest": longest,
            "best": max(counts), "active": sum(1 for c in counts if c)}

PAL = [("#16283d", "#1d3552", "#0f1d2e"),   # level 0
       ("#22d3ee", "#16a8c4", "#0e7490"),
       ("#38bdf8", "#2b8fd6", "#1d6aa6"),
       ("#818cf8", "#6366f1", "#4338ca"),
       ("#c084fc", "#a855f7", "#7e22ce")]

def render(data):
    st = stats(data)
    weeks = data["weeks"]
    mx = max(1, st["best"])
    CW, GAP, DX, DY, HMAX = 22, 5, 9, 7, 165
    X0, Y0 = 70, 470
    parts = []
    # bars: back rows (j high) first
    for j in range(6, -1, -1):
        for i, w in enumerate(weeks):
            if j >= len(w): continue
            date, c = w[j]
            lvl = 0 if c == 0 else min(4, 1 + int(3.999 * (c / mx) ** 0.6))
            h = 2 if c == 0 else 10 + HMAX * (c / mx) ** 0.7
            top_c, front_c, side_c = PAL[lvl]
            x = X0 + i * (CW + GAP) + j * DX
            y = Y0 - j * DY
            d = round(i * 0.035 + (6 - j) * 0.02, 3)
            glow = ' filter="url(#g)"' if lvl >= 3 else ""
            parts.append(
                f'<g class="b" style="animation-delay:{d}s"><title>{date}: {c}</title>'
                f'<polygon points="{x},{y} {x+CW},{y} {x+CW},{y-h:.1f} {x},{y-h:.1f}" fill="{front_c}"/>'
                f'<polygon points="{x+CW},{y} {x+CW+DX},{y-DY} {x+CW+DX},{y-DY-h:.1f} {x+CW},{y-h:.1f}" fill="{side_c}"/>'
                f'<polygon points="{x},{y-h:.1f} {x+CW},{y-h:.1f} {x+CW+DX},{y-DY-h:.1f} {x+DX},{y-DY-h:.1f}" fill="{top_c}"{glow}/></g>')
    # month labels
    months, last = [], None
    for i, w in enumerate(weeks):
        m = datetime.date.fromisoformat(w[0][0]).strftime("%b")
        if m != last and i < len(weeks) - 1:
            months.append(f'<text x="{X0 + i*(CW+GAP)}" y="{Y0+34}" class="m">{m.upper()}</text>')
        last = m
    def card(x, n, label, sub):
        return (f'<g transform="translate({x},0)"><rect y="28" width="355" height="110" rx="14" fill="#0a1426" fill-opacity=".85" stroke="#22d3ee" stroke-opacity=".35"/>'
                f'<text x="24" y="88" class="n">{n}</text><text x="24" y="114" class="l">{label}</text>'
                f'<text x="331" y="114" text-anchor="end" class="s">{sub}</text></g>')
    cards = (card(60, st["total"], "CONTRIBUTIONS", "last 12 months") +
             card(435, st["current"], "CURRENT STREAK", "days") +
             card(810, st["longest"], "LONGEST STREAK", "days") +
             card(1185, st["best"], "BEST DAY", f'{st["active"]} active days'))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="540" viewBox="0 0 1600 540" role="img" aria-label="3D GitHub contribution skyline: {st['total']} contributions in the last year, current streak {st['current']} days, longest streak {st['longest']} days">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#050b14"/><stop offset=".6" stop-color="#0a1426"/><stop offset="1" stop-color="#120a26"/></linearGradient>
<linearGradient id="ln" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22d3ee"/><stop offset="1" stop-color="#a78bfa"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22d3ee" stop-opacity="0"/><stop offset=".5" stop-color="#a78bfa" stop-opacity=".22"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></linearGradient>
<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#7c3aed" stop-opacity=".35"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#22d3ee" stroke-opacity=".06"/></pattern>
<filter id="g" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<style>
.n{{font:700 56px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#e6f7ff}}
.l{{font:600 14px 'Courier New',monospace;fill:#22d3ee;letter-spacing:3px}}
.s{{font:400 13px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#8aa0b8}}
.m{{font:600 12px 'Courier New',monospace;fill:#5f7691;letter-spacing:2px}}
.b{{transform-box:fill-box;transform-origin:50% 100%;animation:rise 1.4s cubic-bezier(.2,.9,.3,1) backwards, pulse 6s ease-in-out 1.6s infinite}}
@keyframes rise{{from{{transform:scaleY(0);opacity:0}}to{{transform:scaleY(1);opacity:1}}}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.78}}}}
.scan{{animation:scan 7s linear infinite}}
@keyframes scan{{from{{transform:translateX(-300px)}}to{{transform:translateX(1700px)}}}}
.float{{animation:fl 5s ease-in-out infinite}}@keyframes fl{{50%{{transform:translateY(-10px)}}}}
</style>
</defs>
<rect width="1600" height="540" rx="18" fill="url(#bg)"/><rect width="1600" height="540" rx="18" fill="url(#grid)"/>
<ellipse cx="800" cy="430" rx="720" ry="120" fill="url(#halo)"/>
<rect x=".5" y=".5" width="1599" height="539" rx="18" fill="none" stroke="#22d3ee" stroke-opacity=".35"/>
{cards}
<g>{''.join(parts)}</g>
<rect class="scan" x="0" y="170" width="300" height="320" fill="url(#beam)" style="mix-blend-mode:screen"/>
{''.join(months)}
<text x="1540" y="168" text-anchor="end" class="m">CONTRIBUTION SKYLINE · LIVE FROM GITHUB</text>
<g class="float"><circle cx="1500" cy="200" r="3" fill="#22d3ee" opacity=".8"/><circle cx="120" cy="190" r="2.5" fill="#a78bfa" opacity=".8"/><circle cx="1380" cy="260" r="2" fill="#c084fc" opacity=".7"/></g>
</svg>'''
    return svg

def main():
    try:
        data = fetch()
        CACHE.write_text(json.dumps(data) + "\n", encoding="utf-8")
        print("fetched", data["total"])
    except Exception as e:
        print("fetch failed, using cache:", repr(e), file=sys.stderr)
        data = json.loads(CACHE.read_text(encoding="utf-8"))
    OUT.write_text(render(data), encoding="utf-8")
    print(stats(data))

if __name__ == "__main__":
    main()
