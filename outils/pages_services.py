# Génère site/services/*.html : une page statique par service (texte lisible par Google, SANS AUCUN PRIX).
# Relancer après modification du catalogue : python3 outils/pages_services.py
import re, json, os, html, datetime
RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = "https://africansbiz.com"
import glob
sql = "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob(f"{RACINE}/supabase/migrations/*.sql")))
CAT = {}
for m in re.finditer(r"\('([a-z-]+)','(creer|automatiser|gerer|installer|rediger)','((?:[^']|'')*)','((?:[^']|'')*)',\d+,'(\w+)',(null|'[^']*'),'((?:[^']|'')*)'", sql):
    CAT[m.group(1)] = {"famille": m.group(2), "nom": m.group(3).replace("''", "'"), "accroche": m.group(4).replace("''", "'"), "delai": m.group(7).replace("''", "'")}
FAM = {"creer": "Créer", "automatiser": "Automatiser", "gerer": "Gérer et héberger", "installer": "Installer", "rediger": "Rédiger et former"}
# Textes rédigés à la main : pour qui, ce que tu reçois, une question fréquente, mots de la recherche (titre).
T = {
 "site-vitrine": ("Création de site web vitrine à Cotonou",
   "Commerçants, artisans, restaurants, églises, ONG, consultants : toute activité qui veut être trouvée sur Internet et inspirer confiance.",
   ["Un site rapide, lisible sur téléphone, à ton nom de domaine", "Tes pages : accueil, services, galerie, contact…", "Bouton WhatsApp et formulaire de contact", "Les bases du référencement Google (titre, description, plan du site)"],
   ("Puis-je modifier mon site moi-même ?", "Oui : on te montre comment changer tes textes et tes photos, ou on s'en charge avec la maintenance mensuelle.")),
 "boutique": ("Boutique en ligne avec paiement Mobile Money au Bénin",
   "Vendeurs sur WhatsApp ou Facebook qui veulent un vrai catalogue et des commandes payées sans échange d'argent en main propre.",
   ["Catalogue de produits avec photos, catégories et stock", "Paiement Mobile Money (MTN, Moov, Celtiis)", "Suivi des commandes et notifications", "Prise en main expliquée pas à pas"],
   ("Mes clients doivent-ils créer un compte ?", "Non, ils peuvent commander simplement ; le compte reste facultatif pour suivre leurs achats.")),
 "app-android": ("Création d'application Android au Bénin",
   "Entreprises, écoles, associations ou porteurs de projet qui veulent une application pour leurs clients ou leur équipe.",
   ["Une application Android moderne (Kotlin, Material 3)", "Fichier APK prêt à installer ou publication sur le Play Store", "Connexion à une base de données en ligne", "Mises à jour possibles après livraison"],
   ("Faut-il un compte Play Store ?", "Pas obligatoirement : l'application peut être distribuée en fichier APK. Pour le Play Store, on t'accompagne dans l'ouverture du compte.")),
 "robot-whatsapp": ("Robot WhatsApp pour entreprise (chatbot) au Bénin",
   "Boutiques, restaurants, services clients débordés : tous ceux qui reçoivent les mêmes questions chaque jour sur WhatsApp.",
   ["Réponses automatiques aux questions fréquentes, 24 h/24", "Prise de commandes et de rendez-vous", "Rapports envoyés à l'administrateur", "Réglages expliqués pour le faire évoluer"],
   ("Faut-il un numéro dédié ?", "C'est conseillé : un numéro réservé au robot évite de mélanger tes conversations personnelles et celles des clients.")),
 "robot-telegram": ("Robot Telegram sur mesure",
   "Communautés, groupes de formation, vendeurs et équipes qui utilisent Telegram et veulent automatiser leurs tâches.",
   ["Menus à boutons faciles à utiliser", "Commandes réservées à l'administrateur", "Alertes et messages en temps réel", "Hébergement et mise en route"],
   ("Le robot peut-il gérer un groupe ou un canal ?", "Oui : publication automatique, accueil des nouveaux membres et modération simple.")),
 "chaine-video": ("Chaîne de production vidéo automatique (TikTok, YouTube, Facebook)",
   "Créateurs, marques et pages qui veulent publier chaque jour sans passer leurs journées au montage.",
   ["Vidéos générées automatiquement à partir de ton thème", "Voix off, sous-titres et musique", "Publication programmée sur tes réseaux", "Rapport de ce qui a été publié"],
   ("Combien de vidéos par jour ?", "Selon ton besoin : d'une vidéo par jour à plusieurs, sur un ou plusieurs comptes.")),
 "automatisation": ("Automatisation Make : connecter tes outils",
   "Petites entreprises qui recopient les mêmes informations entre formulaires, tableurs, WhatsApp et emails.",
   ["Scénarios Make qui relient tes outils", "Formulaires, Google Sheets, emails, WhatsApp…", "Tests sur tes vraies données", "Explication pour les faire évoluer"],
   ("Dois-je payer Make ?", "Le plan gratuit de Make suffit souvent pour démarrer ; on te dit honnêtement si un abonnement devient utile.")),
 "collecte": ("Collecte de données et tableau de bord",
   "Gérants, commerciaux et organisations qui veulent suivre leurs chiffres sans tout ressaisir à la main.",
   ["Récupération automatique de tes données", "Tableau de bord clair, lisible sur téléphone", "Mises à jour régulières", "Alertes quand un chiffre sort de l'ordinaire"],
   ("Quelles sources de données ?", "Sites web, tableurs, formulaires, applications : on regarde avec toi ce qui est possible et autorisé.")),
 "hebergement": ("Mise en ligne et hébergement de site ou d'application",
   "Ceux qui ont déjà un projet (site, application, base de données) mais ne savent pas comment le mettre en ligne.",
   ["Achat ou configuration du nom de domaine", "Serveur ou hébergement adapté", "Base de données Supabase", "Certificat de sécurité (https)"],
   ("Mon projet a été fait par quelqu'un d'autre, c'est possible ?", "Oui, on reprend ton projet existant et on le met en ligne proprement.")),
 "maintenance": ("Maintenance mensuelle de site et d'application",
   "Propriétaires de site ou d'application qui veulent que tout reste à jour, sauvegardé et en état de marche.",
   ["Mises à jour et sauvegardes", "Corrections de pannes", "Petites évolutions chaque mois", "Un interlocuteur joignable dans le chat"],
   ("Puis-je arrêter quand je veux ?", "Oui, la maintenance est mensuelle et sans engagement de longue durée.")),
 "app-gestion": ("Application de gestion d'entreprise (stock, équipes, rapports)",
   "Entreprises, ateliers et services techniques qui gèrent encore leur stock, leurs équipes ou leurs interventions sur papier.",
   ["Gestion du stock, des équipes ou des interventions", "Rapports automatiques sur WhatsApp", "Accès par rôle (gérant, employé)", "Application Android et accès web"],
   ("L'application peut-elle évoluer ?", "Oui : on commence par l'essentiel, puis on ajoute les modules dont tu as besoin.")),
 "claude-code": ("Installation de Claude Code sur Android (Termux)",
   "Développeurs et curieux qui veulent coder avec une IA depuis leur téléphone Android, sans ordinateur.",
   ["Installation guidée à distance dans Termux", "Configuration prête à l'emploi", "Premiers pas expliqués", "Abonnement Claude à ta charge"],
   ("Mon téléphone est-il compatible ?", "La plupart des Android récents le sont ; indique ton modèle et ta version d'Android dans la commande.")),
 "opencode": ("Installation d'OpenCode avec une IA gratuite sur Android (Termux)",
   "Développeurs, étudiants et curieux qui veulent un agent IA de programmation sur leur téléphone, sans payer d'abonnement.",
   ["Installation guidée à distance d'OpenCode dans Termux", "Branchement sur des modèles IA gratuits (Kimi, Qwen, Nemotron…)", "Configuration prête à l'emploi", "Premiers pas expliqués"],
   ("L'IA est-elle vraiment gratuite ?", "Oui : on la branche sur des fournisseurs qui offrent un accès gratuit, avec des limites d'utilisation raisonnables. Aucun abonnement n'est nécessaire.")),
 "antigravity": ("Installation d'Antigravity CLI (Google) sur Android",
   "Ceux qui veulent utiliser l'agent de programmation de Google depuis leur téléphone avec leur compte Google.",
   ["Installation de l'agent dans Termux", "Connexion à ton compte Google", "Configuration et premiers essais", "Conseils d'utilisation"],
   ("Faut-il un ordinateur ?", "Non, tout se fait sur ton téléphone Android.")),
 "assistant-ia": ("Assistant IA connecté à Telegram et à tes outils",
   "Entrepreneurs et équipes qui veulent un assistant IA qui travaille pour eux depuis le téléphone.",
   ["Assistant IA sur ton téléphone", "Relié à Telegram et à tes outils", "Tâches automatiques (résumés, rappels, recherches)", "Réglages adaptés à ton activité"],
   ("Mes données sont-elles protégées ?", "On configure l'assistant sur tes propres comptes et on t'explique ce qui est partagé.")),
 "acces-vps": ("Accès à ton serveur (VPS) depuis ton téléphone",
   "Développeurs et administrateurs qui veulent gérer leur serveur depuis Android en toute sécurité.",
   ["Accès SSH sécurisé par clé", "Raccourcis prêts dans Termux", "Vérification de la sécurité de base", "Explications pas à pas"],
   ("Quel type de serveur ?", "VPS Linux, serveur dédié ou Raspberry Pi : précise-le dans ta commande.")),
 "dossier-projet": ("Rédaction de dossier de projet ou de candidature",
   "Porteurs de projet, étudiants et associations qui répondent à un concours, un appel à projets ou une demande de financement.",
   ["Dossier clair, structuré et convaincant", "Respect du format demandé par l'organisme", "Relecture et corrections", "Livraison avant ta date limite"],
   ("En combien de temps ?", "En général 3 à 7 jours : indique ta date limite dès la commande.")),
 "plateforme-ecole": ("Plateforme numérique pour école et étudiants",
   "Écoles, centres de formation et associations d'étudiants qui veulent partager cours, épreuves et projets.",
   ["Banque d'épreuves et de cours", "Challenges et suivi des progrès", "Portfolios des étudiants", "Accès sécurisé pour l'établissement"],
   ("La plateforme marche-t-elle sur téléphone ?", "Oui, elle est pensée d'abord pour le téléphone."))}
assert set(T) == set(CAT), set(CAT) ^ set(T)
CSS = """:root{--bleu:#23306E;--or:#E2B65A;--fond:#F6F4EE;--texte:#1d2333}*{box-sizing:border-box}body{margin:0;font-family:"Roboto Flex",system-ui,sans-serif;color:var(--texte);background:var(--fond);line-height:1.6}
header,footer{background:var(--bleu);color:#fff}header .w,footer .w{display:flex;justify-content:space-between;align-items:center;gap:12px}.w{max-width:780px;margin:0 auto;padding:16px 20px}
a{color:var(--bleu)}header a{color:#fff;text-decoration:none;font-weight:700}header b,footer b{color:var(--or)}h1{font-family:"Bricolage Grotesque",system-ui,sans-serif;font-size:clamp(28px,6vw,40px);line-height:1.15;margin:28px 0 8px;color:var(--bleu)}
h2{font-family:"Bricolage Grotesque",system-ui,sans-serif;color:var(--bleu);margin-top:32px}.acc{font-size:19px}.carte{background:#fff;border-radius:16px;padding:18px 20px;margin:16px 0;box-shadow:0 1px 3px #0001}
ul{padding-left:22px}li{margin:6px 0}.btn{display:inline-block;background:var(--bleu);color:#fff;text-decoration:none;padding:14px 22px;border-radius:12px;font-weight:700;margin:12px 0}.btn:hover{background:#1a245a}
.fil{font-size:14px;margin-top:16px}.liste a{display:block;padding:12px 0;border-bottom:1px solid #0001;text-decoration:none}.liste small{display:block;color:#555}footer{margin-top:40px;font-size:14px}footer a{color:#fff}"""
def page(titre, desc, url, corps, ld):
    return f"""<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titre)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{B}{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><meta property="og:type" content="website"><meta property="og:site_name" content="AfricansBiz">
<meta property="og:title" content="{html.escape(titre)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{B}{url}"><meta property="og:image" content="{B}/partage.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><style>{CSS}</style>
<header><div class="w"><a href="/">Africans<b>Biz</b></a><a href="/services/">Tous les services</a></div></header>
<main class="w">{corps}</main>
<footer><div class="w"><span>Africans<b>Biz</b> — atelier numérique à Cotonou, Bénin · <a href="mailto:contact@africansbiz.com">contact@africansbiz.com</a></span><a href="/conditions.html">Conditions</a></div></footer></html>
"""
os.makedirs(f"{RACINE}/site/services", exist_ok=True)
ETAPES = ["<b>Commande</b> : choisis le service et décris ton besoin en quelques lignes.", "<b>Devis et paiement</b> : tu reçois un devis sous 24 h et tu payes sur ton téléphone avec MTN, Moov ou Celtiis.",
          "<b>Suivi</b> : chaque étape s'affiche sur ton bordereau ; tu poses tes questions dans le chat privé.", "<b>Livraison</b> : tu reçois ton travail, tu le testes et tu valides la livraison."]
liens = []
for k, c in CAT.items():
    titre_h1, pourqui, recu, (q, r) = T[k]
    url = f"/services/{k}.html"; titre = f"{titre_h1} | AfricansBiz"
    desc = f"{c['accroche']} AfricansBiz, atelier numérique à Cotonou : devis sous 24 h, suivi de commande, chat privé et paiement Mobile Money."
    autres = [x for x in CAT if CAT[x]["famille"] == c["famille"] and x != k][:3]
    corps = f"""<p class="fil"><a href="/">Accueil</a> › <a href="/services/">Services</a> › {html.escape(c['nom'])}</p>
<h1>{html.escape(titre_h1)}</h1><p class="acc">{html.escape(c['accroche'])}</p>
<a class="btn" href="/#services">Commander ce service</a>
<div class="carte"><h2 style="margin-top:0">Pour qui ?</h2><p>{html.escape(pourqui)}</p></div>
<h2>Ce que tu reçois</h2><ul>{''.join(f'<li>{html.escape(x)}</li>' for x in recu)}</ul>
<p><b>Délai indicatif :</b> {html.escape(c['delai'])}.</p>
<h2>Comment ça marche</h2><ol>{''.join(f'<li>{e}</li>' for e in ETAPES)}</ol>
<h2>Question fréquente</h2><div class="carte"><p><b>{html.escape(q)}</b></p><p>{html.escape(r)}</p></div>
<p>AfricansBiz est basé à Cotonou et travaille avec des clients partout au Bénin et en Afrique de l'Ouest, entièrement à distance.</p>
<a class="btn" href="/#services">Commander sur AfricansBiz</a>
{('<h2>Services proches</h2><div class="liste">' + ''.join(f'<a href="/services/{x}.html">{html.escape(CAT[x]["nom"])}<small>{html.escape(CAT[x]["accroche"])}</small></a>' for x in autres) + '</div>') if autres else ''}"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": c["nom"], "description": c["accroche"], "serviceType": titre_h1, "url": B + url,
         "provider": {"@type": "Organization", "name": "AfricansBiz", "url": B + "/", "address": {"@type": "PostalAddress", "addressLocality": "Cotonou", "addressCountry": "BJ"}},
         "areaServed": {"@type": "Country", "name": "Bénin"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}}]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": B + "/"}, {"@type": "ListItem", "position": 2, "name": "Services", "item": B + "/services/"}, {"@type": "ListItem", "position": 3, "name": c["nom"], "item": B + url}]}]}
    contenu = page(titre, desc, url, corps, ld)
    assert not re.search(r"\bF\s?CFA\b|XOF|\d[\d\s.]{3,}\s?(F|francs)", contenu), f"prix dans {k}"
    open(f"{RACINE}/site{url}", "w", encoding="utf-8").write(contenu); liens.append((k, c))
corps = '<p class="fil"><a href="/">Accueil</a> › Services</p><h1>Les services d\'AfricansBiz</h1><p class="acc">Sites web, applications Android, robots WhatsApp et Telegram, automatisations, chaînes vidéo et installations d\'outils IA. Atelier numérique basé à Cotonou (Bénin).</p>'
for f in FAM:
    grp = [(k, c) for k, c in liens if c["famille"] == f]
    if grp: corps += f"<h2>{FAM[f]}</h2><div class='liste'>" + "".join(f'<a href="/services/{k}.html">{html.escape(c["nom"])}<small>{html.escape(c["accroche"])}</small></a>' for k, c in grp) + "</div>"
corps += '<a class="btn" href="/#services">Commander sur AfricansBiz</a>'
ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Services AfricansBiz", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{B}/services/{k}.html", "name": c["nom"]} for i, (k, c) in enumerate(liens)]}
open(f"{RACINE}/site/services/index.html", "w", encoding="utf-8").write(page("Services AfricansBiz : sites web, applications, robots WhatsApp à Cotonou", "Tous les services d'AfricansBiz, atelier numérique à Cotonou : sites web, boutiques, applications Android, robots WhatsApp et Telegram, automatisations et chaînes vidéo.", "/services/", corps, ld))
# plan du site
d = datetime.date.today().isoformat()
pages = [("/", "1.0", "weekly"), ("/services/", "0.9", "weekly")] + [(f"/services/{k}.html", "0.8", "monthly") for k, _ in liens] + [("/app/", "0.6", "monthly"), ("/conditions.html", "0.3", "yearly"), ("/confidentialite.html", "0.3", "yearly")]
open(f"{RACINE}/site/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{B}{p}</loc><lastmod>{d}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority></url>\n" for p, pr, c in pages) + "</urlset>\n")
print(len(liens), "pages services + index ; sitemap", len(pages), "URL")
