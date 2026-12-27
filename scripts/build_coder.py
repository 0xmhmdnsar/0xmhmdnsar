"""Build assets/coder.svg — 'engineer at work' illustration (original artwork)."""
from common import BG, CY, GR, MU, PANEL, PU, TX, esc, save

CODE = [
    ("$ nmap -sV target.lab", GR),
    ("22/tcp  open  ssh", MU),
    ("80/tcp  open  http", MU),
    ("443/tcp open  https", MU),
    ("", MU),
    ("$ python3 recon.py --target target.lab", CY),
    ("[+] attack surface mapped", GR),
    ("[+] findings documented → report.md", GR),
]


def coder():
    rows = ""
    for i, (line, col) in enumerate(CODE):
        rows += (f'<text x="120" y="{118 + i * 30}" font-family="Consolas,monospace" '
                 f'font-size="16.5" fill="{col}">{esc(line)}</text>')
    stars = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{TX}" opacity=".7"/>'
        for x, y, r in [(70, 60, 2), (180, 40, 1.6), (760, 52, 2), (830, 110, 1.6),
                        (690, 36, 1.4), (40, 150, 1.5), (855, 200, 1.8)])
    save("coder.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="420" viewBox="0 0 900 420">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#04101F"/><stop offset="1" stop-color="#0B1030"/></linearGradient></defs>
<rect width="900" height="420" rx="20" fill="url(#sky)"/>
{stars}
<circle cx="812" cy="66" r="26" fill="#F5E9B8"/><circle cx="800" cy="58" r="22" fill="#071A30"/>
<!-- monitor -->
<rect x="90" y="60" width="560" height="300" rx="16" fill="{PANEL}" stroke="{CY}" stroke-opacity=".5" stroke-width="2"/>
<rect x="90" y="60" width="560" height="38" rx="16" fill="#0D1E36"/>
<circle cx="118" cy="79" r="7" fill="#FF5F57"/><circle cx="144" cy="79" r="7" fill="#FEBC2E"/><circle cx="170" cy="79" r="7" fill="#28C840"/>
<text x="370" y="85" text-anchor="middle" font-family="Consolas,monospace" font-size="14" fill="{MU}">kali@lab: ~/pentest</text>
{rows}
<rect x="120" y="338" width="11" height="18" fill="{GR}"><animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></rect>
<path d="M340 360 h60 l10 34 h-80 z" fill="#0D1E36"/>
<!-- shield badge -->
<g fill="none" stroke="{GR}" stroke-width="4" stroke-linejoin="round">
<path d="M745 170 l48 17 v42 c0 45 -21 71 -48 89 c-27 -18 -48 -44 -48 -89 v-42 z"/>
<path d="M720 242 l18 18 l34 -38"/></g>
<text x="745" y="352" text-anchor="middle" font-family="Consolas,monospace" font-size="14" fill="{MU}">secure by learning</text>
<!-- desk -->
<rect x="40" y="394" width="820" height="8" rx="4" fill="{PU}" opacity=".65"/>
</svg>''')


if __name__ == "__main__":
    coder()
