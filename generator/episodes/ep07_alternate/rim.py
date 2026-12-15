"""Studio-quality lighting helpers shared by the ep07 art modules.

rim_filter(): an SVG filter that adds a directional RIM LIGHT to whatever group it is applied to. It shifts the
group's silhouette away from the light source and keeps only the sliver that the shifted copy no longer covers: the
edges facing the light. That sliver is blurred, clipped back inside the silhouette and flooded with the light's
colour, so hair, shoulders and arms glow on the side that faces the lamp, phone, screen or moon.
Each light is (dx, dy, colour, opacity): (dx, dy) points AWAY from the light, e.g. dx=+8 = light from the left."""

def rim_filter(fid, lights, blur=2.6):
    s = [f'<filter id="{fid}" x="-8%" y="-8%" width="116%" height="116%" color-interpolation-filters="sRGB">']
    names = []
    for k, (dx, dy, col, op) in enumerate(lights):
        s.append(f'<feOffset in="SourceAlpha" dx="{dx}" dy="{dy}" result="o{k}"/>'
                 f'<feComposite in="SourceAlpha" in2="o{k}" operator="out" result="e{k}"/>'
                 f'<feGaussianBlur in="e{k}" stdDeviation="{blur}" result="b{k}"/>'
                 f'<feComposite in="b{k}" in2="SourceAlpha" operator="in" result="c{k}"/>'
                 f'<feFlood flood-color="{col}" flood-opacity="{op}" result="f{k}"/>'
                 f'<feComposite in="f{k}" in2="c{k}" operator="in" result="r{k}"/>')
        names.append(f"r{k}")
    s.append('<feMerge><feMergeNode in="SourceGraphic"/>' + "".join(f'<feMergeNode in="{n}"/>' for n in names) + '</feMerge></filter>')
    return "".join(s)

RIM_DEFS = "".join([
    # THE ALTERNATE: red emergency light from the left, his own phone's green glow from the right
    rim_filter("rimAlt", [(10, 3, "#ff4a2a", .95), (-8, 4, "#9affb0", .75)]),
    # backlit by a warm doorway / room light behind him: both edges and the top of the head
    rim_filter("rimBack", [(9, 6, "#ffd08a", .9), (-9, 6, "#ffd08a", .9)]),
    # backlit by moonlight through the open front door
    rim_filter("rimMoon", [(8, 5, "#a8c4ff", .9), (-8, 5, "#a8c4ff", .9)]),
    # LEO: the cold blue of the far consoles behind him (upper right), a faint red kick from the wall clock (left)
    rim_filter("rimLeo", [(-9, 8, "#9ad8ff", .9), (7, 2, "#ff4a30", .45)]),
    # the caller: her phone screen on the right side of her face and hand
    rim_filter("rimWife", [(-9, 3, "#a8dcff", .9)]),
    # the double: red light all around him
    rim_filter("rimDbl", [(8, 6, "#ff3a20", .95), (-8, 6, "#ff3a20", .95)]),
    # the same, thin, for the huge close-ups (the figure is scaled 2.6-3x there)
    rim_filter("rimAltS", [(4, 1.2, "#ff4a2a", .95), (-3, 1.5, "#9affb0", .8)], blur=1.1),
    rim_filter("rimMoonS", [(3.5, 2.5, "#a8c4ff", .9), (-3.5, 2.5, "#a8c4ff", .9)], blur=1.2),
    # darken a figure (it stands in a dark room) before its rim is added
    '<filter id="dim"><feColorMatrix values=".42 0 0 0 0  0 .42 0 0 0  0 0 .48 0 0  0 0 0 1 0"/></filter>',
    # contact shadow blur
    '<filter id="csh" x="-30%" y="-200%" width="160%" height="500%"><feGaussianBlur stdDeviation="14"/></filter>',
])

def contact(cx, cy, rx, ry=None, op=.7):
    """A soft contact shadow where a figure meets the floor."""
    ry = ry or rx * .14
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry:.0f}" fill="#000" opacity="{op*.6:.2f}" filter="url(#csh)"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*.6:.0f}" ry="{ry*.5:.0f}" fill="#000" opacity="{op:.2f}" filter="url(#csh)"/>')
