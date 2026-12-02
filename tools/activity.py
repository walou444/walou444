"""Build assets/activity.svg from the real GitHub contribution calendar.

    GITHUB_TOKEN=... python tools/activity.py [login]

Run daily by .github/workflows/activity.yml. Stdlib only. If the API call fails
the script exits non-zero and the previous SVG is kept, so no value is ever made up.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.request

from da import BLUE, BLUE_LIGHT, CREAM, DIM, LINE, MUTED, PANEL, svg, text, write

QUERY = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}}}"""

LEVELS = {
    "NONE": "#1A1F2A",
    "FIRST_QUARTILE": "#1D2B63",
    "SECOND_QUARTILE": "#2440B8",
    "THIRD_QUARTILE": BLUE,
    "FOURTH_QUARTILE": BLUE_LIGHT,
}


def fetch(login: str, token: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-activity-svg"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if "errors" in payload:
        raise SystemExit(f"GraphQL error: {payload['errors']}")
    return payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def streaks(days: list[dict]) -> tuple[int, int]:
    counts = [d["contributionCount"] for d in days]
    best = run = 0
    for c in counts:
        run = run + 1 if c else 0
        best = max(best, run)
    current = 0
    tail = counts[:-1] if counts and counts[-1] == 0 else counts  # today may not be over yet
    for c in reversed(tail):
        if not c:
            break
        current += 1
    return current, best


def build(cal: dict, today: dt.date) -> str:
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    current, best = streaks(days)
    active = sum(1 for d in days if d["contributionCount"])
    total = cal["totalContributions"]

    w, h = 1400, 408
    step = (w - 80) / len(weeks)
    cell = round(step - 5, 2)
    gy = 200
    parts = [
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="20" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>',
        text(40, 58, "CONTRIBUTIONS", 17, 700, BLUE_LIGHT, spacing=4),
        text(w - 40, 58, f"Last 12 months · updated {today:%d %b %Y}", 17, 500, DIM, anchor="end"),
    ]
    for i, (value, caption) in enumerate([
        (f"{total:,}".replace(",", " "), "contributions"),
        (f"{active}", "active days"),
        (f"{best} day{'s' if best != 1 else ''}", "best streak"),
    ]):
        x = 40 + i * 330
        parts.append(text(x, 128, value, 54, 800, CREAM, spacing=-1))
        parts.append(text(x + 2, 160, caption, 18, 500, MUTED))
    # legend
    lx = w - 40 - 5 * 26 - 52
    parts.append(text(lx - 12, 160, "Less", 15, 500, DIM, anchor="end"))
    for i, color in enumerate(LEVELS.values()):
        parts.append(f'<rect x="{lx + i * 26}" y="146" width="18" height="18" rx="5" fill="{color}"/>')
    parts.append(text(lx + 5 * 26 + 4, 160, "More", 15, 500, DIM))
    # grid
    for wi, week in enumerate(weeks):
        for d in week["contributionDays"]:
            row = dt.date.fromisoformat(d["date"]).isoweekday() % 7  # Sunday first, like GitHub
            x = round(40 + wi * step, 2)
            y = gy + row * 26
            parts.append(
                f'<rect class="c" style="animation-delay:{wi * 18}ms" x="{x}" y="{y}" width="{cell}" '
                f'height="21" rx="5" fill="{LEVELS.get(d["contributionLevel"], LEVELS["NONE"])}">'
                f'<title>{d["date"]}: {d["contributionCount"]}</title></rect>'
            )
    css = (".c{animation:in .5s ease-out backwards}"
           "@keyframes in{from{opacity:0;transform:translateY(6px)}}")
    desc = (f"{total} contributions in the last 12 months over {active} active days, "
            f"best streak {best} days, shown as a blue heatmap.")
    return svg(w, h, "GitHub contribution activity", desc, "\n".join(parts), css)


if __name__ == "__main__":
    login = sys.argv[1] if len(sys.argv) > 1 else "walou444"
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        raise SystemExit("GITHUB_TOKEN is required")
    write("activity.svg", build(fetch(login, token), dt.date.today()))
