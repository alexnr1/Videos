"""Renders the news reader's four mouth shapes to assets/anchor0-3.png (needed once before the 'tv' scene)."""
import os, sys; E = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(E, '../../inside-3d'), E]
import kit3d, scenes, bpy; s = kit3d.reset((960, 540), 32); up = scenes.SC['anchor']()
for i in range(4): up(i); s.render.filepath = f'{E}/assets/anchor{i}.png'; bpy.ops.render.render(write_still=True)
