"""Generate assets/stats.svg from the GitHub API.

Runs daily in GitHub Actions (see .github/workflows/update-profile.yml).
Uses GITHUB_TOKEN when available; works unauthenticated for public data.
If the API is unreachable, the existing stats.svg is kept untouched.
"""
import json
import os
import urllib.request
from collections import Counter

from common import CY, GR, MU, PANEL, PROFILE, PU, TX, esc, save

USER = PROFILE["username"]


def api(path):
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": f"{USER}-profile-readme"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def fetch():
    user = api(f"/users/{USER}")
    repos = api(f"/users/{USER}/repos?per_page=100&type=owner")
    own = [r for r in repos if not r.get("fork")]
    langs = Counter(r["language"] for r in own if r.get("language"))
    return {
        "repos": user.get("public_repos", 0),
        "followers": user.get("followers", 0),
        "following": user.get("following", 0),
        "stars": sum(r.get("stargazers_count", 0) for r in own),
        "forks": sum(r.get("forks_count", 0) for r in own),
        "langs": langs.most_common(5),
    }


def render(s):
    tiles = [("Public repos", s["repos"], GR), ("Total stars", s["stars"], CY),
             ("Followers", s["followers"], PU), ("Following", s["following"], CY),
             ("Forks", s["forks"], GR)]
    cells = ""
    for i, (label, value, col) in enumerate(tiles):
        x = 24 + i * 172
        cells += (f'<rect x="{x}" y="66" width="156" height="86" rx="14" fill="{BG_TILE}" '
                  f'stroke="{col}" stroke-opacity=".5"/>'
                  f'<text x="{x + 78}" y="112" text-anchor="middle" font-family="Segoe UI,Arial" '
                  f'font-size="34" font-weight="900" fill="{col}">{value}</text>'
                  f'<text x="{x + 78}" y="138" text-anchor="middle" font-family="Segoe UI,Arial" '
                  f'font-size="13.5" fill="{MU}">{esc(label)}</text>')
    total = sum(n for _, n in s["langs"]) or 1
    bars, y = "", 196
    colors = [GR, CY, PU, "#FFB454", "#FF6B9D"]
    for i, (lang, n) in enumerate(s["langs"]):
        w = max(30, int(560 * n / total))
        bars += (f'<text x="24" y="{y + 15}" font-family="Segoe UI,Arial" font-size="14.5" '
                 f'font-weight="700" fill="{TX}">{esc(lang)}</text>'
                 f'<rect x="180" y="{y}" width="{w}" height="17" rx="8" fill="{colors[i % len(colors)]}"/>'
                 f'<text x="{192 + w}" y="{y + 14}" font-family="Consolas,monospace" font-size="13" '
                 f'fill="{MU}">{n} repo{"s" if n != 1 else ""}</text>')
        y += 32
    if not s["langs"]:
        bars = (f'<text x="24" y="212" font-family="Segoe UI,Arial" font-size="15" fill="{MU}">'
                f'Languages appear here as public repos are published.</text>')
        y = 228
    height = y + 18
    save("stats.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" viewBox="0 0 900 {height}">
<rect width="900" height="{height}" rx="18" fill="{PANEL}" stroke="{CY}" stroke-opacity=".35"/>
<text x="24" y="42" font-family="Consolas,monospace" font-size="17" fill="{GR}">$ gh stats --user {esc(USER)}</text>
{cells}
<text x="24" y="182" font-family="Segoe UI,Arial" font-size="15" font-weight="800" fill="{TX}">Top languages</text>
{bars}
</svg>''')


BG_TILE = "#050D1A"

if __name__ == "__main__":
    try:
        render(fetch())
    except Exception as e:  # keep the previous stats.svg on any API failure
        print(f"stats: keeping existing file ({e})")
