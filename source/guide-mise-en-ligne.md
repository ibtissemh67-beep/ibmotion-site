# Mettre ibmotion.fr en ligne : le guide pas à pas

Hébergeur choisi : **Netlify, offre gratuite**. Pourquoi Netlify plutôt que GitHub Pages : on dépose le site par simple glisser-déposer, et le **formulaire de contact fonctionne sans outil en plus**. Les formulaires sont gratuits et illimités sur l'offre gratuite.
L'offre gratuite donne 300 crédits par mois. Une mise à jour du site en coûte 15, soit environ 20 mises à jour par mois, et 1 Go de visites en coûte 20. Pour un site vitrine, c'est largement suffisant. Netlify ne facture jamais l'offre gratuite. Sources : [tarifs Netlify](https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/credit-based-pricing-plans/), [formulaires](https://docs.netlify.com/manage/forms/usage-and-billing/).

Le dossier à déposer : **`ibmotion-en-ligne`** (il existe aussi en `.zip`).

---

## Étape 0 : avant tout, les mentions légales (obligatoire)

La loi impose les mentions légales dès que le site est en ligne. Il faut donc d'abord remplir les cases jaunes « À COMPLÉTER » :
- l'adresse de domiciliation de l'entreprise ;
- le SIRET (en attendant, on écrit « en cours d'attribution ») ;
- un numéro de téléphone professionnel ;
- la mention de TVA exacte.

Envoie-les à Claude, qui régénère le dossier.

## Étape 1 : créer le compte Netlify (5 min)

1. Va sur **app.netlify.com/signup**.
2. Choisis **« Sign up with email »** et utilise contact@ibmotion.fr. Confirme ensuite l'e-mail reçu.
3. Si Netlify te pose des questions (rôle, projet), réponds « Personal » ou passe. Reste sur l'offre **Free**.

## Étape 2 : déposer le site (2 min)

1. Va sur **app.netlify.com/drop**.
2. **Glisse le dossier `ibmotion-en-ligne`** entier dans la zone en pointillés. Pas les fichiers un par un.
3. Au bout de quelques secondes, tu obtiens une adresse du type `nom-au-hasard-123.netlify.app`. Ouvre-la : c'est ton site en ligne.

## Étape 3 : le nom du projet

Le projet s'appelle **stately-rabanadas-861d9c**. **Ne le renomme pas** : la ligne www de la zone DNS OVH pointe vers `stately-rabanadas-861d9c.netlify.app`. Si tu le renommes, il faudra aussi modifier cette ligne chez OVH.

## Étape 4 : activer le formulaire de contact

1. Ouvre l'onglet **Forms** et clique sur **Enable form detection**.
2. **Redépose le site** pour que Netlify détecte le formulaire : onglet **Deploys**, puis glisse à nouveau le dossier `ibmotion-en-ligne` dans la zone en bas de la page.
3. Retourne dans **Forms**. Le formulaire « contact » doit apparaître.
4. Configure les alertes par e-mail : **Forms**, puis **Form notifications**, **Add notification**, **Email notification**. Mets contact@ibmotion.fr et choisis le formulaire « contact ».
5. Fais un test : envoie-toi une demande depuis `stately-rabanadas-861d9c.netlify.app`.

## Étape 5 : brancher ibmotion.fr

### Côté Netlify
1. Ouvre **Domain management** et clique sur **Add a domain**. Tape **ibmotion.fr** puis valide.
2. Si Netlify propose de gérer tes DNS (« Netlify DNS »), **refuse** et garde OVH. Tes réglages Google Workspace (e-mail) y sont déjà.

### Côté OVH
1. Connecte-toi à **ovh.com/manager**.
2. Va dans **Web Cloud**, puis **Noms de domaine**, **ibmotion.fr** et l'onglet **Zone DNS**.
3. **Domaine nu** : trouve la ligne de type **A** dont le sous-domaine est vide (affiché `ibmotion.fr.`). Clique sur **…**, puis **Modifier l'entrée**, et remplace l'adresse IP par **75.2.60.5**.
4. S'il existe une ligne **AAAA** avec un sous-domaine vide, supprime-la.
5. **www** : trouve la ligne dont le sous-domaine est **www**.
   - Si c'est un **CNAME**, modifie sa cible en **stately-rabanadas-861d9c.netlify.app.**
   - Si c'est un **A**, supprime-la, puis clique sur **Ajouter une entrée**, choisis **CNAME**, mets **www** en sous-domaine et **stately-rabanadas-861d9c.netlify.app.** en cible. Le point final compte.
6. **Ne touche à rien d'autre**, en particulier aux lignes **MX** et **TXT** : c'est ton e-mail Google Workspace.

Source des valeurs : [documentation Netlify, DNS externe](https://docs.netlify.com/manage/domains/configure-domains/configure-external-dns/).

### Attendre
La propagation prend de quelques minutes à 24 h. Netlify installe ensuite tout seul le **HTTPS** (le cadenas). Dans **Domain management**, le statut passe de « Pending DNS verification » à vert.

## Mettre à jour le site plus tard

1. Demande la modification à Claude. Il met à jour l'aperçu et régénère `ibmotion-en-ligne.zip`.
2. Vérifie l'aperçu.
3. Télécharge le zip et **décompresse-le** (double-clic).
4. Sur Netlify, ouvre le projet **stately-rabanadas-861d9c**, va dans l'onglet **Deploys** et glisse le dossier `ibmotion-en-ligne` dans la zone **« Drop new files »**.
5. Au bout de 30 secondes environ, ibmotion.fr est à jour. Si l'ancienne version s'affiche encore, recharge la page avec Cmd + Maj + R.

Chaque dépôt coûte 15 crédits sur les 300 du mois : regroupe plusieurs modifications avant de redéposer.

## À vérifier dans la zone DNS OVH (e-mail Google Workspace)

Pour que contact@ibmotion.fr fonctionne, la zone doit contenir :
- une ligne **MX** vers **smtp.google.com** ;
- une ligne **TXT** qui commence par **google-site-verification=** ;
- idéalement, une ligne **TXT** SPF : `v=spf1 include:_spf.google.com ~all`.

Dans la console Google Workspace, le domaine doit apparaître comme **validé**.

---

## Relier Netlify à GitHub (mises à jour automatiques)

Le site est dans le dépôt privé **ibtissemh67-beep/ibmotion** : le dossier `site/` contient ce qui est en ligne, et `source/` les fichiers de travail.

1. Sur Netlify, ouvre le projet **stately-rabanadas-861d9c**.
2. Va dans **Project configuration**, puis **Build & deploy** et **Continuous deployment**.
3. Clique sur **Link repository** (ou « Link to Git provider »), puis choisis **GitHub**.
4. Une fenêtre GitHub s'ouvre : autorise Netlify. Choisis **Only select repositories**, coche **ibmotion**, puis clique sur **Install / Authorize**.
5. De retour sur Netlify, choisis le dépôt **ibmotion**.
6. Réglages :
   - **Branch to deploy** : `main` ;
   - **Build command** : laisser **vide** ;
   - **Publish directory** : `site` (déjà indiqué dans le fichier `netlify.toml`).
7. Clique sur **Deploy** (ou « Save »). Le premier déploiement depuis GitHub se lance.

Ensuite, chaque modification que Claude envoie sur GitHub se met en ligne toute seule, en environ 1 minute. Plus besoin de glisser de dossier. Chaque mise en ligne coûte toujours 15 crédits.
