"""Build assets/stack.svg — tools as one calm row of pills."""
from common import ACCENT, FONT, INK, LINE, PANEL, SLATE, WHITE, esc, save

TOOLS = ["Python", "Bash", "Kali Linux", "Burp Suite", "Nmap",
         "Wireshark", "Metasploit", "Git", "JavaScript", "SQL"]


def stack():
    pills, x, y = "", 28, 28
    for tool in TOOLS:
        w = 34 + len(tool) * 8.6
        if x + w > 872:
            x, y = 28, y + 58
        pills += (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="42" rx="21" fill="{PANEL}" stroke="{LINE}"/>'
                  f'<circle cx="{x + 22}" cy="{y + 21}" r="3.5" fill="{ACCENT}"/>'
                  f'<text x="{x + 36}" y="{y + 27}" font-family="{FONT}" font-size="15.5" '
                  f'font-weight="600" fill="{WHITE}">{esc(tool)}</text>')
        x += w + 14
    height = y + 70
    save("stack.svg", f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" '
                      f'viewBox="0 0 900 {height}"><rect width="900" height="{height}" rx="18" '
                      f'fill="{INK}"/>{pills}</svg>')


if __name__ == "__main__":
    stack()
