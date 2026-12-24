"""50-improvement pass over the built True Part Fabrication site (Dec 24, 2026).
Usage: python3 improve_pass.py SITE_DIR
Idempotent: safe to run again. Keeps noindex and robots Disallow untouched.
"""
import os, re, sys, json, html as H, secrets
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from improve_content import *
from improve_tools import TOOLS, SHARE_JS, TOOL_CSS
from PIL import Image, ImageDraw, ImageFont

S = os.path.abspath(sys.argv[1])
BASE = "https://truepart-fabrication.onrender.com"
TODAY = "2026-12-24"
MARK = "<!--imp-1224-->"
changed = set()

def fp(p): return os.path.join(S, p, "index.html") if p else os.path.join(S, "index.html")
def rd(p): return open(fp(p), encoding="utf-8").read()
def wr(p, h):
    os.makedirs(os.path.dirname(fp(p)), exist_ok=True)
    open(fp(p), "w", encoding="utf-8").write(h); changed.add(p)
def R(p): return "../" * p.count("/")
def esc(t): return H.escape(t, quote=True)
def strip(t): return re.sub(r"<[^>]+>", "", t)
def ldj(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace("</", "<\\/") + "</script>"
def sub1(pat, rep, h, flags=0): return re.subn(pat, lambda m: rep, h, count=1, flags=flags)[0]
def set_meta(h, title, desc, url, og_img=None):
    h = sub1(r"<title>.*?</title>", f"<title>{esc(title)}</title>", h, re.S)
    h = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(title)}">', h)
    h = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', h)
    h = sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(desc)}">', h)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, h, 1)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h, 1)
    h = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', "", h)  # new EN-only pages: no Spanish twin
    if og_img:
        h = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + og_img, h, 1)
        h = re.sub(r'<meta property="og:image:width"[^>]*><meta property="og:image:height"[^>]*>', '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">', h, 1)
    return h
def drop_ld(h):
    for old in re.findall(r'<script type="application/ld\+json">.*?</script>\s*', h, re.S): h = h.replace(old, "", 1)
    return h
def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + "/" + u} for i, (n, u) in enumerate(items)]}
def insert_before_cta(h, block):
    i = h.find('<div class="cta-band">', h.find('<main'))
    if i < 0: i = h.find("</main>")
    return h[:i] + block + h[i:]

# ---------- branded social images (1200x630) ----------
OGDIR = os.path.join(S, "assets/img/og"); os.makedirs(OGDIR, exist_ok=True)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
LOGO = Image.open(os.path.join(S, "assets/img/logo-black.png")).convert("RGBA")
def og_image(slug, title, kicker):
    out = os.path.join(OGDIR, slug + ".jpg")
    if not os.path.exists(out):
        im = Image.new("RGB", (1200, 630), (7, 7, 8)); d = ImageDraw.Draw(im)
        lg = LOGO.copy(); lg.thumbnail((360, 300)); im.paste(lg, (60, (630 - lg.height) // 2), lg)
        d.rectangle([460, 150, 466, 480], fill=(227, 38, 47))
        d.text((500, 160), kicker.upper(), font=ImageFont.truetype(FR, 26), fill=(180, 180, 180))
        f = ImageFont.truetype(FB, 54); words = title.split(); lines = [""]
        for w in words:
            t = (lines[-1] + " " + w).strip()
            if d.textlength(t, font=f) > 640 and lines[-1]: lines.append(w)
            else: lines[-1] = t
        for i, ln in enumerate(lines[:4]): d.text((500, 215 + i * 66), ln, font=f, fill=(245, 245, 245))
        d.text((500, 520), "truepartfabrication.com · Modesto, CA", font=ImageFont.truetype(FR, 24), fill=(150, 150, 150))
        im.save(out, "JPEG", quality=86)
    return f"{BASE}/assets/img/og/{slug}.jpg?v=1"

# ---------- 1-5. new tools ----------
TOOL_TPL = rd("tools/inch-mm-converter/")
for p, t in TOOLS.items():
    r = R(p); url = BASE + "/" + p; slug = p.split("/")[1]
    h = set_meta(TOOL_TPL, t["title"], t["desc"], url, og_image(slug, t["name"], "Free tool"))
    h = drop_ld(h)
    app = {"@context": "https://schema.org", "@type": "WebApplication", "name": t["name"], "description": t["desc"], "applicationCategory": "UtilitiesApplication",
           "operatingSystem": "Any", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "url": url,
           "publisher": {"@id": BASE + "/#business"}, "dateModified": TODAY}
    h = h.replace("</head>", ldj(app) + "\n" + ldj(crumbs_ld([("Home", ""), ("Free tools", "tools/"), (t["name"], p)])) + "\n</head>", 1)
    explain = '<h2 class="sr-only">Tips</h2><div class="explain" style="max-width:900px;margin-top:34px">' + "".join(f"<div><h3>{esc(a)}</h3><p>{b.replace('{R}', r)}</p></div>" for a, b in t["explain"]) + "</div>"
    main = (f'<main id="main"><noscript><div class="wrap"><p class="noscript">This tool needs JavaScript. You can still <a href="{r}quote/" style="color:var(--ink)">request a quote</a> and describe what you need.</p></div></noscript>\n'
            f'<div class="page-hero"><div class="wrap">\n<nav class="crumbs" aria-label="Breadcrumb"><a href="{r}">Home</a><span aria-hidden="true">/</span><a href="{r}tools/">Free tools</a><span aria-hidden="true">/</span><span aria-current="page">{esc(t["crumb"])}</span></nav>\n'
            f'<h1>{esc(t["h1"])}</h1>\n<p class="lead">{esc(t["lead"])}</p>\n</div></div>\n<div class="wrap" style="padding-block:34px 80px">\n'
            '<p class="bm-hint" data-bm-hint>Use this often? <span class="bm-keys">Bookmark it</span> so it\'s one click away next time.<button type="button" class="bm-install" hidden>Add to home screen</button><button type="button" class="bm-phone" data-phone-qr aria-expanded="false" hidden>Open on your phone</button></p>\n'
            f'{t["body"].replace("{R}", r)}\n{explain}\n</div>\n'
            '<div class="cta-band"><div class="wrap"><h2>Want us to print it?</h2><p>Send your artwork, sizes, and quantities. We reply with a proof and a written quote.</p>'
            f'<a class="btn" href="{r}quote/?type={"dtf" if slug in ("print-size-guide", "gang-sheet-planner") else "uv" if slug in ("tumbler-wrap-calculator", "sign-letter-height") else "brand"}">Request a quote <span class="ar">→</span></a></div></div>\n</main>')
    h = re.sub(r'<main id="main">.*?</main>', lambda m: main, h, 1, flags=re.S)
    h = re.sub(r"<script>(?:(?!</script>).)*cv-in(?:(?!</script>).)*</script>", lambda m: "<script>" + SHARE_JS + t["js"] + "</script>", h, 1, flags=re.S)
    assert t["js"][:30] in h, p
    wr(p, h)

# ---------- 6-10. glossary terms ----------
GL_TITLES = {'shore-hardness': 'What is Shore hardness? | True Part Fabrication', 'dpi': 'What is DPI in printing? | True Part Fabrication', 'vector-file': 'What is a vector file? | True Part Fabrication', 'white-underbase': 'What is a white underbase? | True Part Fabrication', 'gang-sheet': 'What is a gang sheet? | True Part Fabrication'}
GT = rd("glossary/uv-printing/")
gl = rd("glossary/")
for slug, name, defn, paras, means, link, link_name in GLOSSARY2:
    p = f"glossary/{slug}/"; r = R(p); url = BASE + "/" + p
    short = name.split(" (")[0]
    title = f"What is {short if short.isupper() or short[:3].isupper() else short[0].lower() + short[1:]}? Printing glossary | True Part Fabrication"
    title = GL_TITLES.get(slug, title)
    h = set_meta(GT, title, (defn + " What it means for your order.")[:158], url)
    h = drop_ld(h)
    h = h.replace("</head>", ldj({"@context": "https://schema.org", "@type": "DefinedTerm", "name": name, "description": defn, "url": url, "inDefinedTermSet": BASE + "/glossary/"}) + "\n" +
                  ldj(crumbs_ld([("Home", ""), ("Glossary", "glossary/"), (name, p)])) + "\n</head>", 1)
    rel = [g for g in GLOSSARY2 if g[0] != slug][:3]
    body = (f'<p class="def">{esc(defn)}</p>' + "".join(f"<p>{esc(x)}</p>" for x in paras) +
            f'<div class="callout"><div class="k">What it means for your order</div><p>{esc(means)}</p></div>'
            f'<p><a class="btn" href="{r}{link}">{esc(link_name)} <span class="ar">→</span></a> <a class="btn ghost" href="{r}quote/">Request a quote</a></p>')
    side = ('<div class="box"><h2>Related terms</h2><ul>' + "".join(f'<li><a href="{r}glossary/{g[0]}/">{esc(g[1])}</a></li>' for g in rel) +
            f'</ul></div><div class="box"><h2>Related</h2><ul><li><a href="{r}{link}">{esc(link_name)}</a></li>'
            f'<li><a href="{r}services/custom-printing-branding/">Custom printing &amp; branding</a></li><li><a href="{r}glossary/">All glossary terms</a></li></ul></div>')
    main = (f'<main id="main">\n<div class="page-hero"><div class="wrap">\n<nav class="crumbs" aria-label="Breadcrumb"><a href="{r}">Home</a><span aria-hidden="true">/</span>'
            f'<a href="{r}glossary/">Glossary</a><span aria-hidden="true">/</span><span aria-current="page">{esc(name)}</span></nav>\n<h1>{esc(name)}</h1>\n'
            '<p class="lead" style="font:500 .72rem var(--f-mono);letter-spacing:.14em;text-transform:uppercase;color:var(--accent-hi)">Printing</p>\n</div></div>\n'
            f'<div class="wrap article">\n<article class="body">\n{body}\n</article>\n<aside class="side">\n{side}\n</aside>\n</div>\n</main>')
    h = re.sub(r'<main id="main">.*?</main>', lambda m: main, h, 1, flags=re.S)
    wr(p, h)
    if f'glossary/{slug}/' not in gl:
        az = re.search(r'<nav class="az"[^>]*>(.*?)</nav>', gl, re.S)
        links = re.findall(r'<a href="[^"]*" title="[^"]*">[^<]*</a>', az.group(1))
        links.append(f'<a href="../glossary/{slug}/" title="{esc(name)}">{esc(short)}</a>')
        links.sort(key=lambda a: re.search(r">([^<]*)</a>", a).group(1).lower())
        gl = gl.replace(az.group(1), "".join(links), 1)
        card = f'<a class="gcard" href="../glossary/{slug}/"><h3>{esc(name)}</h3><p>{esc(defn)}</p><span>Read more →</span></a>'
        gl = gl.replace('<div class="gloss-group" id="process"><h2>Process</h2><div class="gloss-grid">', '<div class="gloss-group" id="process"><h2>Process</h2><div class="gloss-grid">' + card, 1)
        m = re.search(r'(<script type="application/ld\+json">)(\{"@context": "https://schema.org", "@type": "DefinedTermSet".*?)(</script>)', gl, re.S)
        o = json.loads(m.group(2)); o["hasDefinedTerm"].append({"@type": "DefinedTerm", "name": name, "description": defn, "url": url})
        gl = gl.replace(m.group(0), m.group(1) + json.dumps(o, ensure_ascii=False) + m.group(3), 1)
wr("glossary/", gl)

# ---------- 36-37. two new printing guides (HowTo) ----------
GTPL = rd("guides/how-to-measure-a-part/")
for p, g in GUIDES.items():
    r = R(p); url = BASE + "/" + p; slug = p.split("/")[1]
    h = set_meta(GTPL, g["title"], g["desc"], url, og_image(slug, g["name"], "Guide"))
    h = drop_ld(h)
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": g["name"], "description": g["desc"], "url": url, "dateModified": TODAY,
             "publisher": {"@id": BASE + "/#business"},
             "step": [{"@type": "HowToStep", "position": i + 1, "name": a, "text": strip(b.replace("{R}", ""))} for i, (a, b) in enumerate(g["steps"])]}
    h = h.replace("</head>", ldj(howto) + "\n" + ldj(crumbs_ld([("Home", ""), ("Resources", "resources/"), (g["crumb"], p)])) + "\n</head>", 1)
    steps = "".join(f"<li><div><h2>{esc(a)}</h2>{b.replace('{R}', r)}</div></li>" for a, b in g["steps"])
    ct, cd, cu = g["cta"]
    main = (f'<main id="main">\n<div class="page-hero"><div class="wrap">\n<nav class="crumbs" aria-label="Breadcrumb"><a href="{r}">Home</a><span aria-hidden="true">/</span><a href="{r}resources/">Resources</a><span aria-hidden="true">/</span><span aria-current="page">{esc(g["crumb"])}</span></nav>\n'
            f'<h1>{esc(g["h1"])}</h1>\n<p class="lead">{esc(g["lead"])}</p>\n</div></div>\n'
            f'<section style="padding-block:40px 80px"><div class="wrap"><ol class="howto" style="padding:0;margin:0">{steps}</ol>\n{g["after"].replace("{R}", r)}\n'
            '<p style="margin-top:28px;color:var(--muted)">Related: ' + " · ".join(f'<a href="{r}{u}" style="color:var(--ink)">{esc(n)}</a>' for u, n in g["related"]) + '</p></div></section>\n'
            f'<div class="cta-band"><div class="wrap"><h2>{esc(ct)}</h2><p>{esc(cd)}</p><a class="btn" href="{r}{cu}">Request a quote <span class="ar">→</span></a></div></div>\n</main>')
    h = re.sub(r'<main id="main">.*?</main>', lambda m: main, h, 1, flags=re.S)
    wr(p, h)

# ---------- 21. Free tools hub at /tools/ ----------
ALL_TOOLS = [("tools/part-builder/", "Part builder", "Design a bracket, plate, or spacer with templates or AI, see it in 3D, and get a quote.", "Parts"),
             ("tools/will-it-fit/", "Will it fit?", "Compare any two vacs, hoses, ports, or accessories and see whether you need an adapter.", "Parts"),
             ("tools/hose-size-finder/", "Hose & dust port size finder", "Look up hose and port sizes for vacs, collectors, accessories, and tools.", "Parts"),
             ("tools/adapter-builder/", "Adapter builder", "Pick any two hose or port sizes and request an adapter made to fit both.", "Parts"),
             ("tools/material-picker/", "Material picker", "Answer five questions and get the right material for your part.", "Parts"),
             ("tools/inch-mm-converter/", "Inch–mm converter", "Convert caliper readings and print a 1/64-inch fraction chart.", "Parts"),
             ("tools/tumbler-wrap-calculator/", "Tumbler wrap calculator", "Exact wrap size for straight tumblers, and the arc template for tapered ones.", "Printing"),
             ("tools/print-size-guide/", "Print size guide", "Typical logo sizes for left chest, full front, back, sleeve, and hats.", "Printing"),
             ("tools/artwork-checker/", "Artwork checker", "See if your logo prints sharp at the size you want. Checked on your device.", "Printing"),
             ("tools/sign-letter-height/", "Sign letter height", "How big sign letters should be for the distance people read them from.", "Printing"),
             ("tools/gang-sheet-planner/", "Gang sheet planner", "How many DTF transfers fit on a sheet, and how many sheets a run needs.", "Printing")]
p = "tools/"; r = R(p); url = BASE + "/" + p
h = set_meta(rd("resources/"), "Free Tools for Parts & Printing | True Part Fabrication",
             "Eleven free tools: hose size finder, will-it-fit, part and adapter builders, material picker, tumbler wrap calculator, artwork checker, and more.", url, og_image("tools", "Free tools for parts, sizing & printing", "Free tools"))
h = drop_ld(h)
h = h.replace("</head>", ldj({"@context": "https://schema.org", "@type": "CollectionPage", "name": "Free tools", "url": url, "dateModified": TODAY,
              "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + "/" + u} for i, (u, n, d, k) in enumerate(ALL_TOOLS)]}}) +
              "\n" + ldj(crumbs_ld([("Home", ""), ("Free tools", p)])) + "\n</head>", 1)
def tool_cards(r, kind): return "".join(f'<a class="res" href="{r}{u}"><div class="k">Tool</div><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="go">Open →</span></a>' for u, n, d, k in ALL_TOOLS if k == kind)
main = (f'<main id="main">\n<div class="page-hero"><div class="wrap">\n<nav class="crumbs" aria-label="Breadcrumb"><a href="{r}">Home</a><span aria-hidden="true">/</span><span aria-current="page">Free tools</span></nav>\n'
        '<h1>Free tools for parts, sizing, and printing</h1>\n<p class="lead">Find a size, check a fit, pick a material, design a part, or plan a print job. Every tool is free, works on your phone, and most work offline once opened.</p>\n</div></div>\n'
        f'<div class="wrap"><div class="hub-sec"><h2>Parts and sizing</h2><div class="res-grid">{tool_cards(r, "Parts")}</div></div>'
        f'<div class="hub-sec"><h2>Printing and branding</h2><div class="res-grid">{tool_cards(r, "Printing")}</div></div>'
        f'<div class="hub-sec"><h2>More help</h2><div class="res-grid"><a class="res" href="{r}resources/"><div class="k">Hub</div><h3>All resources</h3><p>Guides, size charts, the glossary, and printable references.</p><span class="go">Open →</span></a>'
        f'<a class="res" href="{r}guides/artwork-for-printing/"><div class="k">Guide</div><h3>Artwork for printing</h3><p>File types, resolution, sizes, and colors for print jobs.</p><span class="go">Open →</span></a>'
        f'<a class="res" href="{r}guides/how-to-measure-a-part/"><div class="k">Guide</div><h3>How to measure a part</h3><p>Photograph and measure a broken part so it can be made right.</p><span class="go">Open →</span></a></div></div></div>\n'
        f'<div class="cta-band"><div class="wrap"><h2>Rather just ask?</h2><p>Describe what you need and we\'ll reply with questions or a written quote.</p><a class="btn" href="{r}quote/">Request a quote <span class="ar">→</span></a></div></div>\n</main>')
h = re.sub(r'<main id="main">.*?</main>', lambda m: main, h, 1, flags=re.S)
wr(p, h)

# ---------- 30. branded offline page ----------
p = "offline/"; r = "/"
h = set_meta(rd("404.html".replace(".html", "")) if os.path.exists(fp("404")) else open(os.path.join(S, "404.html"), encoding="utf-8").read(),
             "You're offline | True Part Fabrication", "You're offline. Pages and tools you opened before on True Part Fabrication still work, including the hose size finder, converters, and printing tools.", BASE + "/offline/")
if 'rel="canonical"' not in h: h = h.replace("</head>", f'<link rel="canonical" href="{BASE}/offline/">\n</head>', 1)
main = ('<main id="main"><div class="page-hero"><div class="wrap"><h1>You\'re offline</h1><p class="lead">No connection right now. Pages and tools you opened before still work, and these are saved for offline use:</p></div></div>'
        '<div class="wrap" style="padding-block:30px 80px"><h2 class="sr-only">Saved pages</h2><div class="res-grid">' + "".join(
            f'<a class="res" href="/{u}"><div class="k">Saved</div><h3>{esc(n)}</h3><span class="go">Open →</span></a>' for u, n in [
                ("tools/hose-size-finder/", "Hose size finder"), ("tools/inch-mm-converter/", "Inch–mm converter"), ("tools/will-it-fit/", "Will it fit?"),
                ("tools/tumbler-wrap-calculator/", "Tumbler wrap calculator"), ("tools/gang-sheet-planner/", "Gang sheet planner"), ("tools/sign-letter-height/", "Sign letter height"),
                ("sizes/", "Size chart"), ("my-shop/", "My shop"), ("request-list/", "Request list")]) +
        '</div><p style="margin-top:24px;color:var(--muted)">Call <a href="tel:+12095544800" style="color:var(--ink)">(209) 554-4800</a> or try again when you\'re back online.</p></div></main>')
h = re.sub(r'<main[^>]*>.*?</main>', lambda m: main, h, 1, flags=re.S)
h = drop_ld(h)
wr(p, h)

# ---------- 11-13. quote form: printing job types, ?type= preselect, per-type hints ----------
h = rd("quote/")
if MARK not in h:
    opts = "".join(f"<option>{esc(t)}</option>" for k, t in QUOTE_TYPES)
    h = h.replace("<option>Small-batch production</option>", "<option>Small-batch production</option>" + opts, 1)
    h = re.sub(r'(<select id="q-type">.*?</select>)', r'\1<span class="q-hint" id="q-hint" aria-live="polite" style="font:400 .85rem var(--f-body);text-transform:none;letter-spacing:0;color:var(--faint)"></span>', h, 1, flags=re.S)
    js = (MARK + "<script>document.addEventListener('DOMContentLoaded',function(){var s=document.getElementById('q-type'),hn=document.getElementById('q-hint');if(!s)return;"
          f"var K={json.dumps(TYPE_KEYS)},T={json.dumps(TYPE_HINTS)};"
          "try{var k=new URLSearchParams(location.search).get('type');if(k&&K[k]){s.value=K[k];s.dispatchEvent(new Event('change',{bubbles:true}))}}catch(e){}"
          "function hint(){hn.textContent=T[s.value]||''}s.addEventListener('change',hint);hint()})</script>")
    h = h.replace("</body>", js + "\n</body>", 1)
    wr("quote/", h)

# ---------- 16-17. service pages: preselected quote type + printing tool links ----------
SERVICE_TOOLS = {"uv-printing": ["tools/tumbler-wrap-calculator/", "tools/sign-letter-height/", "tools/artwork-checker/"],
                 "dtf-transfers": ["tools/print-size-guide/", "tools/gang-sheet-planner/", "guides/dtf-care-instructions/"],
                 "custom-printing-branding": ["tools/artwork-checker/", "tools/print-size-guide/", "guides/artwork-for-printing/"]}
NAMES = {u: (n, d) for u, n, d, k in ALL_TOOLS}
NAMES.update({p: (g["name"], g["desc"].split(".")[0] + ".") for p, g in GUIDES.items()})
for slug, key in SERVICE_TYPE.items():
    p = f"services/{slug}/"; h = rd(p); o = h; r = R(p)
    h = h.replace(f'href="{r}quote/"', f'href="{r}quote/?type={key}"')
    if slug in SERVICE_TOOLS and "imp-tools" not in h:
        cards = "".join(f'<a class="res" href="{r}{u}"><div class="k">{"Guide" if u.startswith("guides") else "Free tool"}</div><h3>{esc(NAMES[u][0])}</h3><p>{esc(NAMES[u][1])}</p><span class="go">Open →</span></a>' for u in SERVICE_TOOLS[slug])
        h = insert_before_cta(h, f'<div class="wrap" id="imp-tools" style="padding-block:10px 60px"><div class="head" style="margin-bottom:18px"><div class="label">Plan your job</div><h2>Free tools for this job</h2></div><div class="res-grid">{cards}</div></div>')
    if h != o: wr(p, h)

# ---------- 14-15. services index: grouped jump links + ItemList schema ----------
h = rd("services/")
if "imp-groups" not in h:
    h = h.replace('<h2 class="sr-only">Our services</h2>', '<nav id="imp-groups" aria-label="Service groups" style="display:flex;gap:10px;flex-wrap:wrap;margin-bottom:22px">'
                  '<a class="tbtn" style="display:inline-flex;align-items:center" href="#parts-mfg">Parts &amp; manufacturing</a><a class="tbtn" style="display:inline-flex;align-items:center" href="#print-brand">Printing &amp; branding</a>'
                  '<a class="tbtn" style="display:inline-flex;align-items:center" href="../tools/">Free tools</a></nav><h2 class="sr-only">Our services</h2>', 1)
    cards = re.search(r'<div class="cards2">(.*?)</div></div>\n', h, re.S)
    allc = re.findall(r'<a class="card" href="[^"]*">.*?</a>', cards.group(1), re.S)
    pr = [c for c in allc if re.search(r'services/(custom-printing-branding|uv-printing|dtf-transfers)/', c)]
    pm = [c for c in allc if c not in pr]
    new = ('<h3 id="parts-mfg" class="label" style="margin:0 0 14px">Parts &amp; manufacturing</h3><div class="cards2">' + "".join(pm) +
           '</div><h3 id="print-brand" class="label" style="margin:44px 0 14px">Printing &amp; branding</h3><div class="cards2">' + "".join(pr) + "</div>")
    h = h.replace(cards.group(0), new + "</div>\n", 1)
    items = [{"@type": "ListItem", "position": i + 1, "url": BASE + "/" + re.search(r'href="\.\./([^"]*)"', c).group(1), "name": strip(re.search(r'<div class="k">(.*?)</div>', c).group(1)).replace("&amp;", "&")} for i, c in enumerate(pm + pr)]
    h = h.replace("</head>", ldj({"@context": "https://schema.org", "@type": "ItemList", "name": "True Part Fabrication services", "itemListElement": items}) + "\n</head>", 1)
    wr("services/", h)

# ---------- 19-20. resources page and home tools section ----------
h = rd("resources/")
if "tools/tumbler-wrap-calculator/" not in h:
    sec = ('<div class="hub-sec"><h2>Printing &amp; branding</h2><div class="res-grid">' + tool_cards("../", "Printing") +
           '<a class="res" href="../guides/artwork-for-printing/"><div class="k">Guide</div><h3>Artwork for printing</h3><p>File types, resolution, sizes, and colors for print jobs.</p><span class="go">Open →</span></a>'
           '<a class="res" href="../guides/dtf-care-instructions/"><div class="k">Guide</div><h3>DTF care instructions</h3><p>How to wash and dry DTF-printed shirts. Printable care card.</p><span class="go">Open →</span></a>'
           '<a class="res" href="../tools/"><div class="k">Hub</div><h3>All free tools</h3><p>Every sizing, parts, and printing tool on one page.</p><span class="go">Open →</span></a></div></div>')
    i = h.find('<div class="hub-sec">', h.find('<div class="hub-sec"><h2>Tools &amp; guides</h2>') + 10)
    h = h[:i] + sec + h[i:] if i > 0 else h.replace("</div>\n</main>", sec + "</div>\n</main>", 1)
    wr("resources/", h)
h = rd("")
if "tools/tumbler-wrap-calculator/" not in h:
    add = ('<a class="res" href="tools/tumbler-wrap-calculator/"><div class="k">Tool</div><h3>Tumbler wrap calculator</h3><p>Exact wrap size for straight tumblers, and the arc template for tapered ones.</p><span class="go">Size a wrap →</span></a>'
           '<a class="res" href="tools/artwork-checker/"><div class="k">Tool</div><h3>Artwork checker</h3><p>See if your logo prints sharp at the size you want, checked on your device.</p><span class="go">Check artwork →</span></a>'
           '<a class="res" href="tools/"><div class="k">All tools</div><h3>Eleven free tools</h3><p>Sizing, parts, and printing tools on one page, including the gang sheet planner and print size guide.</p><span class="go">See all tools →</span></a>')
    h = h.replace('<span class="go">Read the guide →</span></a>\n</div>\n</div>\n</section>', '<span class="go">Read the guide →</span></a>\n' + add + '\n</div>\n</div>\n</section>', 1)
    h = h.replace("<h2>Size it, pick it, <em class=\"s\">measure it.</em></h2><p>Free resources to help you find the right fit and get an accurate quote the first time.</p>",
                  "<h2>Size it, pick it, <em class=\"s\">print it.</em></h2><p>Free tools to find the right fit, plan a print job, and get an accurate quote the first time.</p>", 1)
    wr("", h)

# ---------- 31-34. pricing, process, materials sections, FAQ ----------
def grid_sec(p, label, h2, items):
    r = R(p)
    cells = "".join(f'<div class="card"><h3>{esc(a) if "<" not in a else a}</h3><p>{b.replace("{R}", r)}</p></div>' for a, b in items)
    return f'{MARK}<div class="wrap"><section class="sec"><div class="head"><div class="label">{label}</div><h2>{h2}</h2></div><div class="cards3">{cells}</div></section></div>'
for p, (label, h2, items) in {"pricing/": PRICING_SEC, "process/": PROCESS_SEC, "materials/": MATERIALS_SEC}.items():
    h = rd(p)
    if MARK not in h: wr(p, insert_before_cta(h, grid_sec(p, label, h2, items)))
h = rd("faq/")
if "q-what-file-types-do-you-accept" not in h:
    det = "".join(f'<details id="q-{re.sub(r"[^a-z0-9]+", "-", q.lower()).strip("-")[:40]}"><summary>{esc(q)}</summary><div class="a"><p>{a}</p></div></details>' for q, a in FAQ_NEW)
    i = h.find('<details id="q-do-you-print-logos')
    h = h[:i] + det + h[i:]
    m = re.search(r'(<script type="application/ld\+json">)(\{"@context": "https://schema.org", "@type": "FAQPage".*?)(</script>)', h, re.S)
    o = json.loads(m.group(2)); o["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in FAQ_NEW]
    h = h.replace(m.group(0), m.group(1) + json.dumps(o, ensure_ascii=False) + m.group(3), 1)
    wr("faq/", h)

# ---------- 45. HowTo schema on the process page ----------
h = rd("process/")
if '"HowTo"' not in h:
    steps = re.findall(r'<li><span class="n">\d+</span><h3>(.*?)</h3><p>(.*?)</p></li>', h, re.S)
    if steps:
        h = h.replace("</head>", ldj({"@context": "https://schema.org", "@type": "HowTo", "name": "How a custom part job works at True Part Fabrication", "url": BASE + "/process/",
            "step": [{"@type": "HowToStep", "position": i + 1, "name": strip(a), "text": strip(b)} for i, (a, b) in enumerate(steps)]}) + "\n</head>", 1)
        wr("process/", h)

# ---------- 35. Spanish services page ----------
ESV = [("services/replacement-parts/", "Piezas de repuesto", "Piezas descontinuadas o agotadas, medidas y fabricadas de nuevo."),
       ("services/custom-fabrication/", "Fabricación a la medida", "Soportes, guías, plantillas y piezas hechas según su dibujo o muestra."),
       ("services/electronics-enclosures/", "Gabinetes para electrónica", "Cajas y soportes para tarjetas, sensores y controles."),
       ("services/small-batch-manufacturing/", "Producción en lotes pequeños", "De cinco a quinientas piezas, sin moldes."),
       ("services/multi-material-parts/", "Piezas multimaterial", "Partes rígidas y flexibles, o hasta cuatro colores, en una sola pieza."),
       ("services/sheet-metal-parts/", "Piezas de lámina", "Soportes, placas y cubiertas de acero, inoxidable o aluminio cortados y doblados."),
       ("services/uv-printing/", "Impresión UV", "Letreros, placas, trofeos y termos impresos a todo color."),
       ("services/dtf-transfers/", "Transfers DTF y ropa", "Camisetas, sudaderas y gorras con su logo, en lotes pequeños."),
       ("services/custom-printing-branding/", "Impresión y marca", "Su logo en ropa, letreros, mousepads y artículos promocionales.")]
p = "es/servicios/"; r = R(p); url = BASE + "/" + p
h = rd("es/preguntas-frecuentes/")
h = set_meta(h, "Servicios de fabricación en Modesto | True Part Fabrication",
             "Piezas de repuesto, fabricación a la medida, piezas de lámina, impresión UV, transfers DTF y más, para negocios del Valle Central. Cotización por escrito.", url)
h = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', "", h)
h = h.replace('<link rel="canonical"', f'<link rel="alternate" hreflang="es" href="{url}"><link rel="alternate" hreflang="en" href="{BASE}/services/"><link rel="canonical"', 1)
h = drop_ld(h)
h = h.replace("</head>", ldj({"@context": "https://schema.org", "@type": "ItemList", "name": "Servicios", "inLanguage": "es", "itemListElement": [
    {"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + "/" + u} for i, (u, n, d) in enumerate(ESV)]}) + "\n" +
    ldj(crumbs_ld([("Inicio", "es/"), ("Servicios", p)])) + "\n</head>", 1)
main = (f'<main id="main">\n<div class="page-hero"><div class="wrap">\n<nav class="crumbs" aria-label="Breadcrumb"><a href="{r}es/">Inicio</a><span aria-hidden="true">/</span><span aria-current="page">Servicios</span></nav>\n'
        '<h1>Servicios de fabricación a la medida</h1>\n<p class="lead">Piezas, lámina e impresión para su negocio, hechas en nuestro taller de Modesto. Cada trabajo recibe una cotización por escrito antes de fabricar. Las páginas de detalle están en inglés; con gusto le atendemos en español por teléfono.</p>\n</div></div>\n'
        '<div class="wrap" style="padding-block:40px 80px"><h2 class="sr-only">Nuestros servicios</h2><div class="res-grid">' + "".join(
            f'<a class="res" href="{r}{u}" hreflang="en"><div class="k">Servicio</div><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="go">Ver (en inglés) →</span></a>' for u, n, d in ESV) +
        f'</div><p style="margin-top:26px;color:var(--muted)">No hacemos piezas de seguridad, de carga, presurizadas, eléctricas, médicas ni en contacto con alimentos. Llame al <a href="tel:+12095544800" style="color:var(--ink)">(209) 554-4800</a>.</p></div>\n'
        f'<div class="cta-band"><div class="wrap"><h2>¿Listo para cotizar?</h2><p>Descríbanos lo que necesita y le responderemos con preguntas o una cotización por escrito.</p><a class="btn" href="{r}es/#cotizar">Pedir cotización <span class="ar">→</span></a></div></div>\n</main>')
h = re.sub(r'<main id="main">.*?</main>', lambda m: main, h, 1, flags=re.S)
wr(p, h)
h = rd("services/")
if "es/servicios/" not in h:
    h = h.replace('<link rel="canonical"', f'<link rel="alternate" hreflang="en" href="{BASE}/services/"><link rel="alternate" hreflang="es" href="{BASE}/es/servicios/"><link rel="canonical"', 1)
    wr("services/", h)

# ---------- sitewide passes ----------
# 38 twitter title/description · 44 color-scheme · 43 decoding=async · 49 OpenSearch link · 42 CSS cache bump · Spanish nav to new page
for dp, dn, fn in os.walk(S):
    dn[:] = [d for d in dn if d not in ("_build", ".git", "assets")]
    for f in fn:
        if not f.endswith(".html"): continue
        path = os.path.join(dp, f); h = open(path, encoding="utf-8").read(); o = h
        if 'name="twitter:title"' not in h:
            t = re.search(r'<meta property="og:title" content="([^"]*)">', h); d = re.search(r'<meta property="og:description" content="([^"]*)">', h)
            if t and d: h = h.replace('<meta name="twitter:card"', f'<meta name="twitter:title" content="{t.group(1)}"><meta name="twitter:description" content="{d.group(1)}"><meta name="twitter:card"', 1)
        if 'name="color-scheme"' not in h: h = h.replace('<meta name="viewport"', '<meta name="color-scheme" content="dark"><meta name="viewport"', 1)
        h = re.sub(r'<img(?![^>]*decoding=)(?![^>]*fetchpriority)([^>]*)>', r'<img decoding="async"\1>', h)
        if 'rel="search"' not in h: h = h.replace("</head>", '<link rel="search" type="application/opensearchdescription+xml" title="True Part Fabrication" href="/opensearch.xml">\n</head>', 1)
        h = h.replace("site.css?v=17", "site.css?v=18")
        if "/es/" in path.replace(S, ""): h = re.sub(r'href="((?:\.\./)*)es/#servicios">Servicios</a>', r'href="\1es/servicios/">Servicios</a>', h)
        if h != o: open(path, "w", encoding="utf-8").write(h)

# 39-40. Product schema: sku, condition, seller
for dp, dn, fn in os.walk(os.path.join(S, "parts")):
    for f in fn:
        if f != "index.html": continue
        path = os.path.join(dp, f); h = open(path, encoding="utf-8").read()
        m = re.search(r'(<script type="application/ld\+json">)(\{"@context": "https://schema.org", "@type": "Product".*?)(</script>)', h, re.S)
        if not m: continue
        o = json.loads(m.group(2))
        if "sku" in o: continue
        o["sku"] = "TPF-" + os.path.basename(dp)[:48].upper()
        if isinstance(o.get("offers"), dict):
            o["offers"]["itemCondition"] = "https://schema.org/NewCondition"; o["offers"]["seller"] = {"@id": BASE + "/#business"}
        h = h.replace(m.group(0), m.group(1) + json.dumps(o, ensure_ascii=False).replace("</", "<\\/") + m.group(3), 1)
        open(path, "w", encoding="utf-8").write(h)

# 41. smarter 404: search for the words in the broken URL + printing links
p404 = os.path.join(S, "404.html"); h = open(p404, encoding="utf-8").read()
if MARK not in h:
    h = h.replace("</main>", f'{MARK}<div class="wrap" style="padding-bottom:60px"><p id="nf-guess" style="color:var(--muted)"></p><p style="color:var(--muted)">New: <a href="/tools/" style="color:var(--ink)">all free tools</a> · <a href="/services/custom-printing-branding/" style="color:var(--ink)">printing &amp; branding</a> · <a href="/tools/tumbler-wrap-calculator/" style="color:var(--ink)">tumbler wrap calculator</a></p></div>'
                  "<script>(function(){var w=decodeURIComponent(location.pathname).split(/[\\/_.-]+/).filter(function(x){return x.length>2&&!/^(index|html|www)$/i.test(x)}).slice(-4).join(' ');"
                  "if(w){var p=document.getElementById('nf-guess'),a=document.createElement('a');a.href='/search/?q='+encodeURIComponent(w);a.textContent='Search for \u201c'+w+'\u201d';a.style.color='var(--ink)';p.append('Looking for something like this? ',a)}})()</script></main>", 1)
    open(p404, "w", encoding="utf-8").write(h)

# 42. CSS for new tools + print
css = os.path.join(S, "assets/site.css"); c = open(css, encoding="utf-8").read()
if "imp-1224" not in c: open(css, "w", encoding="utf-8").write(c + TOOL_CSS)

# 27-30. service worker + manifest
sw = os.path.join(S, "sw.js"); c = open(sw, encoding="utf-8").read()
if "/offline/" not in c:
    c = re.sub(r"const V = '[^']*';", "const V = 'tpf-1224-imp1';", c, 1)
    c = c.replace("'/assets/models.json']", "'/assets/models.json', '/offline/', '/tools/', '/tools/tumbler-wrap-calculator/', '/tools/gang-sheet-planner/', '/tools/sign-letter-height/', '/tools/print-size-guide/']", 1)
    c = c.replace("m || caches.match('/')).then(m => m || new Response(", "m || caches.match('/offline/')).then(m => m || caches.match('/')).then(m => m || new Response(", 1)
    assert "/offline/')" in c
    open(sw, "w", encoding="utf-8").write(c)
mf = os.path.join(S, "assets/manifest.webmanifest"); o = json.load(open(mf, encoding="utf-8"))
o.update({"id": "../", "lang": "en-US", "categories": ["business", "productivity", "utilities"],
          "shortcuts": [{"name": n, "short_name": s, "url": "../" + u, "icons": [{"src": "img/icon-192.png", "sizes": "192x192"}]} for n, s, u in [
              ("Request a quote", "Quote", "quote/"), ("Hose size finder", "Hose sizes", "tools/hose-size-finder/"),
              ("Tumbler wrap calculator", "Tumbler wrap", "tools/tumbler-wrap-calculator/"), ("All free tools", "Tools", "tools/")]]})
json.dump(o, open(mf, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# 49. OpenSearch description · 48. security.txt · 47. IndexNow key (submit at go-live only)
open(os.path.join(S, "opensearch.xml"), "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<OpenSearchDescription xmlns="http://a9.com/-/spec/opensearch/1.1/">\n<ShortName>True Part</ShortName>\n'
    '<Description>Search True Part Fabrication parts, tools, and guides</Description>\n<InputEncoding>UTF-8</InputEncoding>\n'
    f'<Image width="192" height="192" type="image/png">{BASE}/assets/img/icon-192.png</Image>\n<Url type="text/html" template="{BASE}/search/?q={{searchTerms}}"/>\n</OpenSearchDescription>\n')
os.makedirs(os.path.join(S, ".well-known"), exist_ok=True)
open(os.path.join(S, ".well-known/security.txt"), "w").write(f"Contact: mailto:ando23152@gmail.com\nExpires: 2027-12-31T23:59:00.000Z\nPreferred-Languages: en, es\nCanonical: {BASE}/.well-known/security.txt\n")
keys = [f for f in os.listdir(S) if re.fullmatch(r"[0-9a-f]{32}\.txt", f)]
if not keys:
    k = secrets.token_hex(16); open(os.path.join(S, k + ".txt"), "w").write(k)

# ---------- 22-26. search index, HTML sitemap, sitemap.xml, What's new + feed, llms ----------
NEWP = {**{p: (t["name"], t["desc"], "Tool") for p, t in TOOLS.items()},
        **{f"glossary/{g[0]}/": (g[1], g[2], "Glossary") for g in GLOSSARY2},
        **{p: (g["name"], g["desc"], "Guide") for p, g in GUIDES.items()},
        "tools/": ("Free tools", "Every free sizing, parts, and printing tool on one page.", "Page")}
h = rd("search/")
add = ",".join(json.dumps({"t": n, "k": k, "u": "../" + p, "d": d[:110], "x": ""}, ensure_ascii=False, separators=(",", ":")) for p, (n, d, k) in NEWP.items() if f'"u":"../{p}"' not in h)
if add:
    i = h.find('{"t":"How to measure a part"'); h = h[:i] + add + "," + h[i:]; wr("search/", h)
h = rd("sitemap/")
if "tools/tumbler-wrap-calculator/" not in h:
    lis = "".join(f'<li><a href="../{p}">{esc(n)}</a></li>' for p, (n, d, k) in NEWP.items() if k != "Glossary")
    lis += '<li><a href="../es/servicios/">Servicios (español)</a></li>'
    i = h.find("</ul>", h.find("services/dtf-transfers/"))
    h = h[:i] + lis + h[i:]; wr("sitemap/", h)
sm = open(os.path.join(S, "sitemap.xml"), encoding="utf-8").read()
for p in list(NEWP) + ["es/servicios/"]:
    loc = f"{BASE}/{p}"
    if f"<loc>{loc}</loc>" not in sm: sm = sm.replace("</urlset>", f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>")
for p in changed:
    sm = re.sub(r"(<loc>" + re.escape(BASE + "/" + p) + r"</loc><lastmod>)[^<]*", r"\g<1>" + TODAY, sm)
open(os.path.join(S, "sitemap.xml"), "w", encoding="utf-8").write(sm)
h = rd("whats-new/")
if "tools/tumbler-wrap-calculator/" not in h:
    items = [("../tools/", "Five free printing tools", "Tumbler wrap calculator, artwork checker, print size guide, sign letter height calculator, and DTF gang sheet planner, plus a page with every free tool."),
             ("../guides/artwork-for-printing/", "Printing guides and glossary", "How to prepare artwork, DTF care instructions, and new glossary terms: DPI, vector file, white underbase, gang sheet, and Shore hardness.")]
    h = h.replace('<ol class="news">', '<ol class="news">' + "".join(f'<li><time datetime="{TODAY}">Dec 24, 2026</time><a href="{u}">{t}</a><p>{d}</p></li>' for u, t, d in items), 1)
    wr("whats-new/", h)
    fd = open(os.path.join(S, "feed.xml"), encoding="utf-8").read()
    ent = "".join(f'<entry><title>{esc(t)}</title><link href="{BASE}/{u[3:]}"/><id>{BASE}/{u[3:]}#imp-{TODAY}</id><updated>{TODAY}T18:00:00Z</updated><summary>{esc(d)}</summary></entry>' for u, t, d in items)
    fd = re.sub(r"<updated>[^<]*</updated>", f"<updated>{TODAY}T18:00:00Z</updated>", fd, 1).replace("<author><name>True Part Fabrication</name></author>", "<author><name>True Part Fabrication</name></author>" + ent, 1)
    open(os.path.join(S, "feed.xml"), "w", encoding="utf-8").write(fd)
for fn in ("llms.txt", "llms-full.txt"):
    path = os.path.join(S, fn); ll = open(path, encoding="utf-8").read()
    if "tumbler-wrap-calculator" not in ll:
        blk = "\n## Printing tools and guides\n" + "".join(f"- [{n}]({BASE}/{p}): {d}\n" for p, (n, d, k) in NEWP.items() if k in ("Tool", "Guide", "Page"))
        if fn == "llms-full.txt":
            blk += "".join(f"\n### {g['name']}\n" + "".join(f"{i + 1}. {a}: {strip(b.replace('{R}', ''))}\n" for i, (a, b) in enumerate(g["steps"])) for g in GUIDES.values())
            blk += "\n### Printing FAQ\n" + "".join(f"Q: {q}\nA: {strip(a)}\n" for q, a in FAQ_NEW)
        open(path, "w", encoding="utf-8").write(ll.rstrip("\n") + "\n" + blk)

print(f"changed {len(changed)} pages")
