"""Construit la version publique (sans admin) de la photothèque dans le dépôt GitHub.
Usage : python3 build_public.py live.html imgs/ /home/claude/phototheque
"""
import re, json, sys, os, shutil
src, imgdir, out = sys.argv[1], sys.argv[2], sys.argv[3]
h = open(src, encoding='utf-8').read()
d = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', h, re.S).group(1))
hidden = d['settings'].get('hidden', [])
def public(p):
    if p.get('v'): return False
    if p['k'] in ('p', 'v') and p.get('zh') == 1 and not p.get('show'): return False
    return True
arts, need, imgmap, missing = [], [], {}, []
for a in d['articles']:
    if a.get('m') in hidden or a.get('hid'): continue
    a = {k: v for k, v in a.items() if k not in ('flags', 'au', 'spec', 'dsrc', 'dlock', 'cvAuto', 'stk')}
    a['ph'] = [p for p in a.get('ph', []) if public(p)]
    for p in a['ph']:
        ext = (p.get('x') or 'jpg').lower()
        need.append((p['a'], ext))
        cands = [x for x in os.listdir(imgdir) if x.startswith(p['a'] + '.')] if os.path.isdir(imgdir) else []
        if cands: imgmap[p['a']] = 'images/' + cands[0]
        else: missing.append(p['a'])
    if a.get('cv') and not any(p['a'] == a['cv'] for p in a['ph']): a.pop('cv')
    arts.append(a)
# produits sans aucune photo publique (ni la leur, ni celle d'un jumeau) : non publiés
_withph = {x.get('g') for x in arts if x['ph'] and x.get('g')}
arts = [x for x in arts if x['ph'] or (x.get('g') and x.get('g') in _withph)]
settings = {k: v for k, v in d['settings'].items() if k in ('spBase', 'brands', 'cats', 'hidden')}
for kind in ('brands', 'cats'):
    for name, vs in (settings.get(kind) or {}).items():
        for f in ('cover', 'logo'):
            if vs.get(f):
                need.append((vs[f], 'png'))
                cands = [x for x in os.listdir(imgdir) if x.startswith(vs[f] + '.')] if os.path.isdir(imgdir) else []
                if cands: imgmap[vs[f]] = 'images/' + cands[0]
                else: missing.append(vs[f])
pub = {'v': d.get('v', 1), 'settings': settings, 'articles': arts, 'issues': []}
js = json.dumps(pub, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
m = re.search(r'(<script id="data" type="application/json">)(.*?)(</script>)', h, re.S)
h = h[:m.start(2)] + js + h[m.end(2):]
# carte des images servie à côté de la page
h = h.replace('<script id="data"', '<script>window.IMG=' + json.dumps(imgmap) + ';window.PUBLIC_SITE=true;</script><script id="data"', 1)
os.makedirs(os.path.join(out, 'images'), exist_ok=True)
for aid, path in imgmap.items():
    dst = os.path.join(out, path)
    if not os.path.exists(dst): shutil.copy(os.path.join(imgdir, os.path.basename(path)), dst)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(h)
open(os.path.join(out, '.nojekyll'), 'w').write('')
open('need.txt', 'w').write('\n'.join(sorted(set(i for i, _ in need))))
print('produits', len(arts), 'images', len(set(i for i, _ in need)), 'manquantes', len(set(missing)))
