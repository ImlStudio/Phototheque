"""Liste les images publiques pas encore présentes dans images/ (une par ligne : id extension).
Usage : python3 outils/manquantes.py /tmp/live.html images/
"""
import re, json, sys, os
h = open(sys.argv[1], encoding='utf-8').read(); imgdir = sys.argv[2]
d = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', h, re.S).group(1))
have = {f.split('.')[0] for f in os.listdir(imgdir)} if os.path.isdir(imgdir) else set()
hidden = d['settings'].get('hidden', []); out = {}
for a in d['articles']:
    if a.get('m') in hidden or a.get('hid'): continue
    for p in a.get('ph', []):
        if p.get('v') or (p.get('zh') == 1 and not p.get('show')): continue
        if p['a'] not in have: out[p['a']] = (p.get('x') or 'jpg').lower()
for kind in ('brands', 'cats'):
    for vs in (d['settings'].get(kind) or {}).values():
        for f in ('cover', 'logo'):
            if vs.get(f) and vs[f] not in have: out[vs[f]] = 'png'
for k, x in out.items(): print(k, x)
