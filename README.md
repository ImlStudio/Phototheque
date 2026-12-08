# Photothèque produits IML Group (version publique)

Copie publique et en lecture seule de la photothèque Claude (artifact ca69226f-03f4-47b0-ae74-5256c4fbcf02).

- `outils/build_public.py` : génère le site public à partir du HTML de l'artifact.
  Usage : `python3 outils/build_public.py live.html dossier_images/ .`
  Il retire les données admin, garde uniquement les photos publiques et écrit `need.txt`, la liste des images à récupérer.
- Le site est servi par GitHub Pages depuis la branche `main`, à la racine.

## Modifier le code de la photothèque
- `source/app.html` : code complet de la page (admin compris), sans les données (`__DATA__`).
- Les modifications de code se font ici, depuis n'importe quel compte qui a accès au dépôt.
- Pour les appliquer à l'artifact Claude (compte pro IML) : lire la version en ligne avec read_file dans /tmp/live.html, lancer `python3 outils/merge.py source/app.html /tmp/live.html /tmp/index.html`, puis publier /tmp/index.html sur l'artifact ca69226f-03f4-47b0-ae74-5256c4fbcf02 (base_version = version lue, shared_live = org). Les données en ligne sont conservées.
