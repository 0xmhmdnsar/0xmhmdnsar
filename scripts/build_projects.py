"""Build the 9 featured-project cards in assets/card-*.svg.

Edit CARDS (title / subtitle / lines) and re-run. Point each card's
link in README.md at the real repository when it exists.
"""
from common import CY, GR, MU, PANEL, PU, TX, esc, save

CARDS = [
    ("card-academyos.svg", "AcademyOS", "White-label educational SaaS",
     "Teacher academies · branded sites", "courses · students · payments", GR),
    ("card-labs.svg", "Security Labs", "Pentesting practice & notes",
     "Recon · enumeration · exploitation", "write-ups from hands-on labs", CY),
    ("card-network.svg", "Network Security", "CSE 371 study & projects",
     "Firewalls · segmentation · defense", "recon detection & prevention", PU),
    ("card-data.svg", "Data Analysis", "From data to decisions",
     "Pipelines · metrics · ML basics", "precision · recall · evaluation", CY),
    ("card-tools.svg", "Security Tools", "Scripts I build while learning",
     "Automation for recon & reporting", "Python · Bash", GR),
    ("card-ctf.svg", "CTF Journey", "Challenges & solutions",
     "Web · network · forensics basics", "documenting every solve", PU),
    ("card-iot.svg", "IoT Security", "Connected devices, secured",
     "Protocols · firmware · attack surface", "course projects & labs", CY),
    ("card-cyber.svg", "Cyber Security", "Advanced topics",
     "Threats · defenses · case studies", "hashes · MACs · cryptography", GR),
    ("card-portfolio.svg", "Portfolio", "My corner of the internet",
     "Projects · write-ups · contact", "mhmdnsar.ethiodeploy.app", PU),
]


def card(filename, title, sub, line1, line2, col):
    save(filename, f'''<svg xmlns="http://www.w3.org/2000/svg" width="290" height="190" viewBox="0 0 290 190">
<rect width="290" height="190" rx="18" fill="{PANEL}" stroke="{col}" stroke-opacity=".55"/>
<rect width="290" height="7" fill="{col}"/>
<text x="24" y="52" font-family="Segoe UI,Arial" font-size="24" font-weight="900" fill="{TX}">{esc(title)}</text>
<text x="24" y="80" font-family="Segoe UI,Arial" font-size="14" font-weight="700" fill="{col}">{esc(sub)}</text>
<text x="24" y="116" font-family="Segoe UI,Arial" font-size="13.5" fill="{MU}">{esc(line1)}</text>
<text x="24" y="138" font-family="Segoe UI,Arial" font-size="13.5" fill="{MU}">{esc(line2)}</text>
<text x="24" y="168" font-family="Consolas,monospace" font-size="13" fill="{GR}">view project →</text></svg>''')


if __name__ == "__main__":
    for args in CARDS:
        card(*args)
