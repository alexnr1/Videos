"""Channel branding: one source of truth for every episode (TikTok: Lights Out Files)."""
CHANNEL = "Lights Out Files"
SIGN_TOP, SIGN_ACCENT, SIGN_SUB = "LIGHTS", "OUT", "FILES"   # hallway header sign: LIGHTS OUT / FILES
CELL_PREFIX = "LOF"                                          # cell stencils: LOF-01 ... LOF-END

def header_html():
    rivets = "".join(f'<i class="rv" style="{p}"></i>' for p in ("left:12px;top:12px", "right:12px;top:12px", "left:12px;bottom:12px", "right:12px;bottom:12px"))
    return (f'<div class="plq">{rivets}<div class="t">{SIGN_TOP} <span>{SIGN_ACCENT}</span></div>'
            f'<div class="f">{SIGN_SUB}</div></div>')
