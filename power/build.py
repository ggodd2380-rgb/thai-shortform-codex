# -*- coding: utf-8 -*-
"""ประกอบ scene.html จากสไตล์ของคลิป v3 + scene_body.html แล้วสร้าง timeline.js"""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(here, 'timeline.py')], check=True)
BOLT = ('<svg viewBox="0 0 100 100" fill="#0E0F0E" stroke="#0E0F0E" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M58 8L22 56h26l-8 36 38-50H52z"/><path d="M16 16l68 68" fill="none" stroke="#2FD467" stroke-width="16"/>'
        '<path d="M16 16l68 68" fill="none"/></svg>')
css = open(os.path.join(here, 'style_v3.css'), encoding='utf-8').read()
extra = open(os.path.join(here, 'style_extra.css'), encoding='utf-8').read()
body = open(os.path.join(here, 'scene_body.html'), encoding='utf-8').read().replace('%BOLT%', BOLT)
html = ('<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><title>scene</title>\n'
        + css.replace('</style>', extra + '</style>') + '</head>' + body)
open(os.path.join(here, 'scene.html'), 'w', encoding='utf-8').write(html)
print('scene.html ok')
