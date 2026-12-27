"""Generate assets/contribution.svg — contribution grid with a scanner sweep.

Reads the public contribution calendar for PROFILE["username"] and renders
it in the profile palette. Runs daily in GitHub Actions. If the calendar
cannot be fetched/parsed, the existing file is kept untouched.
"""
import re
import urllib.request

from common import CY, GR, MU, PANEL, PROFILE, TX, esc, save

USER = PROFILE["username"]
LEVELS = ["#12233C", "#0E4D33", "#0E7A4D", "#00C853", "#00FF9C"]


def fetch_levels():
    req = urllib.request.Request(
        f"https://github.com/users/{USER}/contributions",
        headers={"User-Agent": f"{USER}-profile-readme"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        page = resp.read().decode("utf-8", "ignore")
    days = re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"', page)
    if not days:  # attribute order can flip
        days = [(d, l) for l, d in
                re.findall(r'data-level="(\d)"[^>]*data-date="(\d{4}-\d{2}-\d{2})"', page)]
    if len(days) < 300:
        raise ValueError(f"only {len(days)} contribution days parsed")
    return [(d, int(l)) for d, l in sorted(days)]


def render(days):
    cell, gap, x0, y0 = 13, 3, 34, 66
    weeks = (len(days) + 6) // 7
    width = max(900, x0 * 2 + weeks * (cell + gap))
    rects = ""
    for i, (_date, level) in enumerate(days):
        x = x0 + (i // 7) * (cell + gap)
        y = y0 + (i % 7) * (cell + gap)
        rects += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{LEVELS[min(level, 4)]}"/>'
    active = sum(1 for _, l in days if l > 0)
    save("contribution.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="216" viewBox="0 0 {width} 216">
<rect width="{width}" height="216" rx="18" fill="{PANEL}" stroke="{CY}" stroke-opacity=".35"/>
<text x="34" y="42" font-family="Consolas,monospace" font-size="17" fill="{GR}">$ contributions --user {esc(USER)}</text>
<text x="{width - 34}" y="42" text-anchor="end" font-family="Segoe UI,Arial" font-size="14.5" fill="{MU}">{active} active days in the last year</text>
{rects}
<rect x="{x0}" y="{y0 - 6}" width="3" height="{7 * (cell + gap) + 6}" fill="{CY}" opacity=".85">
<animate attributeName="x" values="{x0};{width - x0};{x0}" dur="9s" repeatCount="indefinite"/></rect>
<text x="34" y="202" font-family="Segoe UI,Arial" font-size="13" fill="{MU}">Less</text>
{''.join(f'<rect x="{76 + i * 19}" y="190" width="13" height="13" rx="3" fill="{c}"/>' for i, c in enumerate(LEVELS))}
<text x="178" y="202" font-family="Segoe UI,Arial" font-size="13" fill="{MU}">More</text>
<text x="{width - 34}" y="202" text-anchor="end" font-family="Segoe UI,Arial" font-size="13" fill="{TX}">consistency &gt; intensity</text>
</svg>''')


if __name__ == "__main__":
    try:
        render(fetch_levels())
    except Exception as e:  # keep the previous contribution.svg on failure
        print(f"contribution: keeping existing file ({e})")
