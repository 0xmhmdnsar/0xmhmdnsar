"""Build the three selected-work cards in assets/card-*.svg."""
from common import ACCENT, FONT, LINE, MONO, PANEL, SLATE, WHITE, esc, save

CARDS = [
    ("card-auto-recon.svg", "Auto-Recon",
     "Reconnaissance automation", "for security testing", "Python · Bash"),
    ("card-cryptography.svg", "Cryptography",
     "Cryptography concepts", "and implementations", "Security · Fundamentals"),
    ("card-portfolio.svg", "Portfolio",
     "Projects, background", "and contact", "mhmdnsar.ethiodeploy.app"),
]


def card(filename, title, line1, line2, tag):
    save(filename, f'''<svg xmlns="http://www.w3.org/2000/svg" width="290" height="180" viewBox="0 0 290 180">
<rect width="290" height="180" rx="18" fill="{PANEL}" stroke="{LINE}"/>
<circle cx="34" cy="34" r="4.5" fill="#FF5F57"/><circle cx="52" cy="34" r="4.5" fill="#FEBC2E"/><circle cx="70" cy="34" r="4.5" fill="#28C840"/>
<text x="28" y="76" font-family="{FONT}" font-size="25" font-weight="800" fill="{WHITE}">{esc(title)}</text>
<text x="28" y="106" font-family="{FONT}" font-size="14.5" fill="{SLATE}">{esc(line1)}</text>
<text x="28" y="128" font-family="{FONT}" font-size="14.5" fill="{SLATE}">{esc(line2)}</text>
<text x="28" y="158" font-family="{MONO}" font-size="12" letter-spacing="1" fill="{ACCENT}">{esc(tag.upper())}</text>
</svg>''')


if __name__ == "__main__":
    for args in CARDS:
        card(*args)
