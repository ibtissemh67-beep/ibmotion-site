import sys
out=sys.argv[1]
T='<mark>À COMPLÉTER : {}</mark>'
head='''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | ibmotion</title>
<meta name="robots" content="noindex">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Fraunces:ital,wght@1,600;1,800&family=Unbounded:wght@500;700;800&display=swap">
<style>
:root{{color-scheme:light}}*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:#fff;color:#3A0D2B;font:17px/1.6 'DM Sans',system-ui,sans-serif}}
header{{background:#E8175D;color:#fff;padding:clamp(32px,6vw,72px) max(5vw,16px)}}
header a{{color:#fff;font-weight:700;text-decoration:none;display:inline-block;min-height:44px}}
h1{{font:800 clamp(32px,5vw,52px)/1.05 'Unbounded',sans-serif;letter-spacing:-.03em;margin:12px 0 0}}
main{{max-width:820px;margin:0 auto;padding:clamp(32px,5vw,64px) max(5vw,16px)}}
h2{{font:700 22px/1.2 'Unbounded',sans-serif;letter-spacing:-.02em;margin:40px 0 12px;color:#E8175D}}
a{{color:#E8175D}}
mark{{background:#FFC72C;color:#3A0D2B;padding:2px 6px;border-radius:6px;font-weight:700}}
footer{{background:#3A0D2B;color:#f3dbe6;padding:28px max(5vw,16px);font-size:14px;display:flex;flex-wrap:wrap;gap:8px 28px}}footer a{{color:#fff}}
</style>
</head>
<body>
<header><a href="index.html">Retour au site</a><h1>{title}</h1></header>
<main>
'''
foot='''</main>
<footer><span>© 2026 ibmotion</span><a href="mentions-legales.html">Mentions légales</a><a href="confidentialite.html">Politique de confidentialité</a></footer>
</body>
</html>
'''
ml=f'''<p>Dernière mise à jour : décembre 2026.</p>
<h2>Éditeur du site</h2>
<p>Le site ibmotion.fr est édité par <strong>Ibtissem Hadjadji</strong>, entrepreneur individuel (micro-entreprise), sous le nom commercial <strong>IBMOTION</strong>.<br>
Adresse : 136 boulevard Maxime Gorki, 94800 Villejuif<br>
SIRET : en cours d'attribution<br>
Immatriculation au Registre national des entreprises (RNE).<br>
E-mail : <a href="mailto:contact@ibmotion.fr">contact@ibmotion.fr</a><br>
Téléphone : 06 36 15 07 88</p>
<h2>Directrice de la publication</h2>
<p>Ibtissem Hadjadji.</p>
<h2>Hébergement</h2>
<p>Netlify, Inc., 101 2nd Street, San Francisco, CA 94105, États-Unis. Contact : <a href="https://www.netlify.com/support/">netlify.com/support</a>.</p>
<h2>Propriété intellectuelle</h2>
<p>L'ensemble de ce site est protégé par le droit d'auteur (articles L.111-1 et suivants du Code de la propriété intellectuelle) : textes, logo ibmotion, mascotte ibé et ses expressions, illustrations, animations, identité visuelle et mise en page. Ces éléments sont la propriété exclusive d'Ibtissem Hadjadji.</p>
<p>Toute reproduction, représentation, adaptation ou réutilisation, totale ou partielle, sans autorisation écrite préalable est interdite et constitue une contrefaçon (articles L.335-2 et suivants du Code de la propriété intellectuelle).</p>
<h2>Liens vers d'autres sites</h2>
<p>Ce site contient des liens vers Instagram et LinkedIn. ibmotion n'est pas responsable du contenu de ces sites ni de leur façon de traiter vos données.</p>
<h2>Contact</h2>
<p>Pour toute question sur ce site : <a href="mailto:contact@ibmotion.fr">contact@ibmotion.fr</a>.</p>
'''
pc=f'''<p>Dernière mise à jour : décembre 2026.</p>
<p>Cette page explique, simplement, ce que nous faisons de vos informations quand vous nous contactez.</p>
<h2>Qui est responsable de vos données ?</h2>
<p>Ibtissem Hadjadji, entrepreneur individuel (ibmotion). Contact : <a href="mailto:contact@ibmotion.fr">contact@ibmotion.fr</a>.</p>
<h2>Quelles données, et pourquoi ?</h2>
<p>Quand vous remplissez le formulaire de contact, nous recevons : votre profil (créateur, commerçant…), votre nom, votre activité, votre e-mail, les services qui vous intéressent et votre message.</p>
<p>Ces informations servent uniquement à répondre à votre demande et, si vous le souhaitez, à vous envoyer un devis. Elles ne sont ni vendues, ni louées, ni utilisées pour de la publicité.</p>
<p>Base légale : votre demande de contact et les échanges avant un éventuel contrat (article 6.1.b du RGPD).</p>
<h2>La newsletter</h2>
<p>Si vous vous inscrivez à la newsletter, nous recevons uniquement votre adresse e-mail. Elle sert à vous envoyer nos actualités sur les formations et ateliers IA, au plus une fois par mois.</p>
<p>Base légale : votre consentement (article 6.1.a du RGPD), donné en cochant la case prévue. Chaque e-mail contient un lien de désinscription, et vous pouvez aussi écrire à <a href="mailto:contact@ibmotion.fr">contact@ibmotion.fr</a>. Votre adresse est conservée jusqu'à votre désinscription, puis supprimée.</p>
<h2>Qui y a accès ?</h2>
<p>Seule Ibtissem Hadjadji lit vos messages. Pour fonctionner, le site s'appuie sur deux prestataires :</p>
<ul>
<li><strong>Netlify, Inc.</strong> (États-Unis) héberge le site et reçoit les messages du formulaire. Netlify adhère au cadre de protection des données UE–États-Unis (Data Privacy Framework).</li>
<li><strong>Google Workspace</strong> (Google Ireland Ltd) gère notre messagerie contact@ibmotion.fr.</li>
</ul>
<h2>Combien de temps ?</h2>
<p>Vos messages sont conservés au maximum 3 ans après notre dernier échange, puis supprimés. Si vous devenez client, les documents comptables (devis, factures) sont conservés 10 ans, comme la loi l'exige.</p>
<h2>Cookies et statistiques</h2>
<p>Ce site n'utilise aucun cookie publicitaire ni outil de mesure d'audience. Il garde seulement, dans votre navigateur, le fait que vous avez déjà fermé la fenêtre de newsletter, pour ne pas vous la montrer à chaque visite. Les polices de caractères sont hébergées sur le site lui-même : aucune donnée n'est envoyée à Google Fonts.</p>
<h2>Vos droits</h2>
<p>Vous pouvez à tout moment demander à consulter, corriger ou supprimer vos données, ou vous opposer à leur utilisation. Écrivez simplement à <a href="mailto:contact@ibmotion.fr">contact@ibmotion.fr</a> : nous répondons sous un mois au plus tard.</p>
<p>Si vous estimez que vos droits ne sont pas respectés, vous pouvez adresser une réclamation à la CNIL : <a href="https://www.cnil.fr/fr/plaintes">cnil.fr/fr/plaintes</a>.</p>
'''
open(out+'/mentions-legales.html','w').write(head.format(title='Mentions légales')+ml+foot)
open(out+'/confidentialite.html','w').write(head.format(title='Politique de confidentialité')+pc+foot)
