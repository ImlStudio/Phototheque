# Photothèque produits IML Group (version publique)

Copie publique et en lecture seule de la photothèque Claude (artifact ca69226f-03f4-47b0-ae74-5256c4fbcf02).

- `outils/build_public.py` : génère le site public à partir du HTML de l'artifact.
  Usage : `python3 outils/build_public.py live.html dossier_images/ .`
  Il retire les données admin, garde uniquement les photos publiques et écrit `need.txt`, la liste des images à récupérer.
- Le site est servi par GitHub Pages depuis la branche `main`, à la racine.
