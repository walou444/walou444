"""Build the static profile SVGs: hero, buttons and tech stack.

    python tools/build_assets.py

Stdlib only. The activity panel is built separately by tools/activity.py.
"""
from __future__ import annotations

from da import BG, BLUE, BLUE_LIGHT, CREAM, DIM, LINE, MUTED, PANEL, icon, svg, text, write


def hero() -> None:
    w, h = 1400, 320
    dots = []
    for col, x in enumerate(range(780, 1400, 18)):
        for row, y in enumerate(range(14, h, 18)):
            t = ((x - 780) / 620) * 0.55 + (y / h) * 0.45
            r = round(1.0 + 6.4 * t * t, 2)
            dots.append(f'<circle cx="{x}" cy="{y}" r="{r}"/>')
    body = f"""
<defs>
  <linearGradient id="sweep" x1="0" x2="1">
    <stop offset="0" stop-color="{BLUE}"/><stop offset=".42" stop-color="{BLUE}"/>
    <stop offset=".5" stop-color="{CREAM}"/><stop offset=".58" stop-color="{BLUE}"/>
    <stop offset="1" stop-color="{BLUE}"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" x2="1">
    <stop offset="0" stop-color="{BG}"/><stop offset=".22" stop-color="{BG}" stop-opacity="0"/>
  </linearGradient>
  <mask id="dots"><g fill="#fff">{''.join(dots)}</g></mask>
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="24"/></clipPath>
</defs>
<g clip-path="url(#frame)">
  <rect width="{w}" height="{h}" fill="{BG}"/>
  <g mask="url(#dots)"><rect class="sweep" x="-500" width="2400" height="{h}" fill="url(#sweep)"/></g>
  <rect x="760" width="640" height="{h}" fill="url(#fade)"/>
</g>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="23.5" fill="none" stroke="{LINE}"/>
{text(72, 84, "KLOUPS STUDIO  ·  FRANCE", 17, 700, BLUE_LIGHT, spacing=4)}
{text(66, 196, "Walou", 124, 800, CREAM, spacing=-3)}
{text(72, 246, "Independent developer & designer", 30, 500, MUTED)}
<circle cx="80" cy="282" r="6" fill="{BLUE_LIGHT}"/>
<circle class="pulse" cx="80" cy="282" r="6" fill="none" stroke="{BLUE_LIGHT}" stroke-width="2"/>
{text(98, 289, "Desktop apps  ·  Web tools  ·  Self-hosted services", 19, 500, CREAM)}
"""
    css = (
        ".sweep{animation:sweep 7s ease-in-out infinite alternate}"
        "@keyframes sweep{from{transform:translateX(-260px)}to{transform:translateX(560px)}}"
        ".pulse{transform-origin:80px 282px;animation:pulse 2.4s ease-out infinite}"
        "@keyframes pulse{from{transform:scale(1);opacity:.9}to{transform:scale(3);opacity:0}}"
    )
    write("hero.svg", svg(w, h, "Walou — Independent developer & designer",
                          "Walou, independent developer and designer at Kloups Studio, France. "
                          "Desktop apps, web tools and self-hosted services, beside a blue halftone pattern.",
                          body, css))


def button(name: str, label: str, primary: bool = False) -> None:
    w, h = 340, 84
    fill, stroke = (BLUE, BLUE) if primary else (PANEL, LINE)
    arrow = CREAM if primary else BLUE_LIGHT
    body = f"""
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="{fill}" stroke="{stroke}" stroke-width="2"/>
{text(36, 53, label, 27, 700, CREAM)}
<path d="M{w - 62} {h / 2 + 9}l18-18m-12 0h12v12" fill="none" stroke="{arrow}" stroke-width="3.2"
      stroke-linecap="round" stroke-linejoin="round"/>
"""
    write(f"btn-{name}.svg", svg(w, h, label, f"Button: {label}", body, weights=(700,)))


def stack() -> None:
    w, row_h, gap = 1400, 118, 14
    rows = [
        ("01", "Software", "Rust · Qt · QML · Python", ["rust", "qt", "python"]),
        ("02", "Web", "TypeScript · React · Next.js · Tailwind CSS",
         ["ts", "js", "html", "css", "react", "nextjs", "nodejs", "tailwind"]),
        ("03", "Infrastructure", "Linux · Docker · Nginx · GitHub · Vercel",
         ["linux", "docker", "nginx", "git", "github", "vercel"]),
        ("04", "Creative", "Background in audiovisual production", None),
    ]
    h = len(rows) * row_h + (len(rows) - 1) * gap
    parts = []
    for i, (num, label, sub, icons) in enumerate(rows):
        y = i * (row_h + gap)
        parts.append(f'<rect x="1" y="{y + 1}" width="{w - 2}" height="{row_h - 2}" rx="20" '
                     f'fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>')
        parts.append(text(40, y + 54, num, 18, 700, BLUE_LIGHT, spacing=2))
        parts.append(text(88, y + 56, label, 30, 800, CREAM))
        parts.append(text(88, y + 88, sub, 19, 500, MUTED))
        if icons:
            size, step = 60, 72
            x0 = w - 40 - (len(icons) - 1) * step - size
            for j, name in enumerate(icons):
                parts.append(icon(name, x0 + j * step, y + (row_h - size) / 2, size))
        else:
            chips = ["Interface design", "Audiovisual production", "Motion design"]
            widths = [len(c) * 11.6 + 48 for c in chips]
            x = w - 40 - sum(widths) - 12 * (len(chips) - 1)
            for c, cw in zip(chips, widths):
                parts.append(f'<rect x="{x}" y="{y + 33}" width="{cw}" height="52" rx="26" '
                             f'fill="{BG}" stroke="{LINE}" stroke-width="2"/>')
                parts.append(text(x + cw / 2, y + 66, c, 19, 700, CREAM, anchor="middle"))
                x += cw + 12
    write("stack.svg", svg(w, h, "Languages and tools",
                           "Software: Rust, Qt, QML, Python. Web: TypeScript, JavaScript, HTML, CSS, React, "
                           "Next.js, Node.js, Tailwind CSS. Infrastructure: Linux, Docker, Nginx, Git, GitHub, "
                           "Vercel. Creative: interface design, audiovisual production, motion design.",
                           "\n".join(parts)))


if __name__ == "__main__":
    hero()
    button("portfolio", "Portfolio", primary=True)
    button("studio", "Kloups Studio")
    button("repos", "Repositories")
    button("site", "kloups.fr", primary=True)
    button("studio-repos", "Studio repos")
    stack()
