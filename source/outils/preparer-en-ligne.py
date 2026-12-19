# Prépare le dossier à déposer sur Netlify à partir des fichiers de l'aperçu.
import os,re,shutil
base=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out=os.path.join(base,'ibmotion-en-ligne')
shutil.rmtree(out,ignore_errors=True);os.makedirs(out)
shutil.copytree(os.path.join(base,'outils','fonts'),os.path.join(out,'fonts'))
shutil.copy(os.path.join(base,'outils','fonts.css'),out)
FAV='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#E8175D"/><ellipse cx="20" cy="18" rx="7" ry="4" fill="#fff" opacity=".5" transform="rotate(-30 20 18)"/><ellipse cx="25" cy="31" rx="6" ry="8" fill="#fff"/><ellipse cx="41" cy="31" rx="6" ry="8" fill="#fff"/><circle cx="26" cy="34" r="3.4" fill="#3A0D2B"/><circle cx="42" cy="34" r="3.4" fill="#3A0D2B"/><path d="M26 45q6 5 12 0" stroke="#3A0D2B" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>'
open(os.path.join(out,'favicon.svg'),'w').write(FAV)
# Image d'aperçu de partage (générée par outils/og-image.html, voir README)
shutil.copy(os.path.join(base,'outils','og-image.png'),out)
gf=re.compile(r'<link rel="preconnect" href="https://fonts.googleapis.com">\n?|<link rel="stylesheet" href="https://fonts.googleapis.com/[^"]*">')
for n in ['index.html','mentions-legales.html','confidentialite.html']:
    s=open(os.path.join(base,n)).read()
    s=gf.sub('',s)
    s=s.replace('</title>','</title>\n<link rel="stylesheet" href="fonts.css">\n<link rel="icon" href="favicon.svg" type="image/svg+xml">',1)
    s=re.sub(r'<meta name="claude:search"[^>]*>\n?','',s)
    if n=='index.html':
        s=s.replace('<title>Site vitrine ibMotion</title>','<title>ibmotion | QG Créateur : mets de l\'ordre dans ton activité de créateur</title>\n<meta name="description" content="IBMOTION aide les créatrices et créateurs de contenu à ranger, trier et clarifier leur activité : marques, contenus et paiements suivis dans leurs propres outils, avec une vue de la semaine. Coordination d\'événements sur devis.">\n<link rel="canonical" href="https://ibmotion.fr/">\n<meta property="og:title" content="Mets de l\'ordre dans ton activité de créateur">\n<meta property="og:description" content="On organise avec toi tes contacts de marques, ton planning de contenu et tes paiements. Tu sais quoi traiter cette semaine et tu gardes la main.">\n<meta property="og:url" content="https://ibmotion.fr/">\n<meta property="og:type" content="website">\n<meta property="og:locale" content="fr_FR">\n<meta property="og:site_name" content="ibmotion">\n<meta property="og:image" content="https://ibmotion.fr/og-image.png">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="Aperçu fictif de la vue Cette semaine du QG Créateur">\n<meta name="twitter:card" content="summary_large_image">')
        s=s.replace("document.title='Site vitrine ibMotion'","document.title='ibmotion | QG Créateur : mets de l\\'ordre dans ton activité de créateur'")
        s=s.replace("document.title=s.t+' · ibMotion'","document.title=s.t+' | ibmotion'")
    open(os.path.join(out,n),'w').write(s)
shutil.make_archive(out,'zip',out)
print('ok',out)

# Sécurité : en-têtes HTTP lus par Netlify (fichier _headers)
import hashlib,base64
hashes=set()
for n in ['index.html','mentions-legales.html','confidentialite.html']:
    for js in re.findall(r'<script>(.*?)</script>',open(os.path.join(out,n)).read(),re.S):
        hashes.add("'sha256-"+base64.b64encode(hashlib.sha256(js.encode()).digest()).decode()+"'")
csp=("default-src 'self'; script-src 'self' "+' '.join(sorted(hashes))+"; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; "
     "connect-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'self'; object-src 'none'; upgrade-insecure-requests")
open(os.path.join(out,'_headers'),'w').write(f"""/*
  Content-Security-Policy: {csp}
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
  Cross-Origin-Opener-Policy: same-origin
""")
shutil.make_archive(out,'zip',out)
print('headers ok',len(hashes))

# Référencement : robots.txt et sitemap.xml
open(os.path.join(out,'robots.txt'),'w').write("User-agent: *\nAllow: /\n\nSitemap: https://ibmotion.fr/sitemap.xml\n")
urls=['https://ibmotion.fr/','https://ibmotion.fr/mentions-legales.html','https://ibmotion.fr/confidentialite.html']
open(os.path.join(out,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls)+'</urlset>\n')
shutil.make_archive(out,'zip',out)
print('seo ok')
