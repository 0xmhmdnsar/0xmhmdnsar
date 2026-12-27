"""Build assets/banner.svg — one quiet, elegant header."""
from common import ACCENT, FONT, INK, LINE, MONO, PROFILE, SLATE, WHITE, esc, save


def banner():
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="2" fill="{LINE}"/>'
        for x in range(700, 861, 32) for y in range(52, 213, 32))
    save("banner.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="260" viewBox="0 0 900 260">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{INK}"/><stop offset="1" stop-color="#0E1A2E"/></linearGradient></defs>
<rect width="900" height="260" rx="20" fill="url(#bg)"/>
{dots}
<g fill="none" stroke="{ACCENT}" stroke-width="2.5" stroke-linejoin="round" opacity=".9">
<path d="M780 84 l30 11 v27 c0 29 -13 46 -30 57 c-17 -11 -30 -28 -30 -57 v-27 z"/>
<path d="M766 131 l10 10 l19 -21"/></g>
<text x="64" y="82" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{ACCENT}">@{esc(PROFILE["username"])}</text>
<text x="62" y="140" font-family="{FONT}" font-size="52" font-weight="800" fill="{WHITE}">{esc(PROFILE["name"])}</text>
<rect x="64" y="162" width="56" height="3" rx="2" fill="{ACCENT}"/>
<text x="64" y="198" font-family="{FONT}" font-size="19" fill="{SLATE}">{esc(PROFILE["role"])}</text>
</svg>''')


if __name__ == "__main__":
    banner()
