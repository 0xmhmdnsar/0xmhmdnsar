"""Profile info and the calm design system shared by every asset.

One palette, one accent, generous whitespace. Edit PROFILE and
re-run the build_*.py scripts to regenerate assets/.
"""
import html
import os

PROFILE = {
    "name": "Mohamed Nassar",
    "username": "0xmhmdnsar",
    "role": "Cybersecurity Student · Aspiring Penetration Tester",
    "location": "Egypt",
    "linkedin": "https://www.linkedin.com/in/0xmhmdnssar",
    "email": "0xmohamednassar@gmail.com",
    "portfolio": "https://mhmdnsar.ethiodeploy.app/",
}

# Calm palette: deep ink, soft white, slate, a single emerald accent
INK = "#070B12"
PANEL = "#0C1320"
LINE = "#1C2A3F"
WHITE = "#F2F5FA"
SLATE = "#94A3B8"
ACCENT = "#34D399"

ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
FONT = "Segoe UI, Inter, Helvetica, Arial, sans-serif"
MONO = "Consolas, 'SF Mono', monospace"


def esc(text):
    return html.escape(str(text))


def save(name, svg):
    os.makedirs(ASSETS, exist_ok=True)
    with open(os.path.join(ASSETS, name), "w", encoding="utf-8") as f:
        f.write(svg)
    print("wrote assets/" + name)
