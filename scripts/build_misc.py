"""Build divider, section headings, about, skills, pipeline and footer SVGs."""
from common import BG, CY, GR, MU, PANEL, PROFILE, PU, TX, esc, heading, save


def divider():
    save("divider.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="24" viewBox="0 0 900 24">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{GR}"/><stop offset=".5" stop-color="{CY}"/><stop offset="1" stop-color="{PU}"/></linearGradient></defs>
<rect x="0" y="10" width="900" height="3" rx="2" fill="url(#g)"/>
<circle cx="450" cy="12" r="6" fill="{BG}" stroke="{GR}" stroke-width="3"/></svg>''')


def headings():
    heading("heading-about.svg", "About Me", "// terminal profile")
    heading("heading-stack.svg", "Tech Arsenal", "// tools I learn & build with")
    heading("heading-work.svg", "How I Work", "// recon → exploit → report → fix")
    heading("heading-projects.svg", "Featured Projects", "// design → build → test → ship")
    heading("heading-contrib.svg", "Contribution Graph", "// every commit counts")
    heading("heading-stats.svg", "GitHub Stats", "// updated daily by GitHub Actions")
    heading("heading-connect.svg", "Let's Connect", "// find me here")


def about():
    lines = [
        ("$ whoami", f'{PROFILE["name"]} (@{PROFILE["username"]}) — CSE student, Egypt'),
        ("$ focus", "Offensive security · Network security · Web pentesting"),
        ("$ studying", "Network Security · Advanced Cyber Security · IoT"),
        ("$ also", "Data Analysis · Data Mining · Programming for Data Analysis"),
        ("$ building", "AcademyOS — white-label educational SaaS for teachers"),
        ("$ rule", "Break it in the lab. Document it. Fix it for real."),
    ]
    rows = ""
    for i, (k, v) in enumerate(lines):
        y = 92 + i * 40
        rows += (f'<text x="42" y="{y}" font-family="Consolas,monospace" font-size="16" fill="{GR}">{esc(k)}</text>'
                 f'<text x="190" y="{y}" font-family="Segoe UI,Arial" font-size="16" fill="{TX}">{esc(v)}</text>')
    save("about.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="350" viewBox="0 0 900 350">
<rect width="900" height="350" rx="18" fill="{PANEL}" stroke="{CY}" stroke-opacity=".35"/>
<rect width="900" height="48" rx="18" fill="#0D1E36"/>
<circle cx="32" cy="24" r="8" fill="#FF5F57"/><circle cx="60" cy="24" r="8" fill="#FEBC2E"/><circle cx="88" cy="24" r="8" fill="#28C840"/>
<text x="450" y="30" text-anchor="middle" font-family="Consolas,monospace" font-size="15" fill="{MU}">{esc(PROFILE["username"])}@github: ~/about</text>
{rows}
<text x="42" y="332" font-family="Consolas,monospace" font-size="16" fill="{GR}">$</text>
<rect x="66" y="318" width="11" height="19" fill="{GR}"><animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></rect>
</svg>''')


def skills():
    items = ["Kali Linux", "Burp Suite", "Nmap", "Wireshark", "Metasploit", "Python",
             "Bash", "Linux", "Git & GitHub", "HTML / CSS", "JavaScript", "SQL"]
    cells = ""
    for i, s in enumerate(items):
        cx, cy = 24 + (i % 4) * 218, 24 + (i // 4) * 76
        dot = GR if i < 5 else CY
        cells += (f'<rect x="{cx}" y="{cy}" width="202" height="60" rx="14" fill="{PANEL}" '
                  f'stroke="{CY}" stroke-opacity=".35"/><circle cx="{cx + 28}" cy="{cy + 30}" r="7" fill="{dot}"/>'
                  f'<text x="{cx + 48}" y="{cy + 37}" font-family="Segoe UI,Arial" font-size="17" '
                  f'font-weight="700" fill="{TX}">{esc(s)}</text>')
    save("skills.svg", f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="264" '
                       f'viewBox="0 0 900 264"><rect width="900" height="264" rx="18" fill="{BG}"/>{cells}</svg>')


def pipeline():
    steps = [("RECON", "footprinting · OSINT · scanning", CY),
             ("ENUMERATE", "services · versions · attack surface", GR),
             ("EXPLOIT", "in the lab, with permission", PU),
             ("REPORT", "evidence · impact · clear fix", CY),
             ("FIX & LEARN", "patch it · document it · repeat", GR)]
    boxes = ""
    for i, (title, sub, col) in enumerate(steps):
        x = 20 + i * 176
        boxes += (f'<rect x="{x}" y="34" width="160" height="92" rx="16" fill="{PANEL}" stroke="{col}" stroke-opacity=".6"/>'
                  f'<circle cx="{x + 80}" cy="62" r="15" fill="none" stroke="{col}" stroke-width="2.5"/>'
                  f'<text x="{x + 80}" y="68" text-anchor="middle" font-family="Consolas,monospace" font-size="15" font-weight="700" fill="{col}">{i + 1}</text>'
                  f'<text x="{x + 80}" y="98" text-anchor="middle" font-family="Segoe UI,Arial" font-size="14.5" font-weight="800" fill="{TX}">{esc(title)}</text>'
                  f'<text x="{x + 80}" y="117" text-anchor="middle" font-family="Segoe UI,Arial" font-size="10.5" fill="{MU}">{esc(sub)}</text>')
        if i < len(steps) - 1:
            boxes += f'<text x="{x + 168}" y="86" text-anchor="middle" font-size="20" fill="{GR}">→</text>'
    save("pipeline.svg", f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="160" '
                         f'viewBox="0 0 900 160"><rect width="900" height="160" rx="18" fill="{BG}"/>{boxes}</svg>')


def footer():
    save("footer.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="110" viewBox="0 0 900 110">
<rect width="900" height="110" rx="18" fill="{BG}"/>
<text x="450" y="50" text-anchor="middle" font-family="Segoe UI,Arial" font-size="24" font-weight="800" fill="{TX}">Thanks for visiting</text>
<text x="450" y="80" text-anchor="middle" font-family="Consolas,monospace" font-size="14" fill="{MU}">"Break it in the lab. Document it. Fix it for real."</text></svg>''')


if __name__ == "__main__":
    divider()
    headings()
    about()
    skills()
    pipeline()
    footer()
