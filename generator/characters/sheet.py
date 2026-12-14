#!/usr/bin/env python3
"""Contact sheet of the whole vault -> vault_sheet.svg (render: node render_svg.cjs vault_sheet.svg out.png)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vault import VAULT
import lineup2 as LU
ids = sys.argv[1:] or list(VAULT)
COLS, CW, CH = 8, 300, 600
rows = (len(ids) + COLS - 1) // COLS
body = []
for i, c in enumerate(ids):
    name, fn, tag, kind = VAULT[c]
    x, y = (i % COLS) * CW, (i // COLS) * CH
    body.append(f'<svg x="{x}" y="{y}" width="{CW}" height="{CH-60}" viewBox="290 580 500 1000">'
                f'<rect x="0" y="0" width="1080" height="1920" fill="#3a3a3e"/>'
                f'<rect x="290" y="1500" width="500" height="80" fill="#6a665e"/>{fn()}</svg>')
    body.append(f'<text x="{x+CW/2}" y="{y+CH-30}" text-anchor="middle" fill="#fff" style="font:bold 20px sans-serif">{name}</text>')
    body.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" fill="none" stroke="#000" stroke-width="2"/>')
W, H = COLS * CW, rows * CH
open("vault_sheet.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{LU.DEFS}'
                                   f'<rect width="{W}" height="{H}" fill="#111"/>{"".join(body)}</svg>')
print(W, H)
