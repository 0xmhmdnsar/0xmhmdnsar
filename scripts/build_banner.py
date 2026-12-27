"""Build assets/banner.svg and assets/roles.svg."""
from common import BG, CY, GR, MU, PANEL, PROFILE, TX, esc, save


def banner():
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="300"/>' for x in range(0, 901, 60))
    grid += "".join(f'<line x1="0" y1="{y}" x2="900" y2="{y}"/>' for y in range(0, 301, 60))
    save("banner.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="300" viewBox="0 0 900 300">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#04101F"/><stop offset=".55" stop-color="#071A30"/><stop offset="1" stop-color="#0B1030"/></linearGradient>
<linearGradient id="a" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GR}"/><stop offset="1" stop-color="{CY}"/></linearGradient></defs>
<rect width="900" height="300" rx="22" fill="url(#g)"/>
<g stroke="{CY}" stroke-opacity=".14">{grid}</g>
<g fill="none" stroke="url(#a)" stroke-width="4" stroke-linejoin="round">
<path d="M770 55 l55 20 v48 c0 52 -24 82 -55 102 c-31 -20 -55 -50 -55 -102 v-48 z"/>
<path d="M742 138 l20 20 l38 -42" stroke="{GR}"/></g>
<text x="56" y="78" font-family="Consolas,monospace" font-size="17" fill="{GR}">$ whoami  ·  @{esc(PROFILE["username"])}</text>
<text x="54" y="140" font-family="Segoe UI,Arial,sans-serif" font-size="58" font-weight="900" fill="{TX}">{esc(PROFILE["name"])}</text>
<text x="56" y="182" font-family="Segoe UI,Arial,sans-serif" font-size="23" font-weight="700" fill="{CY}">{esc(PROFILE["role"])}</text>
<text x="56" y="216" font-family="Segoe UI,Arial,sans-serif" font-size="17" fill="{MU}">{esc(PROFILE["tagline"])}</text>
<rect x="56" y="238" width="330" height="34" rx="17" fill="none" stroke="{GR}"/>
<text x="76" y="260" font-family="Consolas,monospace" font-size="14" fill="{GR}">● open to learn · build · break · fix</text>
<rect x="0" y="292" width="900" height="8" fill="url(#a)"/></svg>''')


def roles():
    items = ["Penetration Testing", "Network Security", "Web Security", "Python",
             "Data Analysis", "Linux", "CTF & Labs", "SaaS Building"]
    chips, x = "", 20
    for r in items:
        w = 18 + len(r) * 9
        chips += (f'<rect x="{x}" y="14" width="{w}" height="36" rx="18" fill="{PANEL}" '
                  f'stroke="{CY}" stroke-opacity=".5"/>'
                  f'<text x="{x + w / 2}" y="37" text-anchor="middle" font-family="Segoe UI,Arial" '
                  f'font-size="14" font-weight="700" fill="{TX}">{esc(r)}</text>')
        x += w + 14
    save("roles.svg", f'<svg xmlns="http://www.w3.org/2000/svg" width="{x}" height="64" '
                      f'viewBox="0 0 {x} 64"><rect width="{x}" height="64" rx="14" fill="{BG}"/>{chips}</svg>')


if __name__ == "__main__":
    banner()
    roles()
