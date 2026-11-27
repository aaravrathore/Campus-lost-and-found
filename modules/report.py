"""Report generation (Siddhi Soni) - simple summary of the records."""
from collections import Counter
from datetime import datetime

from modules.storage import load_records
from modules.matching import find_matches


def build_report():
    """Return a dictionary with summary numbers."""
    lost, found = load_records("lost"), load_records("found")
    return {
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "lost_total": len(lost),
        "found_total": len(found),
        "lost_open": sum(r["status"] != "Claimed" for r in lost),
        "found_open": sum(r["status"] != "Claimed" for r in found),
        "claimed": sum(r["status"] == "Claimed" for r in lost + found),
        "by_category": Counter(r["category"] for r in lost + found).most_common(),
        "top_locations": Counter(r["location"] for r in lost).most_common(3),
        "possible_matches": len(find_matches()),
    }


def report_text(rep=None):
    """Plain-text version of the report (used by the console app)."""
    rep = rep or build_report()
    lines = [
        "=== CAMPUS LOST & FOUND REPORT ===",
        f"Generated: {rep['generated']}",
        f"Lost items : {rep['lost_total']} ({rep['lost_open']} open)",
        f"Found items: {rep['found_total']} ({rep['found_open']} open)",
        f"Claimed    : {rep['claimed']}",
        f"Possible matches flagged: {rep['possible_matches']}",
        "Items by category:",
    ]
    lines += [f"  - {c}: {n}" for c, n in rep["by_category"]] or ["  (none)"]
    lines.append("Most common places items are lost:")
    lines += [f"  - {loc}: {n}" for loc, n in rep["top_locations"]] or ["  (none)"]
    return "\n".join(lines)
