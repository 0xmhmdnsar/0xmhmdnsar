"""Shared profile info, colors and helpers for the asset builders.

Edit PROFILE here and re-run the build_*.py scripts to regenerate
every SVG in assets/ with your info.
"""
import html
import os

PROFILE = {
    "name": "Mohamed Nassar",
    "username": "0xmhmdnsar",
    "role": "Cybersecurity Student · Aspiring Penetration Tester",
    "tagline": "Network Security · Data Analysis · Building AcademyOS",
    "linkedin": "https://www.linkedin.com/in/0xmhmdnssar",
    "github": "https://github.com/0xmhmdnsar",
    "email": "0xmohamednassar@gmail.com",
    "portfolio": "https://mhmdnsar.ethiodeploy.app/",
}

# Palette — dark navy with terminal green / cyan / purple accents
BG = "#050D1A"
PANEL = "#0A1628"
PANEL2 = "#0D1E36"
CY = "#00E5FF"
GR = "#00FF9C"
PU = "#8B5CF6"
TX = "#E6F1FF"
MU = "#8B9BB4"

ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")


def esc(text):
    return html.escape(str(text))


def save(name, svg):
    os.makedirs(ASSETS, exist_ok=True)
    path = os.path.join(ASSETS, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print("wrote", os.path.relpath(path))


def heading(name, text, sub=""):
    save(name, f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="70" viewBox="0 0 900 70">
<rect width="900" height="70" rx="14" fill="{BG}"/>
<rect x="0" y="0" width="6" height="70" rx="3" fill="{GR}"/>
<text x="34" y="38" font-family="Segoe UI,Arial,sans-serif" font-size="28" font-weight="800" fill="{TX}">{esc(text)}</text>
<text x="34" y="58" font-family="Consolas,monospace" font-size="13" fill="{MU}">{esc(sub)}</text>
<circle cx="852" cy="35" r="7" fill="{GR}"><animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle>
</svg>''')
