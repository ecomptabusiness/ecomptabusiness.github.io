"""Génère le blog statique d'ecompta.pro : blog/index.html, blog/<slug>.html et sitemap.xml.
Usage : python3 _blog/build.py   (depuis la racine du dépôt)
Ajouter un article = ajouter un dict dans ARTICLES (le plus récent en premier)."""
import os, re, json, html, datetime
from articles import ARTICLES

SITE = 'https://ecompta.pro'
TODAY = datetime.date.today().isoformat()
CSS = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0b1330);--ink:light-dark(#0f1d47,#e8edfb);--soft:light-dark(#4a5677,#a9b4d3);--line:light-dark(#e3e8f3,#22305c);--band:light-dark(#f3f6fc,#0f1a3d);--blue:light-dark(#2563eb,#5b8cff);--card:light-dark(#ffffff,#121f48);--tag:light-dark(#e8efff,#1a2a5e)}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.7 Inter,system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:var(--blue)}
.nav{border-bottom:1px solid var(--line);background:var(--bg)}
.nav .in,.main,.foot .in{max-width:780px;margin:0 auto;padding-inline:max(5vw,16px)}
.nav .in{display:flex;align-items:center;gap:16px;min-height:64px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:10px;font:800 18px Manrope,Inter,sans-serif;text-decoration:none;color:var(--ink)}
.logo i{width:34px;height:34px;border-radius:9px;background:linear-gradient(150deg,#4aa3ff,#1d5fe0);display:grid;place-items:center;color:#fff;font-style:normal;font-size:20px}
.nav nav{margin-left:auto;display:flex;gap:14px}.nav nav a{color:var(--soft);text-decoration:none;font-weight:500;font-size:15px}
.main{padding-block:36px 56px}
h1,h2,h3{font-family:Manrope,Inter,sans-serif;letter-spacing:-.02em;line-height:1.15;text-wrap:balance}
h1{font-size:clamp(30px,5vw,42px);margin:8px 0 12px}h2{font-size:24px;margin:36px 0 10px}h3{font-size:19px;margin:24px 0 6px}
.meta{color:var(--soft);font-size:15px}.tag{display:inline-block;background:var(--tag);color:var(--blue);font-weight:600;font-size:13px;padding:3px 10px;border-radius:99px}
.lead{font-size:19px;color:var(--soft)}
table{width:100%;border-collapse:collapse;margin:16px 0;font-size:16px;display:block;overflow-x:auto}
th,td{border:1px solid var(--line);padding:9px 12px;text-align:left;vertical-align:top}th{background:var(--band)}
td.n{text-align:right;white-space:nowrap}
.box{background:var(--band);border-left:4px solid var(--blue);border-radius:10px;padding:14px 18px;margin:20px 0}
.box p{margin:0}
.cta{margin-top:40px;padding:22px;border:1px solid var(--line);border-radius:14px;background:var(--card)}
.cta p{margin:0 0 8px}
.list{list-style:none;padding:0;margin:24px 0 0;display:grid;gap:16px}
.list li{border:1px solid var(--line);border-radius:14px;padding:18px 20px;background:var(--card)}
.list h2{font-size:21px;margin:8px 0 6px}.list h2 a{color:var(--ink);text-decoration:none}.list p{margin:0;color:var(--soft)}
.crumb{font-size:14px;color:var(--soft)}.crumb a{color:var(--soft)}
.foot{border-top:1px solid var(--line);color:var(--soft);font-size:14px}.foot .in{padding-block:22px;display:flex;gap:16px;flex-wrap:wrap;justify-content:space-between}
.foot a{color:var(--soft)}
"""
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">')

def e(s): return html.escape(s, quote=True)

def nb(s):
    """Espaces insécables dans les montants (50 000 DH, 20 %) pour éviter les coupures."""
    s = re.sub(r'(\d) (?=\d{3}\b)', '\\1\u00a0', s)
    return re.sub(r'(\d) (%|DH|MDH|jours|ans)\b', '\\1\u00a0\\2', s)

def page(title, desc, url, body, ld, og_type='website'):
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="fr_MA">
<meta property="og:site_name" content="eCompta Business">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{FONTS}
<style>{CSS}</style>
</head>
<body>
<header class="nav"><div class="in"><a class="logo" href="/"><i>e</i>eCompta Business</a>
<nav aria-label="Menu"><a href="/blog/">Blog</a><a href="/#produits">Logiciels</a><a href="/#contact">Contact</a></nav></div></header>
<main class="main">
{nb(body)}
</main>
<footer class="foot"><div class="in"><span>© 2026 eCompta Business · Comptabilité et fiscalité au Maroc</span><a href="/confidentialite.html">Politique de confidentialité</a></div></footer>
</body>
</html>
"""

def fr_date(d):
    m = ['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
    y, mo, da = map(int, d.split('-')); return f"{da} {m[mo-1]} {y}"

CTA = """<div class="cta"><p><strong>Vous préparez vos déclarations de TVA ?</strong></p>
<p>eCompta TVA prépare la déclaration, le relevé EDI des déductions et les contrôles avant dépôt sur Simpl-TVA.</p>
<a href="/#produits">Découvrir le logiciel</a></div>"""

def build():
    os.makedirs('blog', exist_ok=True)
    org = {"@type": "Organization", "name": "eCompta Business", "url": SITE + "/"}
    for a in ARTICLES:
        url = f"{SITE}/blog/{a['slug']}.html"
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": a['titre'], "description": a['description'],
              "datePublished": a['date'], "dateModified": a.get('maj', a['date']), "inLanguage": "fr-MA",
              "author": org, "publisher": org, "mainEntityOfPage": url, "image": SITE + "/og-image.jpg"}
        body = (f'<p class="crumb"><a href="/">Accueil</a> › <a href="/blog/">Blog</a></p>'
                f'<span class="tag">{e(a["categorie"])}</span><h1>{e(a["titre"])}</h1>'
                f'<p class="meta">Publié le {fr_date(a["date"])}</p>'
                f'<p class="lead">{a["chapo"]}</p>{a["corps"]}{CTA}')
        open(f"blog/{a['slug']}.html", 'w').write(page(a['titre_seo'], a['description'], url, body, ld, 'article'))
    items = ''.join(f'<li><span class="tag">{e(a["categorie"])}</span><h2><a href="/blog/{a["slug"]}.html">{e(a["titre"])}</a></h2>'
                    f'<p>{e(a["description"])}</p></li>' for a in ARTICLES)
    body = ('<h1>Blog comptabilité et fiscalité au Maroc</h1>'
            '<p class="lead">Fiches pratiques, calendrier fiscal et nouveautés de la loi de finances pour les comptables, fiduciaires et gérants.</p>'
            f'<ul class="list">{items}</ul>')
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Blog eCompta Business", "url": SITE + "/blog/", "publisher": org}
    open('blog/index.html', 'w').write(page('Blog comptabilité et fiscalité au Maroc | eCompta Business',
        'Fiches pratiques de comptabilité (PCM), TVA, IR, IS, délais de paiement et loi de finances au Maroc.', SITE + '/blog/', body, ld))
    urls = [(SITE + '/', '1.0'), (SITE + '/blog/', '0.8')] + [(f"{SITE}/blog/{a['slug']}.html", '0.7') for a in ARTICLES] + [(SITE + '/confidentialite.html', '0.3')]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += ''.join(f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n' for u, p in urls) + '</urlset>\n'
    open('sitemap.xml', 'w').write(sm)
    print(len(ARTICLES), 'articles')

if __name__ == '__main__':
    build()
