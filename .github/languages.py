"""Render primary language counts from the paginated GitHub repository list."""
import sys
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape

counts = Counter(sys.stdin.read().splitlines())
if not counts:
    sys.exit("No repository languages returned")

rows = counts.most_common(6)
height = 68 + 36 * len(rows)
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" viewBox="0 0 900 {height}">',
    '<style>text{font:18px monospace;fill:#25354a}.bar{fill:#087d80}'
    '@media(prefers-color-scheme:dark){text{fill:#dce7f3}.bar{fill:#5eead4}}</style>',
    '<text x="20" y="30">Primary languages · public repositories excluding forks</text>',
]
for index, (language, count) in enumerate(rows):
    y = 55 + index * 36
    width = round(600 * count / rows[0][1], 2)
    svg.extend([
        f'<text x="20" y="{y + 15}">{escape(language)}</text>',
        f'<rect x="200" y="{y}" width="600" height="16" rx="5" fill="#8095ad" opacity=".16"/>',
        f'<rect class="bar" x="200" y="{y}" width="{width}" height="16" rx="5"/>',
        f'<text x="875" y="{y + 15}" text-anchor="end">{count}</text>',
    ])
svg.append("</svg>")
Path("profile/languages.svg").write_text("\n".join(svg), encoding="utf-8")
