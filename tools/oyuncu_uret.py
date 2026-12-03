"""Yönetici sürümünden (index.html) Oyuncu sürümünü üretir: oyuncu/ klasörü.
Kullanım: python3 tools/oyuncu_uret.py   (oyun kodunda her değişiklikten sonra)"""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O = os.path.join(R, 'oyuncu')
os.makedirs(O, exist_ok=True)
s = open(os.path.join(R, 'index.html'), encoding='utf-8').read()
s = s.replace('<meta name="apple-mobile-web-app-title" content="Pişti">', '<meta name="apple-mobile-web-app-title" content="Pişti Oyuncu">')
s = s.replace('<title>Pişti</title>', '<title>Pişti Oyuncu</title>')
s = s.replace('<meta name="theme-color" content="#0b3a24">', '<meta name="theme-color" content="#3a1430">')
s = s.replace("<script>\n'use strict';", "<script>window.PISTI_MODE = 'player';</script>\n<script>\n'use strict';", 1)
assert "PISTI_MODE = 'player'" in s
open(os.path.join(O, 'index.html'), 'w', encoding='utf-8').write(s)
m = json.load(open(os.path.join(R, 'manifest.json'), encoding='utf-8'))
m.update(name='Pişti Oyuncu', short_name='Pişti Oyuncu', theme_color='#3a1430', background_color='#3a1430')
json.dump(m, open(os.path.join(O, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
sw = open(os.path.join(R, 'sw.js'), encoding='utf-8').read()
sw = re.sub(r"const C = 'pisti-v(\d+)';", r"const C = 'pisti-oyuncu-v\1';", sw)
open(os.path.join(O, 'sw.js'), 'w', encoding='utf-8').write(sw)
print('oyuncu/ üretildi')
