"""Shared Kloups visual system for the profile SVGs (stdlib only)."""
from __future__ import annotations

import base64
import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONTS = Path(__file__).resolve().parent / "fonts"
ICONS = Path(__file__).resolve().parent / "icons"

# Palette — matches the Kloups Studio cards (near-black, cream, electric blue).
BG = "#0B0D12"
PANEL = "#12151C"
LINE = "#232836"
CREAM = "#F5F2EA"
MUTED = "#9AA3B5"
DIM = "#5E6678"
BLUE = "#3155E7"
BLUE_LIGHT = "#8EC5FF"
FONT = "'Jakarta',Inter,'Segoe UI',Arial,sans-serif"


def font_css(weights=(500, 700, 800)) -> str:
    """@font-face rules with the subset font embedded, so <img> renders it."""
    rules = []
    for w in weights:
        data = base64.b64encode((FONTS / f"jakarta-{w}.woff2").read_bytes()).decode()
        rules.append(
            f"@font-face{{font-family:'Jakarta';font-weight:{w};"
            f"src:url(data:font/woff2;base64,{data}) format('woff2')}}"
        )
    return "".join(rules)


def svg(width: int, height: int, title: str, desc: str, body: str, css: str = "",
        weights=(500, 700, 800)) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-labelledby="t d">\n'
        f'<title id="t">{escape(title)}</title>\n<desc id="d">{escape(desc)}</desc>\n'
        f"<style>{font_css(weights)}text{{font-family:{FONT}}}{css}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>\n"
        f"{body}\n</svg>\n"
    )


def text(x, y, s, size, weight=500, fill=CREAM, anchor="start", spacing=0, extra="") -> str:
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{ls}{extra}>{escape(s)}</text>')


def icon(name: str, x: float, y: float, size: float) -> str:
    """Inline a skillicons SVG, with its ids namespaced so several can coexist."""
    raw = (ICONS / f"{name}.svg").read_text(encoding="utf-8")
    raw = raw.strip()
    ids = set(re.findall(r'id="([^"]+)"', raw))
    for i in ids:
        raw = raw.replace(f'id="{i}"', f'id="{name}-{i}"')
        raw = raw.replace(f"url(#{i})", f"url(#{name}-{i})")
        raw = raw.replace(f'href="#{i}"', f'href="#{name}-{i}"')
    raw = re.sub(r'<svg width="48" height="48"', f'<svg x="{x}" y="{y}" width="{size}" height="{size}"', raw, count=1)
    return raw


def write(name: str, content: str) -> None:
    path = ASSETS / name
    path.write_text(content, encoding="utf-8", newline="\n")
    print(f"wrote {path.relative_to(ROOT)} ({len(content.encode()) // 1024} KB)")
