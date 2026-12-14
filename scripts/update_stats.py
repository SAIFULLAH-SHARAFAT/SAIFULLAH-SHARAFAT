"""Fetch Google Scholar metrics and regenerate the README banner + badge.

Keeps the last known values (assets/stats.json) if Scholar blocks or fails,
so the banner never breaks.
"""
import json, sys, datetime, pathlib

SCHOLAR_ID = "Y1GviSYAAAAJ"
ROOT = pathlib.Path(__file__).resolve().parent.parent
STATS = ROOT / "assets" / "stats.json"
TEMPLATE = ROOT / "assets" / "telemetry.template.svg"
OUT = ROOT / "assets" / "telemetry.svg"
BADGE = ROOT / "assets" / "scholar-badge.json"

def load():
    return json.loads(STATS.read_text(encoding="utf-8"))

def fetch():
    from scholarly import scholarly
    a = scholarly.search_author_id(SCHOLAR_ID)
    a = scholarly.fill(a, sections=["indices"])
    return {"citations": int(a["citedby"]), "h_index": int(a["hindex"]), "i10_index": int(a["i10index"])}

def main():
    stats = load()
    try:
        new = fetch()
        stats.update(new)
        stats["updated"] = datetime.date.today().strftime("%b %Y")
        print("fetched:", new)
    except Exception as e:  # blocked / network / parse
        print("fetch failed, keeping last values:", repr(e), file=sys.stderr)
    STATS.write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    svg = (TEMPLATE.read_text(encoding="utf-8")
           .replace("{{CITATIONS}}", str(stats["citations"]))
           .replace("{{H_INDEX}}", str(stats["h_index"]))
           .replace("{{I10_INDEX}}", str(stats["i10_index"]))
           .replace("{{UPDATED}}", stats["updated"]))
    OUT.write_text(svg, encoding="utf-8")
    BADGE.write_text(json.dumps({"schemaVersion": 1, "label": "Google Scholar",
        "message": f"{stats['citations']} citations", "color": "0D1117",
        "namedLogo": "googlescholar", "labelColor": "0D1117"}) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
