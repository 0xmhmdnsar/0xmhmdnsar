"""Build assets/banner.svg — calm, professional, unmistakably cyber.

Deep ink background, faint grid, one terminal-green accent, and a
small terminal window. Nothing else.
"""
from common import ACCENT, FONT, INK, LINE, MONO, PANEL, PROFILE, SLATE, WHITE, esc, save


def banner():
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="300"/>' for x in range(0, 901, 45))
    grid += "".join(f'<line x1="0" y1="{y}" x2="900" y2="{y}"/>' for y in range(0, 301, 45))
    term = [
        ("$ whoami", ACCENT),
        ("mohamed_nassar", WHITE),
        ("$ ./recon --target lab", ACCENT),
        ("[+] surface mapped", SLATE),
        ("[+] findings documented", SLATE),
    ]
    rows = "".join(
        f'<text x="612" y="{128 + i * 24}" font-family="{MONO}" font-size="13.5" fill="{c}">{esc(t)}</text>'
        for i, (t, c) in enumerate(term))
    save("banner.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="300" viewBox="0 0 900 300">
<rect width="900" height="300" rx="20" fill="{INK}"/>
<g stroke="{LINE}" stroke-opacity=".45">{grid}</g>
<rect x="0" y="0" width="900" height="300" rx="20" fill="none" stroke="{LINE}"/>
<text x="60" y="84" font-family="{MONO}" font-size="14" fill="{ACCENT}">$ whoami</text>
<text x="58" y="142" font-family="{FONT}" font-size="50" font-weight="800" fill="{WHITE}">{esc(PROFILE["name"])}</text>
<text x="60" y="180" font-family="{FONT}" font-size="18.5" fill="{SLATE}">Cybersecurity Student · Aspiring Penetration Tester</text>
<rect x="60" y="204" width="252" height="34" rx="17" fill="none" stroke="{LINE}"/>
<circle cx="82" cy="221" r="4" fill="{ACCENT}"><animate attributeName="opacity" values="1;.3;1" dur="2.4s" repeatCount="indefinite"/></circle>
<text x="96" y="226" font-family="{MONO}" font-size="13" fill="{SLATE}">@{esc(PROFILE["username"])} · {esc(PROFILE["location"])}</text>
<rect x="588" y="62" width="252" height="176" rx="14" fill="{PANEL}" stroke="{LINE}"/>
<circle cx="612" cy="86" r="5" fill="#FF5F57"/><circle cx="632" cy="86" r="5" fill="#FEBC2E"/><circle cx="652" cy="86" r="5" fill="#28C840"/>
<line x1="588" y1="102" x2="840" y2="102" stroke="{LINE}"/>
{rows}
<rect x="760" y="222" width="9" height="15" fill="{ACCENT}"><animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/></rect>
</svg>''')


if __name__ == "__main__":
    banner()
