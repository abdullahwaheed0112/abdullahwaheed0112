"""Generate the profile banner and number tiles as self-contained SVG files (light and dark).

    python scripts/make_assets.py

No third-party service or library is needed. Each number on a tile comes from the README of the project it links to.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
THEMES = {
    "light": {"bg": "#f6f8fa", "edge": "#d0d7de", "ink": "#1f2328", "muted": "#59636e", "accent": "#2a78d6",
              "soft": "#9ec5f4", "dot": "#b6c2cf"},
    "dark": {"bg": "#161b22", "edge": "#30363d", "ink": "#f0f6fc", "muted": "#9da7b3", "accent": "#4a9af5",
             "soft": "#1f4f8a", "dot": "#414b57"},
}
TILES = [
    ("orders", "192,608", "delivery orders analysed", "to test three business proposals"),
    ("rows", "397,884", "sales rows loaded", "into a warehouse, none lost"),
    ("duplicates", "70%", "duplicate rows caught", "in a popular medical dataset"),
    ("tests", "94", "automated tests", "securing a booking system"),
]


def banner(t):
    width, height = 1000, 330
    bars = [46, 70, 58, 96, 84, 128, 112, 164]
    bar_svg = "".join(
        f'<rect class="bar" style="animation-delay:{i * 0.12:.2f}s" x="{650 + i * 39}" y="{268 - h}" width="24" height="{h}" '
        f'rx="5" fill="{t["accent"] if i >= 5 else t["soft"]}"/>' for i, h in enumerate(bars))
    points = [(662 + i * 39, 268 - h - 24) for i, h in enumerate(bars)]
    line = " ".join(f"{x},{y}" for x, y in points)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="3" class="dot" '
                   f'style="animation-delay:{0.9 + i * 0.12:.2f}s"/>' for i, (x, y) in enumerate(points))
    grid = "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{t["dot"]}"/>'
                   for x in range(30, width, 34) for y in range(26, height - 10, 34) if x > 600)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">
<title id="title">Abdullah Waheed. Data Science, Data Analytics, AI and Machine Learning.</title>
<style>
  text {{ font-family: {FONT}; }}
  .bar {{ transform-box: fill-box; transform-origin: bottom; animation: grow .9s ease-out both; }}
  .trend {{ stroke-dasharray: 700; stroke-dashoffset: 0; animation: draw 1.6s ease-out .7s both; }}
  .dot {{ animation: appear .5s ease-out both; }}
  @keyframes grow {{ from {{ transform: scaleY(0); }} to {{ transform: scaleY(1); }} }}
  @keyframes draw {{ from {{ stroke-dashoffset: 700; }} to {{ stroke-dashoffset: 0; }} }}
  @keyframes appear {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
  @media (prefers-reduced-motion: reduce) {{ .bar, .trend, .dot {{ animation: none; }} }}
</style>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="18" fill="{t["bg"]}" stroke="{t["edge"]}" stroke-width="2"/>
{grid}
<rect x="48" y="62" width="64" height="7" rx="3.5" fill="{t["accent"]}"/>
<text x="46" y="148" font-size="62" font-weight="700" fill="{t["ink"]}">Abdullah Waheed</text>
<text x="48" y="200" font-size="29" font-weight="600" fill="{t["accent"]}">Data Science · Data Analytics · AI/ML</text>
<text x="48" y="250" font-size="23" fill="{t["muted"]}">Checking whether the data really supports</text>
<text x="48" y="282" font-size="23" fill="{t["muted"]}">the decision, and building what it takes.</text>
{bar_svg}
<polyline class="trend" points="{line}" fill="none" stroke="{t["accent"]}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
{dots}
</svg>
'''


def tile(t, value, line1, line2):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="180" viewBox="0 0 420 180" role="img" aria-labelledby="title">
<title id="title">{value} {line1} {line2}</title>
<style> text {{ font-family: {FONT}; }} </style>
<rect x="1" y="1" width="418" height="178" rx="14" fill="{t["bg"]}" stroke="{t["edge"]}" stroke-width="2"/>
<rect x="1" y="34" width="7" height="112" rx="3.5" fill="{t["accent"]}"/>
<text x="34" y="82" font-size="60" font-weight="700" fill="{t["accent"]}">{value}</text>
<text x="34" y="122" font-size="26" font-weight="600" fill="{t["ink"]}">{line1}</text>
<text x="34" y="153" font-size="22" fill="{t["muted"]}">{line2}</text>
</svg>
'''


def main():
    OUT.mkdir(exist_ok=True)
    for theme, t in THEMES.items():
        (OUT / f"banner-{theme}.svg").write_text(banner(t), encoding="utf-8", newline="\n")
        for name, value, line1, line2 in TILES:
            (OUT / f"tile-{name}-{theme}.svg").write_text(tile(t, value, line1, line2), encoding="utf-8", newline="\n")
    print(f"wrote {len(THEMES) * (1 + len(TILES))} files to {OUT}")


if __name__ == "__main__":
    main()
