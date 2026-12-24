"""SEO and content pass over the built True Part Fabrication site (Dec 24, 2026).
Usage: python3 seo_pass.py SITE_DIR
Idempotent: pages already processed (marked <!--seo-1224-->) are skipped for content insertion.
"""
import os, re, sys, json, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import PAGES, NEW_PAGES, TITLES, H1, GLOSSARY
from PIL import Image

S = os.path.abspath(sys.argv[1])
BASE = "https://truepart-fabrication.onrender.com"
TODAY = "2026-12-24"
MARK = "<!--seo-1224-->"
changed = set()

def fp(p): return os.path.join(S, p, "index.html") if p else os.path.join(S, "index.html")
def rd(p): return open(fp(p), encoding="utf-8").read()
def wr(p, h):
    os.makedirs(os.path.dirname(fp(p)), exist_ok=True)
    open(fp(p), "w", encoding="utf-8").write(h); changed.add(p)
def R(p): return "../" * p.count("/")
def esc(t): return H.escape(t, quote=True)
def strip(t): return re.sub(r"<[^>]+>", "", t)
def sub1(pat, rep, h, flags=0):
    n = re.subn(pat, lambda m: rep, h, count=1, flags=flags)
    return n[0]

def set_meta(h, title=None, desc=None):
    if title:
        h = sub1(r"<title>.*?</title>", f"<title>{esc(title)}</title>", h, re.S)
        h = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(title)}">', h)
    if desc:
        h = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', h)
        h = sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(desc)}">', h)
    return h

def faq_html(p, faq):
    r = R(p); items = []
    for q, a in faq:
        a = a.replace("{R}", r)
        qid = "q-" + re.sub(r"[^a-z0-9]+", "-", q.lower()).strip("-")[:60]
        items.append(f'<details id="{qid}"><summary>{esc(q)}</summary><div class="a"><p>{a}</p></div></details>')
    return ('<section class="sec" aria-labelledby="faq-h"><div class="head" style="margin-bottom:18px"><div class="label">FAQ</div>'
            '<h2 id="faq-h">Common questions</h2></div><div class="faq" style="padding:0">' + "".join(items) + "</div></section>")

def faq_ld(faq):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a.replace("{R}", ""))}} for q, a in faq]},
        ensure_ascii=False).replace("</", "<\\/") + "</script>"

def sections_html(p, secs):
    r = R(p); out = []
    for i, (h2, body) in enumerate(secs):
        sid = f"more-{i}"
        out.append(f'<section class="sec" aria-labelledby="{sid}"><div class="prose" style="padding-block:8px 0;max-width:72ch">'
                   f'<h2 id="{sid}" style="font-size:1.5rem;margin-top:0">{h2}</h2>{body.replace("{R}", r)}</div></section>')
    return "".join(out)

def add_content(p, h, cfg):
    if MARK in h: return h
    inner = sections_html(p, cfg.get("sections", [])) + (faq_html(p, cfg["faq"]) if cfg.get("faq") else "")
    anchors = [m.start() for m in re.finditer(r'<section class="sec"[^>]*>\s*<div class="head"[^>]*>\s*<div class="label">(?:Popular parts|Related|Other services)', h)]
    if anchors:
        i = min(anchors); block = MARK + inner
    else:
        block = MARK + '<div class="wrap" style="padding-block:24px 64px">' + inner + "</div>"
        i = h.find('<div class="cta-band">')
        if i < 0: i = h.find("</main>")
    h = h[:i] + block + h[i:]
    if cfg.get("faq") and '"FAQPage"' not in h:
        h = h.replace("</head>", faq_ld(cfg["faq"]) + "\n</head>", 1)
    return h

# ---------- 1. existing pages: titles, descriptions, H1s, content ----------
for p, cfg in PAGES.items():
    h = rd(p)
    h = set_meta(h, cfg.get("title"), cfg.get("desc"))
    if cfg.get("h1"): h = sub1(r"<h1>.*?</h1>", f"<h1>{cfg['h1']}</h1>", h, re.S)
    h = add_content(p, h, cfg)
    wr(p, h)
for p, (t, d) in TITLES.items():
    if os.path.exists(fp(p)): wr(p, set_meta(rd(p), t, d))
for p, x in H1.items():
    wr(p, sub1(r"<h1>.*?</h1>", f"<h1>{x}</h1>", rd(p), re.S))

# ---------- 2. heading order: add a hidden h2 before the first h3 group ----------
SKIPS = {"projects/": ('<div class="cards3">', "What each project will show"), "services/": ('<div class="cards2">', "Our services"),
         "process/": ('<ol class="steps">', "The six steps"), "quote/": ('<div class="out" id="q-out"', "Your request"),
         "about/": ('<div class="team">', "Our team")}
for p, (anchor, label) in SKIPS.items():
    h = rd(p); hid = f'<h2 class="sr-only">{label}</h2>'
    if hid not in h and anchor in h: wr(p, h.replace(anchor, hid + anchor, 1))

# ---------- 3. new service pages (cloned from the custom fabrication page) ----------
TPL = rd("services/custom-fabrication/")
SVC_ORDER = ["replacement-parts", "custom-fabrication", "multi-material-parts", "electronics-enclosures", "small-batch-manufacturing",
             "sheet-metal-parts", "custom-printing-branding", "uv-printing", "dtf-transfers"]
SVC_NAMES = {"replacement-parts": ("Replacement parts", "Discontinued, not done."), "custom-fabrication": ("Custom fabrication", "Built to your drawing."),
             "electronics-enclosures": ("Electronics and enclosures", "Housings for what's next."), "small-batch-manufacturing": ("Small-batch runs", "Five or five hundred.")}
for p, c in NEW_PAGES.items(): SVC_NAMES[p.split("/")[1]] = (c["name"], c["tag"])
for p, c in NEW_PAGES.items():
    r = R(p); slug = p.split("/")[1]; url = BASE + "/" + p
    h = TPL
    h = set_meta(h, c["title"], c["desc"])
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', r"\g<1>" + url, h, 1)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', r"\g<1>" + url, h, 1)
    h = re.sub(r'(<meta property="og:image" content=")[^"]*', r"\g<1>" + BASE + "/assets/img/og-image.jpg?v=9", h, 1)
    h = re.sub(r'<meta property="og:image:width"[^>]*><meta property="og:image:height"[^>]*>', '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">', h, 1)
    h = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', r"\g<1>True Part Fabrication", h, 1)
    svc = {"@context": "https://schema.org", "@type": "Service", "name": c["name"], "description": c["desc"], "serviceType": c["name"],
           "provider": {"@id": BASE + "/#business"}, "areaServed": ["Modesto", "Ceres", "Turlock", "Manteca", "Tracy", "Stockton", "Stanislaus County",
           "San Joaquin County", {"@type": "Country", "name": "United States"}], "url": url}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": "Services", "item": BASE + "/services/"},
        {"@type": "ListItem", "position": 3, "name": c["name"], "item": url}]}
    lds = re.findall(r'<script type="application/ld\+json">.*?</script>', h, re.S)
    for old in lds: h = h.replace(old, "")
    ldj = lambda o: '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    h = h.replace("</head>", ldj(svc) + "\n" + ldj(bc) + "\n</head>", 1)
    name_e = esc(c["name"])
    cards = "".join(f'<div class="card"><h3>{esc(t)}</h3><ul>' + "".join(f"<li>{x.replace('{R}', r)}</li>" for x in items) + "</ul></div>" for t, items in c["cards"])
    others = [s for s in SVC_ORDER if s != slug][:6]
    other_html = "".join(f'<a class="card" href="{r}services/{s}/"><div class="k">{esc(SVC_NAMES[s][0])}</div><h3>{esc(SVC_NAMES[s][1])}</h3></a>' for s in others)
    main = (f'<main id="main">\n<div class="page-hero"><div class="wrap">\n<nav class="crumbs" aria-label="Breadcrumb"><a href="{r}">Home</a><span aria-hidden="true">/</span>'
            f'<a href="{r}services/">Services</a><span aria-hidden="true">/</span><span aria-current="page">{name_e}</span></nav>\n'
            f'<h1>{name_e}: <em class="s" style="font-family:var(--f-serif)">{esc(c["tag"])}</em></h1>\n<p class="lead">{c["lead"]}</p>'
            f'<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:26px"><a class="btn" href="{r}quote/">Request a quote <span class="ar">→</span></a>'
            f'<a class="btn ghost" href="{r}pricing/">How pricing works</a></div>\n</div></div>\n<div class="wrap">\n'
            f'<section class="sec" aria-labelledby="svc-what"><h2 id="svc-what" class="sr-only">What we make and how it works</h2><div class="cards3">{cards}</div></section>\n'
            f'<section class="sec"><div class="head" style="margin-bottom:18px"><div class="label">Other services</div></div><div class="cards3">{other_html}</div></section>\n</div>\n'
            '<div class="cta-band"><div class="wrap"><h2>Ready to get a quote?</h2><p>Describe what you need and we\'ll reply with questions or a written quote.</p>'
            f'<a class="btn" href="{r}quote/">Request a quote <span class="ar">→</span></a></div></div>\n</main>')
    h = re.sub(r"<main id=\"main\">.*?</main>", lambda m: main, h, 1, flags=re.S)
    h = add_content(p, h, c)
    wr(p, h)

# ---------- 4. glossary terms ----------
GT = rd("glossary/tpu/")
gl_index = rd("glossary/")
for slug, name, defn, paras, means, svc in GLOSSARY:
    p = f"glossary/{slug}/"; r = R(p); url = BASE + "/" + p
    h = GT
    short = name.split(' (')[0]
    if not short.split()[0].isupper(): short = short[0].lower() + short[1:]
    title = f"What is {short}? Printing glossary | True Part Fabrication"
    if len(title) > 60: title = f"What is {short}? | True Part Fabrication"
    desc = defn + " What it is, what it's used for, and what it means for your order."
    h = set_meta(h, title, desc[:158])
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', r"\g<1>" + url, h, 1)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', r"\g<1>" + url, h, 1)
    for old in re.findall(r'<script type="application/ld\+json">.*?</script>', h, re.S): h = h.replace(old, "")
    dt = {"@context": "https://schema.org", "@type": "DefinedTerm", "name": name, "description": defn, "url": url, "inDefinedTermSet": BASE + "/glossary/"}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": "Glossary", "item": BASE + "/glossary/"},
        {"@type": "ListItem", "position": 3, "name": name, "item": url}]}
    h = h.replace("</head>", "".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>\n" for o in (dt, bc)) + "</head>", 1)
    related = [g for g in GLOSSARY if g[0] != slug][:3]
    body = (f'<p class="def">{esc(defn)}</p>' + "".join(f"<p>{esc(x)}</p>" for x in paras) +
            f'<div class="callout"><div class="k">What it means for your order</div><p>{esc(means)}</p></div>'
            f'<p><a class="btn" href="{r}{svc}">See the service <span class="ar">→</span></a> <a class="btn ghost" href="{r}quote/">Request a quote</a></p>')
    side = ('<div class="box"><h2>Related terms</h2><ul>' + "".join(f'<li><a href="{r}glossary/{g[0]}/">{esc(g[1])}</a></li>' for g in related) +
            f'</ul></div><div class="box"><h2>Related services</h2><ul><li><a href="{r}{svc}">{esc(SVC_NAMES[svc.split("/")[1]][0])}</a></li>'
            f'<li><a href="{r}services/custom-printing-branding/">Custom printing &amp; branding</a></li><li><a href="{r}glossary/">All glossary terms</a></li></ul></div>')
    main = (f'<main id="main">\n<div class="page-hero"><div class="wrap">\n<nav class="crumbs" aria-label="Breadcrumb"><a href="{r}">Home</a><span aria-hidden="true">/</span>'
            f'<a href="{r}glossary/">Glossary</a><span aria-hidden="true">/</span><span aria-current="page">{esc(name)}</span></nav>\n<h1>{esc(name)}</h1>\n'
            '<p class="lead" style="font:500 .72rem var(--f-mono);letter-spacing:.14em;text-transform:uppercase;color:var(--accent-hi)">Process</p>\n</div></div>\n'
            f'<div class="wrap article">\n<article class="body">\n{body}\n</article>\n<aside class="side">\n{side}\n</aside>\n</div>\n</main>')
    h = re.sub(r"<main id=\"main\">.*?</main>", lambda m: main, h, 1, flags=re.S)
    wr(p, h)
    # index: A-Z nav, process group card, DefinedTermSet
    if f'glossary/{slug}/' not in gl_index:
        az = re.search(r'<nav class="az"[^>]*>(.*?)</nav>', gl_index, re.S)
        links = re.findall(r'<a href="[^"]*" title="[^"]*">[^<]*</a>', az.group(1))
        short = name.split(" (")[0]
        links.append(f'<a href="../glossary/{slug}/" title="{esc(name)}">{esc(short)}</a>')
        links.sort(key=lambda a: re.search(r">([^<]*)</a>", a).group(1).lower())
        gl_index = gl_index.replace(az.group(1), "".join(links), 1)
        card = f'<a class="gcard" href="../glossary/{slug}/"><h3>{esc(name)}</h3><p>{esc(defn)}</p><span>Read more →</span></a>'
        gl_index = gl_index.replace('<div class="gloss-group" id="process"><h2>Process</h2><div class="gloss-grid">',
                                    '<div class="gloss-group" id="process"><h2>Process</h2><div class="gloss-grid">' + card, 1)
        m = re.search(r'(<script type="application/ld\+json">)(\{"@context": "https://schema.org", "@type": "DefinedTermSet".*?)(</script>)', gl_index, re.S)
        o = json.loads(m.group(2)); o["hasDefinedTerm"].append({"@type": "DefinedTerm", "name": name, "description": defn, "url": BASE + "/glossary/" + slug + "/"})
        gl_index = gl_index.replace(m.group(0), m.group(1) + json.dumps(o, ensure_ascii=False) + m.group(3), 1)
wr("glossary/", gl_index)

# ---------- 5. services index and home page cards ----------
NEWCARDS = {"multi-material-parts": "Rigid and flexible sections, built-in seals and soft grips, and color-coded parts, up to four materials or colors in one print.",
            "uv-printing": "Full-color printing on acrylic, wood, metal, glass, and ceramic: signs, name plates, awards, and tumblers in small runs.",
            "dtf-transfers": "DTF transfers and direct-to-garment printing for crew shirts, hats, and bags in cotton, polyester, and blends."}
h = rd("services/")
h = h.replace('<a class="card" href="../tools/part-builder/"><div class="k">Sheet metal parts</div>', '<a class="card" href="../services/sheet-metal-parts/"><div class="k">Sheet metal parts</div>', 1)
h = h.replace('<span class="svc-more">Build one in the part builder →</span>', '<span class="svc-more">Learn more →</span>', 1)
h = h.replace('<a class="card" href="../quote/"><div class="k">Custom printing &amp; branding</div>', '<a class="card" href="../services/custom-printing-branding/"><div class="k">Custom printing &amp; branding</div>', 1)
h = h.replace('<span class="svc-more">Request a quote →</span></a></div></div>', '<span class="svc-more">Learn more →</span></a>' + "".join(
    f'<a class="card" href="../services/{s}/"><div class="k">{esc(SVC_NAMES[s][0])}</div><h3>{esc(SVC_NAMES[s][1])}</h3><p>{esc(t)}</p><span class="svc-more">Learn more →</span></a>'
    for s, t in NEWCARDS.items() if f'href="../services/{s}/"><div class="k">' not in h) + "</div></div>", 1)
h = re.sub(r'(<p class="lead">)3D printing, sheet metal parts, and custom printing &amp; branding:[^<]*',
           r"\g<1>Custom parts, sheet metal, and custom printing for your business: replacement parts, custom fabrication, multi-material parts, enclosures, small-batch runs, laser-cut metal, UV printing, DTF transfers, and logo gear, all from our Modesto shop.", h, 1)
wr("services/", h)

h = rd("")
old = re.search(r'<div class="head" style="margin-top:72px"><div class="label">Beyond the printer</div>.*?</div>\n</div>\n</section>', h, re.S)
if old and "services/uv-printing/" not in old.group(0):
    cards = [("services/multi-material-parts/", "Multi-material parts", "Rigid and flexible, in one part.", NEWCARDS["multi-material-parts"]),
             ("services/sheet-metal-parts/", "Sheet metal parts", "Cut, bent, and ready to bolt on.", "Laser-cut and formed steel, stainless, and aluminum brackets, plates, panels, and covers, designed in CAD and paired with printed parts. Non-load-rated, non-safety-critical parts only."),
             ("services/uv-printing/", "UV printing", "Full color on hard goods.", NEWCARDS["uv-printing"]),
             ("services/dtf-transfers/", "DTF transfers & apparel", "Logos that wash and wear.", "Logo shirts, hoodies, and hats for your crew, plus custom mouse pads and promo items, in small runs with no large minimums.")]
    new = ('<div class="head" style="margin-top:72px"><div class="label">Beyond the printer</div><h2>Metal, multi-material, <em class="s">and branding, too.</em></h2>'
           '<p>Multi-material parts · Sheet metal parts · <a href="services/custom-printing-branding/">Custom printing &amp; branding</a>. One shop for the part, the bracket it mounts to, the label on the machine, and the logo on the crew\'s shirts.</p></div>\n<div class="cards2">' +
           "".join(f'<a class="card" href="{u}"><div class="k">{k}</div><h3>{t}</h3><p>{d}</p><span class="svc-more">Learn more →</span></a>' for u, k, t, d in cards) +
           "</div>\n</div>\n</section>")
    h = h.replace(old.group(0), new, 1)
    wr("", h)

# ---------- 6. footer, HTML sitemap, sitemap.xml, search, What's new, llms.txt, FAQ ----------
FOOT_ADD = [("services/multi-material-parts/", "Multi-material parts"), ("services/sheet-metal-parts/", "Sheet metal parts"), ("services/custom-printing-branding/", "Printing &amp; branding")]
for dp, dn, fn in os.walk(S):
    dn[:] = [d for d in dn if d not in ("_build", ".git", "assets")]
    for f in fn:
        if not f.endswith(".html"): continue
        path = os.path.join(dp, f); h = open(path, encoding="utf-8").read(); o = h
        m = re.search(r'<li><a href="((?:\.\./)*)services/">Services</a></li>', h)
        if m and "services/custom-printing-branding/\">Printing" not in h:
            pre = m.group(1)
            h = h.replace(m.group(0), m.group(0) + "".join(f'<li><a href="{pre}{u}">{t}</a></li>' for u, t in FOOT_ADD), 1)
        # lighter logo images
        h = re.sub(r'src="((?:\.\./)*)assets/img/logo-mark\.png\?v=1" alt="True Part Fabrication" width="600" height="310"',
                   r'src="\1assets/img/logo-mark-240.webp?v=1" alt="True Part Fabrication" width="240" height="124"', h)
        h = re.sub(r'<img src="((?:\.\./)*)assets/img/logo-black\.png\?v=4" alt="True Part Fabrication" width="800" height="661" loading="lazy"',
                   r'<img src="\1assets/img/logo-black-440.webp?v=1" alt="True Part Fabrication" width="440" height="364" loading="lazy"', h)
        h = h.replace('<img class="hero-logo" fetchpriority="high" src="assets/img/logo-black.png?v=4"',
                      '<img class="hero-logo" fetchpriority="high" src="assets/img/logo-black-800.webp?v=1" srcset="assets/img/logo-black-520.webp?v=1 520w, assets/img/logo-black-800.webp?v=1 800w" sizes="(max-width: 620px) 84vw, 520px"')
        if h != o:
            open(path, "w", encoding="utf-8").write(h)
            rel = os.path.relpath(path, S).replace(os.sep, "/"); changed.add(rel[:-10] if rel.endswith("index.html") else rel)

# responsive logo sizes (header shows the mark ~108 px wide, footer logo 220 px)
for dp, dn, fn in os.walk(S):
    dn[:] = [d for d in dn if d not in ("_build", ".git", "assets")]
    for f in fn:
        if not f.endswith(".html"): continue
        path = os.path.join(dp, f); h = open(path, encoding="utf-8").read(); o = h
        h = re.sub(r'src="((?:\.\./)*)assets/img/logo-mark-240\.webp\?v=1"(?! srcset)',
                   r'src="\1assets/img/logo-mark-240.webp?v=1" srcset="\1assets/img/logo-mark-120.webp?v=1 120w, \1assets/img/logo-mark-240.webp?v=1 240w" sizes="110px"', h)
        h = re.sub(r'src="((?:\.\./)*)assets/img/logo-black-440\.webp\?v=1"(?! srcset)',
                   r'src="\1assets/img/logo-black-440.webp?v=1" srcset="\1assets/img/logo-black-220.webp?v=1 220w, \1assets/img/logo-black-440.webp?v=1 440w" sizes="220px"', h)
        h = h.replace('<img fetchpriority="high" src="assets/img/hero-black.webp?v=6" alt=',
                      '<img fetchpriority="high" src="assets/img/hero-black.webp?v=6" srcset="assets/img/hero-black-800.webp?v=1 800w, assets/img/hero-black.webp?v=6 1600w" sizes="(max-width: 900px) 100vw, 50vw" alt=')
        if h != o: open(path, "w", encoding="utf-8").write(h)

img = os.path.join(S, "assets/img")
def webp(src, dst, w):
    im = Image.open(os.path.join(img, src)); im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(os.path.join(img, dst), "WEBP", quality=88, method=6)
webp("logo-mark.png", "logo-mark-240.webp", 240); webp("logo-black.png", "logo-black-440.webp", 440)
webp("logo-black.png", "logo-black-520.webp", 520); webp("logo-mark.png", "logo-mark-120.webp", 120); webp("hero-black.webp", "hero-black-800.webp", 800); webp("logo-black.png", "logo-black-220.webp", 220); webp("logo-black.png", "logo-black-800.webp", 800)

h = rd("sitemap/")
if "services/uv-printing/" not in h:
    h = h.replace('<li><a href="../services/small-batch-manufacturing/">Small-batch runs</a></li></ul>',
                  '<li><a href="../services/small-batch-manufacturing/">Small-batch runs</a></li>' + "".join(
                      f'<li><a href="../services/{s}/">{esc(SVC_NAMES[s][0])}</a></li>' for s in ["multi-material-parts", "sheet-metal-parts", "custom-printing-branding", "uv-printing", "dtf-transfers"]) + "</ul>", 1)
    wr("sitemap/", h)

sm = open(os.path.join(S, "sitemap.xml"), encoding="utf-8").read()
for p in list(NEW_PAGES) + [f"glossary/{g[0]}/" for g in GLOSSARY]:
    loc = f"{BASE}/{p}"
    if f"<loc>{loc}</loc>" not in sm: sm = sm.replace("</urlset>", f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>")
for p in changed:
    loc = BASE + "/" + p
    sm = re.sub(r"(<loc>" + re.escape(loc) + r"</loc><lastmod>)[^<]*", r"\g<1>" + TODAY, sm)
open(os.path.join(S, "sitemap.xml"), "w", encoding="utf-8").write(sm)

h = rd("search/")
entries = [{"t": c["name"], "k": "Page", "u": "../" + p, "d": c["desc"][:110], "x": ""} for p, c in NEW_PAGES.items()] + \
          [{"t": g[1], "k": "Glossary", "u": f"../glossary/{g[0]}/", "d": g[2], "x": ""} for g in GLOSSARY]
add = ",".join(json.dumps(e, ensure_ascii=False, separators=(",", ":")) for e in entries if f'"u":"../{e["u"][3:]}"' not in h)
if add:
    i = h.find('{"t":"How to measure a part"')
    h = h[:i] + add + "," + h[i:]
    wr("search/", h)

h = rd("whats-new/")
if "services/multi-material-parts/" not in h:
    items = [("../services/multi-material-parts/", "Multi-material and multi-color parts", "Rigid and flexible sections in one part, built-in seals and grips, and color-coded parts, up to four materials or colors."),
             ("../services/uv-printing/", "UV printing and DTF transfers", "Full-color printing on signs, name plates, tumblers, and apparel, plus new pages for sheet metal parts and custom printing & branding.")]
    li = "".join(f'<li><time datetime="{TODAY}">Dec 24, 2026</time><a href="{u}">{t}</a><p>{d}</p></li>' for u, t, d in items)
    h = h.replace('<ol class="news">', '<ol class="news">' + li, 1)
    if 'type="application/ld+json"' not in h:
        cp = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "What's new at True Part Fabrication", "url": BASE + "/whats-new/",
              "description": "New tools, guides, size data, services, and parts from True Part Fabrication, newest first."}
        h = h.replace("</head>", '<script type="application/ld+json">' + json.dumps(cp) + "</script>\n</head>", 1)
    wr("whats-new/", h)
    fd = open(os.path.join(S, "feed.xml"), encoding="utf-8").read()
    ent = "".join(f'<entry><title>{esc(t)}</title><link href="{BASE}/{u[3:]}"/><id>{BASE}/{u[3:]}#{TODAY}</id><updated>{TODAY}T12:00:00Z</updated><summary>{esc(d)}</summary></entry>' for u, t, d in items)
    fd = re.sub(r"<updated>[^<]*</updated>", f"<updated>{TODAY}T12:00:00Z</updated>", fd, 1).replace("<author><name>True Part Fabrication</name></author>", "<author><name>True Part Fabrication</name></author>" + ent, 1)
    open(os.path.join(S, "feed.xml"), "w", encoding="utf-8").write(fd)

h = rd("whats-new/")
if 'type="application/ld+json"' not in h:
    cp = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "What's new at True Part Fabrication", "url": BASE + "/whats-new/",
          "description": "New tools, guides, size data, services, and parts from True Part Fabrication, newest first."}
    wr("whats-new/", h.replace("</head>", '<script type="application/ld+json">' + json.dumps(cp) + "</script>\n</head>", 1))

ll = open(os.path.join(S, "llms.txt"), encoding="utf-8").read()
if "uv-printing" not in ll:
    ll = ll.replace("small-batch manufacturing\n", "small-batch manufacturing, multi-material parts, sheet metal parts, UV printing, DTF transfers, custom printing and branding\n" + "".join(
        f"- [{c['name']}]({BASE}/{p}): {c['desc']}\n" for p, c in NEW_PAGES.items()), 1)
    open(os.path.join(S, "llms.txt"), "w", encoding="utf-8").write(ll)

h = rd("faq/")
NEWFAQ = [("Do you print logos on shirts, signs, and tumblers?", "Yes. We print logo shirts with DTF transfers and direct-to-garment printing, UV-print signs, name plates, awards, and tumblers, and make custom mouse pads, all in small runs. See <a href=\"../services/custom-printing-branding/\">custom printing &amp; branding</a>."),
          ("Can you make one part that's both rigid and flexible?", "Yes. We print rigid and flexible materials, or up to four colors, in a single part, like an adapter with a built-in soft seal. See <a href=\"../services/multi-material-parts/\">multi-material parts</a>.")]
if "q-do-you-print-logos" not in h:
    det = "".join(f'<details id="q-{re.sub(r"[^a-z0-9]+", "-", q.lower()).strip("-")[:40]}"><summary>{esc(q)}</summary><div class="a"><p>{a}</p></div></details>' for q, a in NEWFAQ)
    i = h.find('<details id="q-what-materials-do-you-use"')
    if i < 0: i = h.find("</div>", h.rfind("</details>"))
    h = h[:i] + det + h[i:]
    m = re.search(r'(<script type="application/ld\+json">)(\{"@context": "https://schema.org", "@type": "FAQPage".*?)(</script>)', h, re.S)
    o = json.loads(m.group(2))
    o["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in NEWFAQ]
    h = h.replace(m.group(0), m.group(1) + json.dumps(o, ensure_ascii=False) + m.group(3), 1)
    wr("faq/", h)

print(f"changed {len(changed)} pages")
