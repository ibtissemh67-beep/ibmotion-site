# ibmotion.fr

Site vitrine d'ibmotion, hébergé sur Netlify.

- `site/` : la version en ligne. Netlify publie ce dossier à chaque modification de la branche `main`.
- `source/` : les fichiers de travail (aperçu, pages légales, scripts de préparation).

Pour mettre à jour : modifier `source/`, lancer `python3 source/outils/preparer-en-ligne.py`, copier le résultat dans `site/`, puis pousser sur `main`.

Le dépôt est public : l'offre gratuite de Netlify n'accepte, sur un dépôt privé, que les modifications faites par les membres du compte Netlify.

## Accueil QG Créateur (déc. 2026)

- L'accueil présente le QG Créateur (démo fictive : espaces Marques, Contenus, Paiements et vue « Cette semaine »), la coordination d'événements, la méthode et le contact. Les anciens services restent accessibles en bas de page et sur leurs pages `#service-…`. Les anciennes ancres `#createurs`, `#pack-collabs`, `#ia` et `#pourquoi` redirigent vers `#qg-createur` et `#methode`.
- Liens Instagram : `?besoin=qg` (ou `collabs`, `collab`, `auto`) précoche « QG Créateur » ; mot-clé Instagram : QG, `?besoin=evenement` précoche « Coordination d'un événement », les autres valeurs précochent « Autre demande ».
- La newsletter ne s'ouvre plus toute seule : seulement par le lien du bas de page.
- Reel de démo : un emplacement caché `#reel` est prêt dans la section démo (mode d'emploi en commentaire dans `source/index.html`).
- Image de partage : `source/outils/og-image.html` → capture 1200 x 630 enregistrée dans `source/outils/og-image.png`, copiée dans `site/` par le script.
