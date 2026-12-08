"""Remet les données de la photothèque en ligne dans une nouvelle version du code.
Usage : python3 outils/merge.py source/app.html live.html sortie.html
- source/app.html : le code modifié (données remplacées par __DATA__)
- live.html : la version en ligne de l'artifact (lue avec read_file), qui contient les vraies données
"""
import re, sys
app, live, out = sys.argv[1:4]
a = open(app, encoding='utf-8').read(); l = open(live, encoding='utf-8').read()
data = re.search(r'<script id="data" type="application/json">(.*?)</script>', l, re.S).group(1)
assert '__DATA__' in a, "__DATA__ introuvable dans app.html"
open(out, 'w', encoding='utf-8').write(a.replace('__DATA__', data, 1))
print('ok', out)
