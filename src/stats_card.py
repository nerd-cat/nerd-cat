#!/usr/bin/env python3
import os
import sys
import json
from api import CACHE_DIR, get_stats

BG_COLOR = "#151b23"
TEXT_COLOR = "#c9d1d9"
TITLE_COLOR = "#e6edf3"
ICON_COLOR = "#c9d1d9"

ICONS = {
    "star": "M8 .25a.75.75 0 01.673.418l1.882 3.815 4.21.612a.75.75 0 01.416 1.279l-3.046 2.97.719 4.192a.75.75 0 01-1.088.791L8 12.347l-3.766 1.98a.75.75 0 01-1.088-.79l.72-4.194L.818 6.374a.75.75 0 01.416-1.28l4.21-.611L7.327.668A.75.75 0 018 .25z",
    "commit": "M11.93 8.5a4.002 4.002 0 01-7.86 0H.75a.75.75 0 010-1.5h3.32a4.002 4.002 0 017.86 0h3.32a.75.75 0 010 1.5zM8 5a3 3 0 100 6 3 3 0 000-6z",
    "issue": "M8 9.5a1.5 1.5 0 100-3 1.5 1.5 0 000 3zM8 0a8 8 0 100 16A8 8 0 008 0zM1.5 8a6.5 6.5 0 1113 0 6.5 6.5 0 01-13 0z",
    "pr": "M1.5 3.25a2.25 2.25 0 113 2.122v5.256a2.251 2.251 0 11-1.5 0V5.372A2.25 2.25 0 011.5 3.25zm5.677-.177L9.573.677A.25.25 0 0110 .854V2.5h1A2.5 2.5 0 0113.5 5v5.628a2.251 2.251 0 11-1.5 0V5a1 1 0 00-1-1h-1v1.646a.25.25 0 01-.427.177L7.177 3.427a.25.25 0 010-.354zM3.75 2.5a.75.75 0 100 1.5.75.75 0 000-1.5zm0 9.5a.75.75 0 100 1.5.75.75 0 000-1.5zm8.25.75a.75.75 0 101.5 0 .75.75 0 00-1.5 0z",
    "repo": "M1.75 0A1.75 1.75 0 000 1.75v12.5C0 15.216.784 16 1.75 16h8.5A1.75 1.75 0 0012 14.25v-.5h1.25a1.75 1.75 0 001.75-1.75v-8.5A1.75 1.75 0 0013.25 1.75H12v-.5A1.75 1.75 0 0010.25 0h-8.5zM1.5 1.75a.25.25 0 01.25-.25h8.5a.25.25 0 01.25.25v12.5a.25.25 0 01-.25.25h-8.5a.25.25 0 01-.25-.25V1.75zm11 1.5h.75a.25.25 0 01.25.25v8.5a.25.25 0 01-.25.25H12v-9z",
    "people": "M2 5.5a3.5 3.5 0 1 1 5.898 2.549 5.508 5.508 0 0 1 3.034 4.084.75.75 0 1 1-1.482.235 4 4 0 0 0-7.9 0 .75.75 0 0 1-1.482-.236A5.507 5.507 0 0 1 3.102 8.05 3.493 3.493 0 0 1 2 5.5ZM11 4a3.001 3.001 0 0 1 2.22 5.018 5.01 5.01 0 0 1 2.56 3.012.749.749 0 0 1-.885.954.752.752 0 0 1-.549-.514 3.507 3.507 0 0 0-2.522-2.372.75.75 0 0 1-.574-.73v-.352a.75.75 0 0 1 .416-.672A1.5 1.5 0 0 0 11 5.5.75.75 0 0 1 11 4Zm-5.5-.5a2 2 0 1 0-.001 3.999A2 2 0 0 0 5.5 3.5Z",
    "chart": "M1.5 1.75V13.5h13.75a.75.75 0 010 1.5H.75a.75.75 0 01-.75-.75V1.75a.75.75 0 011.5 0zm14.28 2.53l-5.25 5.25a.75.75 0 01-1.06 0L7 7.06 4.28 9.78a.75.75 0 01-1.06-1.06l3.25-3.25a.75.75 0 011.06 0L10 7.94l4.72-4.72a.75.75 0 111.06 1.06z",
}


def render_stats_card(stats):
    rows = [
        ("star", "Total Stars", stats["stars"]),
        ("commit", "Total Commits", stats["total_commits"]),
        ("pr", "Total PRs", stats["prs"]),
        ("issue", "Total Issues", stats["issues"]),
        ("repo", "Total Repos", stats["repos"]),
        ("people", "Followers", stats["followers"]),
    ]
    row_h = 25
    width = 420
    first_row_y = 70
    height = first_row_y - 14 + row_h * len(rows) + 12

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        "<style>",
        f'  .header {{ font: 600 18px "Segoe UI", Ubuntu, sans-serif; fill: {TITLE_COLOR}; animation: fadeIn 0.8s ease-in-out forwards; }}',
        f'  .stat {{ font: 600 15px "Segoe UI", Ubuntu, sans-serif; fill: {TEXT_COLOR}; }}',
        f"  .stagger {{ opacity: 0; animation: fadeIn 0.3s ease-in-out forwards; }}",
        f"  @keyframes fadeIn {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}",
        "</style>",
        f'<rect x="0.5" y="0.5" width="{width-1}" height="{height-1}" rx="4.5" fill="{BG_COLOR}" stroke="#30363d" stroke-width="1"/>',
        f'<g transform="translate(25, 20)">',
        f'  <path d="{ICONS["chart"]}" fill="{TITLE_COLOR}" transform="scale(1)"/>',
        f'  <text x="24" y="14" class="header">GitHub Stats</text>',
        f"</g>",
    ]

    y = 70
    for i, (icon, label, value) in enumerate(rows):
        delay = (i + 3) * 150
        svg.append(
            f'<g class="stagger" style="animation-delay: {delay}ms" transform="translate(25, {y-14})">'
        )
        svg.append(
            f'  <path d="{ICONS[icon]}" fill="{ICON_COLOR}" transform="scale(1)"/>'
        )
        svg.append(
            f'  <text x="24" y="12" class="stat">{label}:</text>'
            f'  <text x="370" y="12" class="stat" font-weight="600" text-anchor="end">{value:,}</text>'
        )
        svg.append("</g>")
        y += row_h

    svg.append("</svg>")
    return "\n".join(svg)


def main():
    username = os.environ.get("GITHUB_REPOSITORY_OWNER") or sys.argv[1]
    token = os.environ["GITHUB_TOKEN"]

    stats, changed = get_stats(username, token)
    if not changed:
        print(f"Stats unchanged for {username}")
        return

    out_path = os.path.join(CACHE_DIR, "stats.svg")
    with open(out_path, "w") as f:
        f.write(render_stats_card(stats))

    print(f"Wrote {out_path} for {username}")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
