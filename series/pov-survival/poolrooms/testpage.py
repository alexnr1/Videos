import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
js = open('three.bundle.js').read() + '\n' + ''.join(open(f).read() + '\n' for f in ['world_base.js', 'areas.js', 'world_post.js', 'cam.js']) + '\n' + open('test.js').read()
html = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>' + open('font.css').read() + '</style></head><body style="margin:0;background:#000;width:1080px;height:1920px;overflow:hidden">'
        '<div style="position:relative;width:1080px;height:1920px"><canvas id="gl" width="720" height="1280" style="position:absolute;left:0;top:0;width:1080px;height:1920px"></canvas></div><script>' + js + '</script></body></html>')
open('test.html', 'w').write(html); print(len(html)//1000, 'KB')
