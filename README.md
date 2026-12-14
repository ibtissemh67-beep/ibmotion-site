# ibmotion.fr

Site vitrine d'ibmotion, hébergé sur Netlify.

- `site/` : la version en ligne. Netlify publie ce dossier à chaque modification de la branche `main`.
- `source/` : les fichiers de travail (aperçu, pages légales, scripts de préparation).

Pour mettre à jour : modifier `source/`, lancer `python3 source/outils/preparer-en-ligne.py`, copier le résultat dans `site/`, puis pousser sur `main`.
