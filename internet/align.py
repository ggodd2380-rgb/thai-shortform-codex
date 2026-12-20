# -*- coding: utf-8 -*-
"""จับเวลาซับให้ตรงเสียงพากย์จริง

ใช้กับเสียงที่พากย์ตามเวลาใน narration_cues.txt อยู่แล้ว (คลาดไม่เกิน ~0.5 วิ)
หาจุดเงียบที่ใกล้เวลาเริ่มของแต่ละท่อนที่สุด แล้วเลื่อนไปยังจุดที่เริ่มมีเสียงพูด
ผลลัพธ์: aligned_starts.json ที่ timeline.py จะใช้แทนเวลาประมาณ

python3 align.py voice.wav   (wav โมโน 16 kHz)
"""
import json, os, re, sys, wave
import numpy as np

WIN = 0.45     # ค้นหาช่วงเงียบภายใน ±WIN วินาที
ONSET = -42.0  # dB ที่ถือว่าเริ่มพูด
LEAD = 0.05    # ให้ซับขึ้นก่อนเสียงเล็กน้อย

here = os.path.dirname(os.path.abspath(__file__))
w = wave.open(sys.argv[1]); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
hop = sr // 100; n = len(x) // hop
db = 20 * np.log10(np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-6)
cues = [int(m[1]) * 60 + float(m[2]) for m in
        re.finditer(r'\[(\d+):([\d.]+)\]', open(os.path.join(here, 'narration_cues.txt'), encoding='utf-8').read())]
out = []
for t in cues:
    i = int(t * 100); a = max(0, i - int(WIN * 100)); b = min(n, i + int(WIN * 100))
    j = a + int(np.argmin(db[a:b])) if t > 0 else 0
    while j < n - 1 and db[j] < ONSET: j += 1
    out.append(round(max(0.0, j / 100 - LEAD), 2))
for k in range(1, len(out)):          # ห้ามย้อนลำดับ
    out[k] = max(out[k], out[k - 1] + 0.3)
json.dump({'starts': out, 'total': round(n / 100, 2)}, open(os.path.join(here, 'aligned_starts.json'), 'w'))
for t, s in zip(cues, out): print(f'{t:7.2f} -> {s:7.2f}  ({s - t:+.2f})')
