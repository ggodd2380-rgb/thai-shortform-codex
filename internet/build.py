# -*- coding: utf-8 -*-
"""ประกอบ scene.html จากสไตล์ของคลิป v3 + scene_body.html แล้วสร้าง timeline.js"""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(here, 'timeline.py')], check=True)
WIFI = ('<svg viewBox="0 0 100 100" fill="none" stroke="#0E0F0E" stroke-width="9" stroke-linecap="round">'
        '<path d="M12 40a54 54 0 0 1 76 0"/><path d="M26 55a34 34 0 0 1 48 0"/><path d="M40 70a14 14 0 0 1 20 0"/>'
        '<circle cx="50" cy="83" r="3" fill="#0E0F0E"/><path d="M16 14l68 72"/></svg>')
css = open(os.path.join(here, 'style_v3.css'), encoding='utf-8').read()
extra = open(os.path.join(here, 'style_extra.css'), encoding='utf-8').read()
body = open(os.path.join(here, 'scene_body.html'), encoding='utf-8').read().replace('%WIFI%', WIFI)
html = ('<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><title>scene</title>\n'
        + css.replace('</style>', extra + '</style>') + '</head>' + body)
open(os.path.join(here, 'scene.html'), 'w', encoding='utf-8').write(html)
print('scene.html ok')
