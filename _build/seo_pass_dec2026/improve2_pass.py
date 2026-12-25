"""25 major improvements, pass 2 (Dec 25, 2026): bookmarking, AI-assistant signals, reference charts, data.
Usage: python3 improve2_pass.py SITE_DIR      Idempotent. Never touches robots.txt or noindex.
"""
import os, re, sys, json, csv, io, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from improve2_content import *
from improve_tools import SHARE_JS

S = os.path.abspath(sys.argv[1]); BASE = "https://truepart-fabrication.onrender.com"
ISO, NICE = UPDATED; MK = "<!--imp2-1225-->"
changed = set()
def fp(p): return os.path.join(S, p, "index.html") if p else os.path.join(S, "index.html")
def ex(p): return os.path.exists(fp(p))
def rd(p): return open(fp(p), encoding="utf-8").read()
def wr(p, h):
    os.makedirs(os.path.dirname(fp(p)), exist_ok=True); open(fp(p), "w", encoding="utf-8").write(h); changed.add(p)
def R(p): return "../" * p.count("/")
def esc(t): return H.escape(t, quote=True)
def strip(t): return re.sub(r"<[^>]+>", "", t)
def ldj(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace("</", "<\\/") + "</script>"
def sub1(pat, rep, h, flags=0): return re.subn(pat, lambda m: rep, h, count=1, flags=flags)[0]
def set_meta(h, title, desc, url):
    h = sub1(r"<title>.*?</title>", f"<title>{esc(title)}</title>", h, re.S)
    for a, v in (("og:title", title), ("og:description", desc)):
        h = sub1(rf'<meta property="{a}" content="[^"]*">', f'<meta property="{a}" content="{esc(v)}">', h)
    for a, v in (("twitter:title", title), ("twitter:description", desc), ("description", desc)):
        h = sub1(rf'<meta name="{a}" content="[^"]*">', f'<meta name="{a}" content="{esc(v)}">', h)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, h, 1)
    return re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h, 1)
def drop_ld(h):
    for old in re.findall(r'<script type="application/ld\+json">.*?</script>\s*', h, re.S): h = h.replace(old, "", 1)
    return h
def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + "/" + u} for i, (n, u) in enumerate(items)]}
def before_cta(h, block):
    i = h.find('<div class="cta-band">', h.find("<main"))
    if i < 0: i = h.find("</main>")
    return h[:i] + block + h[i:]
def add_ld(h, o): return h.replace("</head>", ldj(o) + "\n</head>", 1)
def hero(r, crumbs, h1, lead):
    c = "".join(f'<a href="{r}{u}">{esc(n)}</a><span aria-hidden="true">/</span>' for n, u in crumbs[:-1]) + f'<span aria-hidden="true"></span><span aria-current="page">{esc(crumbs[-1][0])}</span>'
    c = c.replace('<span aria-hidden="true"></span>', "")
    return (f'<div class="page-hero"><div class="wrap">\n<nav class="crumbs" aria-label="Breadcrumb">{c}</nav>\n'
            f'<h1>{esc(h1)}</h1>\n<p class="lead">{esc(lead)}</p>\n</div></div>\n')

# ---------- 23. trim shop-method details ----------
for dp, dn, fn in os.walk(S):
    dn[:] = [d for d in dn if d not in ("_build", ".git")]
    for f in fn:
        if not f.endswith((".html", ".txt", ".json", ".md")): continue
        p = os.path.join(dp, f); t = open(p, encoding="utf-8", errors="ignore").read(); o = t
        for a, b in TRADECRAFT: t = t.replace(a, b)
        if t != o: open(p, "w", encoding="utf-8").write(t)

# ---------- 10-11. data downloads (CSV) ----------
DD = os.path.join(S, "assets/data"); os.makedirs(DD, exist_ok=True)
def write_csv(name, header, rows):
    b = io.StringIO(); w = csv.writer(b); w.writerow(header); w.writerows(rows)
    open(os.path.join(DD, name), "w", encoding="utf-8", newline="").write(b.getvalue())
models = json.load(open(os.path.join(S, "assets/models.json"), encoding="utf-8"))
write_csv("hose-port-sizes.csv", ["brand", "model", "description", "sizes", "category", "page"],
          [(m["b"], m["m"], m["d"], "; ".join(m.get("s", [])), m.get("g", ""), BASE + "/" + m["u"]) for m in models])
write_csv("tap-drill-inch.csv", ["screw_size", "threads_per_inch", "tap_drill", "tap_drill_in", "close_clearance", "free_clearance"], TAP_INCH)
write_csv("tap-drill-metric.csv", ["screw_size", "pitch_mm", "tap_drill_mm", "close_clearance_mm", "medium_clearance_mm", "free_clearance_mm"], TAP_METRIC)
write_csv("sheet-metal-gauge.csv", ["gauge", "steel_in", "galvanized_in", "stainless_in", "aluminum_in"], [(g, s, z if z else "", ss, a) for g, s, z, ss, a in GAUGE])
write_csv("print-sizes.csv", ["placement", "adult_width_in", "youth_width_in", "position"],
          [("Left chest", "3-4", "2.5-3", "7-9 in below left shoulder seam"), ("Full front", "10-12", "7-9", "top about 3 in below collar"),
           ("Full back", "12-14", "8-10", "top about 4 in below collar"), ("Upper back / yoke", "10-12", "7-9", "1-2 in below collar"),
           ("Sleeve", "2.5-3.5", "2-2.5", "outer sleeve"), ("Back of neck", "2-3", "1.5-2", "about 1 in below collar"), ("Hat front", "4-4.5", "3-3.5", "front panel")])
DATASETS = [("hose-port-sizes.csv", "Vacuum, dust collector, and tool port sizes", f"Hose and port sizes for {len(models)} wet/dry vacuums, dust collectors, accessories, and power tools by brand and model.", "tools/hose-size-finder/"),
            ("tap-drill-inch.csv", "Tap drill and clearance hole sizes (inch)", "Tap drill, close-fit and free-fit clearance holes for #2 to 1/2 in UNC and UNF screws.", "tools/tap-drill-chart/"),
            ("tap-drill-metric.csv", "Tap drill and clearance hole sizes (metric)", "Tap drill and ISO 273 close, medium, and free clearance holes for M2 to M12 screws.", "tools/tap-drill-chart/"),
            ("sheet-metal-gauge.csv", "Sheet metal gauge thickness", "Thickness in inches for 7 to 26 gauge steel, galvanized steel, stainless steel, and aluminum.", "tools/sheet-metal-gauge-chart/"),
            ("print-sizes.csv", "Typical shirt and hat print sizes", "Typical logo widths and positions for each print placement on adult and youth garments.", "tools/print-size-guide/")]
def dataset_ld(fn, name, desc, page):
    return {"@context": "https://schema.org", "@type": "Dataset", "name": name, "description": desc, "url": BASE + "/" + page, "dateModified": ISO,
            "isAccessibleForFree": True, "license": BASE + "/terms/", "creator": {"@id": BASE + "/#business"},
            "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{BASE}/assets/data/{fn}"}]}

# ---------- 6-7. new reference charts ----------
TT = rd("tools/sign-letter-height/")
def chart_page(p, title, desc, name, h1, lead, body, js, explain, crumbs):
    r = R(p); url = BASE + "/" + p
    h = drop_ld(set_meta(TT, title, desc, url))
    h = add_ld(h, {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "description": desc, "applicationCategory": "UtilitiesApplication",
                   "operatingSystem": "Any", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "url": url,
                   "publisher": {"@id": BASE + "/#business"}, "dateModified": ISO})
    h = add_ld(h, crumbs_ld(crumbs))
    ex_ = '<h2 class="sr-only">Tips</h2><div class="explain" style="max-width:900px;margin-top:34px">' + "".join(f"<div><h3>{esc(a)}</h3><p>{b.replace('{R}', r)}</p></div>" for a, b in explain) + "</div>"
    main = (f'<main id="main">{hero(r, [(n, u) for n, u in crumbs], h1, lead)}<div class="wrap" style="padding-block:34px 80px">\n'
            '<p class="bm-hint" data-bm-hint>Use this often? <span class="bm-keys">Bookmark it</span> so it\'s one click away next time.<button type="button" class="bm-install" hidden>Add to home screen</button><button type="button" class="bm-phone" data-phone-qr aria-expanded="false" hidden>Open on your phone</button></p>\n'
            f'{body.replace("{R}", r)}\n{ex_}\n</div>\n<div class="cta-band"><div class="wrap"><h2>Need the part made?</h2><p>Send a sketch or measurements. We reply with questions or a written quote.</p>'
            f'<a class="btn" href="{r}quote/?type=custom">Request a quote <span class="ar">→</span></a></div></div>\n</main>')
    h = re.sub(r'<main id="main">.*?</main>', lambda m: main, h, 1, flags=re.S)
    h = re.sub(r"<script>(?:(?!</script>).)*sl-d(?:(?!</script>).)*</script>", lambda m: "<script>" + SHARE_JS + js + "</script>", h, 1, flags=re.S)
    assert js[:25] in h; wr(p, h)

ti = "".join(f'<tr data-k="{esc(s + "-" + t)}"><td>{s}-{t}</td><td>{d}</td><td>{x:.4f} in ({x * 25.4:.2f} mm)</td><td>{c}</td><td>{fr}</td></tr>' for s, t, d, x, c, fr in TAP_INCH)
tm = "".join(f'<tr data-k="{s} x {pi}"><td>{s} × {pi}</td><td>{d} mm ({d / 25.4:.4f} in)</td><td>{c} mm</td><td>{m} mm</td><td>{f} mm</td></tr>' for s, pi, d, c, m, f in TAP_METRIC)
chart_page("tools/tap-drill-chart/", "Tap Drill & Clearance Hole Chart (Inch & Metric) | TPF",
           "Free tap drill and clearance hole chart: drill sizes for #2 to 1/2 in UNC/UNF and M2 to M12 screws, with close and free fit holes. Searchable, printable, CSV.",
           "Tap drill and clearance hole chart", "Tap drill and clearance hole chart",
           "Drill sizes for tapping threads and for screw clearance holes, inch and metric, on one searchable, printable page.",
           f"""<form class="xform" id="td" data-nodraft onsubmit="return false" style="max-width:820px">
<label for="td-q" class="full">Find a screw size (try 1/4-20, 10-32, or M6)<input id="td-q" type="search" autocomplete="off" placeholder="1/4-20"></label>
<div class="full acts2"><button type="button" class="tbtn" data-print>Print the chart</button><a class="tbtn" href="{{R}}assets/data/tap-drill-inch.csv" download>Inch CSV</a><a class="tbtn" href="{{R}}assets/data/tap-drill-metric.csv" download>Metric CSV</a></div></form>
<section style="margin-top:30px"><h2>Inch screws (UNC and UNF)</h2><div class="ftable" tabindex="0" role="region" aria-label="Inch tap drill chart"><table class="ptable" style="min-width:640px"><thead><tr><th>Screw</th><th>Tap drill</th><th>Decimal</th><th>Close-fit hole</th><th>Free-fit hole</th></tr></thead><tbody>{ti}</tbody></table></div></section>
<section style="margin-top:30px"><h2>Metric screws (coarse thread)</h2><div class="ftable" tabindex="0" role="region" aria-label="Metric tap drill chart"><table class="ptable" style="min-width:640px"><thead><tr><th>Screw</th><th>Tap drill</th><th>Close hole</th><th>Medium hole</th><th>Free hole</th></tr></thead><tbody>{tm}</tbody></table></div>
<p style="color:var(--muted);font-size:.9rem;margin-top:10px">Typical published shop values for about 75% thread engagement and ISO 273 clearance holes. Check the fastener maker's data for critical work.</p></section>""",
           r"""var q=document.getElementById('td-q');tpfQS(['td-q']);
function run(){var v=(q.value||'').toLowerCase().replace(/\s|×|x/g,'');[].forEach.call(document.querySelectorAll('tr[data-k]'),function(tr){var k=tr.getAttribute('data-k').toLowerCase().replace(/\s|×|x/g,'');tr.hidden=!!v&&k.indexOf(v)<0&&k.replace(/^#/,'').indexOf(v.replace(/^#/,''))<0});tpfSave(['td-q'])}
q.addEventListener('input',run);run();""",
           [("Tap drill vs clearance hole", "Tap drill: the hole you thread with a tap. Clearance hole: the hole a screw slides through. See <a href=\"{R}glossary/tap-drill/\">tap drill</a> and <a href=\"{R}glossary/clearance-hole/\">clearance hole</a>."),
            ("Close or free fit?", "Close fit locates parts accurately. Free fit makes it easier to line up several holes across two parts."),
            ("Holes in printed parts", "Holes in printed and sheet parts are sized for you when we make a part. Just tell us the screw size.")],
           [("Home", ""), ("Free tools", "tools/"), ("Tap drill chart", "tools/tap-drill-chart/")])

gr = "".join(f'<tr data-g="{g}"><td>{g}</td>' + "".join(f"<td>{v:.4f} in<br><small>{v * 25.4:.2f} mm</small></td>" if v else "<td>—</td>" for v in (s, z, ss, a)) + "</tr>" for g, s, z, ss, a in GAUGE)
gopts = "".join(f'<option value="{g}"{" selected" if g == 16 else ""}>{g} gauge</option>' for g, *_ in GAUGE)
chart_page("tools/sheet-metal-gauge-chart/", "Sheet Metal Gauge Chart: Steel, Stainless, Aluminum | TPF",
           "Free sheet metal gauge chart: thickness in inches and mm for 7 to 26 gauge steel, galvanized, stainless, and aluminum. Enter a measurement to find the gauge.",
           "Sheet metal gauge chart", "Sheet metal gauge thickness chart",
           "Look up the thickness of any gauge in steel, galvanized, stainless, and aluminum, or measure a sheet and find its gauge.",
           f"""<form class="xform" id="gg" data-nodraft onsubmit="return false" style="max-width:820px">
<label for="gg-g">Gauge<select id="gg-g">{gopts}</select></label>
<label for="gg-m">Or enter a measured thickness<input id="gg-m" inputmode="decimal" autocomplete="off" placeholder="0.060"></label>
<label for="gg-u">Units<select id="gg-u"><option value="in">Inches</option><option value="mm">Millimeters</option></select></label>
<div class="full tool-out" id="gg-out" role="status" aria-live="polite"></div>
<div class="full acts2"><button type="button" class="tbtn" id="gg-copy">Copy link to this result</button><button type="button" class="tbtn" data-print>Print the chart</button><a class="tbtn" href="{{R}}assets/data/sheet-metal-gauge.csv" download>CSV</a></div></form>
<section style="margin-top:30px"><h2>Gauge thickness by material</h2><div class="ftable" tabindex="0" role="region" aria-label="Sheet metal gauge table"><table class="ptable" style="min-width:600px"><thead><tr><th>Gauge</th><th>Steel</th><th>Galvanized</th><th>Stainless</th><th>Aluminum</th></tr></thead><tbody>{gr}</tbody></table></div>
<p style="color:var(--muted);font-size:.9rem;margin-top:10px">Steel: manufacturers' standard gauge. Aluminum: Brown &amp; Sharpe. Nominal values; actual sheet varies slightly by mill.</p></section>""",
           "var G=" + json.dumps([[g, s, z, ss, a] for g, s, z, ss, a in GAUGE]) + r""",N=['Steel','Galvanized','Stainless','Aluminum'],IDS=['gg-g','gg-m','gg-u'];tpfQS(IDS);tpfCopy(document.getElementById('gg-copy'));
function run(){var o=document.getElementById('gg-out'),m=tpfNum('gg-m'),u=document.getElementById('gg-u').value,g=+document.getElementById('gg-g').value;
[].forEach.call(document.querySelectorAll('tr[data-g]'),function(tr){tr.style.background=''});
if(m>0){var t=u==='mm'?m/25.4:m,out=[];for(var c=1;c<5;c++){var b=null;G.forEach(function(r){if(r[c]&&(!b||Math.abs(r[c]-t)<Math.abs(b[c]-t)))b=r});out.push(N[c-1]+': <b>'+b[0]+' ga</b> ('+b[c].toFixed(4)+' in)')}
o.innerHTML='Closest gauge to '+f2(t)+' in ('+f2(t*25.4)+' mm):<br>'+out.join(' · ')}
else{var r=G.filter(function(x){return x[0]===g})[0];o.innerHTML=g+' gauge: '+N.map(function(n,i){var v=r[i+1];return n+' <b>'+(v?v.toFixed(4)+' in':'—')+'</b>'+(v?' ('+(v*25.4).toFixed(2)+' mm)':'')}).join(' · ');
var tr=document.querySelector('tr[data-g="'+g+'"]');if(tr)tr.style.background='var(--surface)'}tpfSave(IDS)}
IDS.forEach(function(id){var e=document.getElementById(id);e.addEventListener('input',run);e.addEventListener('change',run)});run();""",
           [("Bigger number, thinner sheet", "Gauge numbers run backward: 10 gauge is much thicker than 20 gauge. See <a href=\"{R}glossary/sheet-metal-gauge/\">sheet metal gauge</a>."),
            ("Same gauge, different thickness", "16 gauge aluminum is thinner than 16 gauge steel. Always give inches or millimeters with a gauge."),
            ("Need a bracket or plate?", "See <a href=\"{R}services/sheet-metal-parts/\">sheet metal parts</a>, or design one in the <a href=\"{R}tools/part-builder/\">part builder</a>.")],
           [("Home", ""), ("Free tools", "tools/"), ("Sheet metal gauge chart", "tools/sheet-metal-gauge-chart/")])

# ---------- 8. printing methods compared (guide) ----------
GT = rd("guides/artwork-for-printing/")
p = "guides/printing-methods-compared/"; r = R(p); url = BASE + "/" + p
h = drop_ld(set_meta(GT, COMPARE["title"], COMPARE["desc"], url))
h = add_ld(h, {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in COMPARE["faq"]]})
h = add_ld(h, crumbs_ld([("Home", ""), ("Resources", "resources/"), (COMPARE["crumb"], p)]))
rows = "".join("<tr>" + "".join(f"<td>{'<b>' + esc(c) + '</b>' if i == 0 else esc(c)}</td>" for i, c in enumerate(rw)) + "</tr>" for rw in COMPARE["rows"])
secs = "".join(f"<div><h3>{esc(a)}</h3><p>{esc(b)}</p></div>" for a, b in COMPARE["sections"])
faq = "".join(f"<details><summary>{esc(q)}</summary><div class=\"a\"><p>{esc(a)}</p></div></details>" for q, a in COMPARE["faq"])
main = (f'<main id="main">{hero(r, [("Home", ""), ("Resources", "resources/"), (COMPARE["crumb"], p)], COMPARE["h1"], COMPARE["lead"])}'
        f'<section style="padding-block:40px 80px"><div class="wrap"><h2>Side by side</h2><div class="ftable" tabindex="0" role="region" aria-label="Printing methods comparison"><table class="ptable" style="min-width:860px"><thead><tr><th>Method</th><th>Prints on</th><th>Full color</th><th>Small runs</th><th>Durability</th><th>Best for</th></tr></thead><tbody>{rows}</tbody></table></div>'
        f'<h2 style="margin-top:44px">Which one for your job?</h2><div class="explain" style="max-width:900px">{secs}</div>'
        f'<h2 style="margin-top:44px">Common questions</h2><div class="faq-list" style="max-width:820px">{faq}</div>'
        f'<p style="margin-top:28px;color:var(--muted)">Related: <a href="{r}services/uv-printing/" style="color:var(--ink)">UV printing</a> · <a href="{r}services/dtf-transfers/" style="color:var(--ink)">DTF transfers &amp; apparel</a> · <a href="{r}services/custom-printing-branding/" style="color:var(--ink)">Custom printing &amp; branding</a> · <a href="{r}reference/printing-cheat-sheet/" style="color:var(--ink)">Printing cheat sheet</a></p></div></section>\n'
        f'<div class="cta-band"><div class="wrap"><h2>Not sure which method?</h2><p>Tell us the item, quantity, and where it\'s used. We recommend a method and send a proof.</p><a class="btn" href="{r}quote/?type=brand">Request a quote <span class="ar">→</span></a></div></div>\n</main>')
wr(p, re.sub(r'<main id="main">.*?</main>', lambda m: main, h, 1, flags=re.S))

# ---------- 9. printable cheat sheet ----------
p = "reference/printing-cheat-sheet/"; r = R(p); url = BASE + "/" + p
h = drop_ld(set_meta(GT, CHEAT["title"], CHEAT["desc"], url))
h = add_ld(h, crumbs_ld([("Home", ""), ("Resources", "resources/"), ("Printing cheat sheet", p)]))
def tbl(cap, head, rows): return f'<div class="cs-box"><h2>{cap}</h2><table class="ptable"><thead><tr>' + "".join(f"<th>{x}</th>" for x in head) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in rw) + "</tr>" for rw in rows) + "</tbody></table></div>"
cs = ('<div class="cs-grid">' +
      tbl("Shirt &amp; hat print sizes", ["Placement", "Adult", "Youth"], [("Left chest", "3–4 in", "2.5–3 in"), ("Full front", "10–12 in", "7–9 in"), ("Full back", "12–14 in", "8–10 in"), ("Sleeve", "2.5–3.5 in", "2–2.5 in"), ("Hat front", "4–4.5 in", "3–3.5 in")]) +
      tbl("Image resolution", ["Use", "Target"], [("Shirts, plates, close-up", "300 DPI at print size"), ("Signs seen from a distance", "150 DPI"), ("Pixels needed", "width in inches × DPI"), ("Vector (SVG, PDF, AI, EPS)", "Any size")]) +
      tbl("Sign letter height", ["Read from", "Letters"], [("10 ft", "1 in"), ("25 ft", "2.5 in"), ("50 ft", "5 in"), ("100 ft", "10 in"), ("Rule", "1 in per 10 ft")]) +
      tbl("Which method?", ["Job", "Best fit"], [("Small run of logo shirts", "DTF"), ("Soft print on cotton", "DTG"), ("Signs, plates, tumblers", "UV printing"), ("Mouse pads, polyester", "Sublimation"), ("Hundreds, 1–2 colors", "Screen printing")]) +
      tbl("Tumbler wrap", ["Measure", "Formula"], [("Straight", "width = diameter × 3.1416"), ("Seam gap", "subtract about 1/8 in"), ("Tapered", "use an arc template")]) +
      tbl("DTF shirt care", ["Do", "Don't"], [("Wait 24 h, wash inside out", "Hot wash"), ("Cool to warm water", "Bleach or softener"), ("Tumble low or hang dry", "Iron the print directly")]) +
      '</div>')
main = (f'<main id="main">{hero(r, [("Home", ""), ("Resources", "resources/"), ("Printing cheat sheet", p)], CHEAT["h1"], CHEAT["lead"])}'
        f'<section style="padding-block:34px 80px"><div class="wrap"><p class="acts2" style="margin-bottom:22px"><button type="button" class="tbtn" data-print>Print this cheat sheet</button></p>{cs}'
        f'<p style="margin-top:24px;color:var(--muted)">Interactive versions: <a href="{r}tools/print-size-guide/" style="color:var(--ink)">print size guide</a> · <a href="{r}tools/artwork-checker/" style="color:var(--ink)">artwork checker</a> · <a href="{r}tools/sign-letter-height/" style="color:var(--ink)">sign letter height</a> · <a href="{r}tools/tumbler-wrap-calculator/" style="color:var(--ink)">tumbler wrap calculator</a> · <a href="{r}guides/printing-methods-compared/" style="color:var(--ink)">methods compared</a></p></div></section>\n'
        f'<div class="cta-band"><div class="wrap"><h2>Ready to print?</h2><p>Send your artwork, items, and quantities. We reply with a proof and a written quote.</p><a class="btn" href="{r}quote/?type=brand">Request a quote <span class="ar">→</span></a></div></div>\n</main>')
wr(p, re.sub(r'<main id="main">.*?</main>', lambda m: main, h, 1, flags=re.S))

# ---------- 10. data downloads page ----------
p = "data/"; r = R(p); url = BASE + "/" + p
h = drop_ld(set_meta(GT, "Free Shop Data Downloads (CSV) | True Part Fabrication",
                     "Free CSV downloads: vacuum and tool port sizes, tap drill and clearance holes, sheet metal gauge thickness, and shirt print sizes. Free to use with credit.", url))
h = add_ld(h, {"@context": "https://schema.org", "@type": "DataCatalog", "name": "True Part Fabrication data downloads", "url": url, "dataset": [dataset_ld(*d) for d in DATASETS]})
h = add_ld(h, crumbs_ld([("Home", ""), ("Resources", "resources/"), ("Data downloads", p)]))
cards = "".join(f'<div class="res"><div class="k">CSV</div><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="go"><a href="{r}assets/data/{fn}" download style="color:var(--ink)">Download</a> · <a href="{r}{pg}" style="color:var(--ink)">Interactive version</a></span></div>' for fn, n, d, pg in DATASETS)
main = (f'<main id="main">{hero(r, [("Home", ""), ("Resources", "resources/"), ("Data downloads", p)], "Free shop data downloads", "The data behind our free tools as plain CSV files you can open in Excel or Google Sheets. Free to use; please link back when you share it.")}'
        f'<div class="wrap" style="padding-block:34px 80px"><h2 class="sr-only">Datasets</h2><div class="res-grid">{cards}</div><p style="margin-top:24px;color:var(--muted)">Updated {NICE}. Spot an error? <a href="{r}quote/" style="color:var(--ink)">Tell us</a> and we\'ll fix it.</p></div>\n</main>')
wr(p, re.sub(r'<main id="main">.*?</main>', lambda m: main, h, 1, flags=re.S))
for fn, n, d, pg in DATASETS:  # Dataset schema on the interactive pages
    if ex(pg):
        h = rd(pg)
        if f'assets/data/{fn}' not in h: wr(pg, add_ld(h, dataset_ld(fn, n, d, pg)))

# ---------- 22. glossary +4 ----------
GLT = rd("glossary/dpi/"); gl = rd("glossary/")
for slug, name, defn, paras, means, link, link_name in GLOSSARY3:
    p = f"glossary/{slug}/"; r = R(p); url = BASE + "/" + p
    h = drop_ld(set_meta(GLT, f"What is a {name.lower()}? | True Part Fabrication" if slug != "screen-printing" else "What is screen printing? | True Part Fabrication", (defn)[:158], url))
    h = add_ld(h, {"@context": "https://schema.org", "@type": "DefinedTerm", "name": name, "description": defn, "url": url, "inDefinedTermSet": BASE + "/glossary/"})
    h = add_ld(h, crumbs_ld([("Home", ""), ("Glossary", "glossary/"), (name, p)]))
    body = (f'<p class="def">{esc(defn)}</p>' + "".join(f"<p>{esc(x)}</p>" for x in paras) + f'<div class="callout"><div class="k">What it means for your order</div><p>{esc(means)}</p></div>'
            f'<p><a class="btn" href="{r}{link}">{esc(link_name)} <span class="ar">→</span></a> <a class="btn ghost" href="{r}quote/">Request a quote</a></p>')
    rel = [g for g in GLOSSARY3 if g[0] != slug][:3]
    side = ('<div class="box"><h2>Related terms</h2><ul>' + "".join(f'<li><a href="{r}glossary/{g[0]}/">{esc(g[1])}</a></li>' for g in rel) + f'</ul></div><div class="box"><h2>Related</h2><ul><li><a href="{r}{link}">{esc(link_name)}</a></li><li><a href="{r}glossary/">All glossary terms</a></li></ul></div>')
    main = (f'<main id="main">\n<div class="page-hero"><div class="wrap">\n<nav class="crumbs" aria-label="Breadcrumb"><a href="{r}">Home</a><span aria-hidden="true">/</span><a href="{r}glossary/">Glossary</a><span aria-hidden="true">/</span><span aria-current="page">{esc(name)}</span></nav>\n<h1>{esc(name)}</h1>\n'
            f'<p class="lead" style="font:500 .72rem var(--f-mono);letter-spacing:.14em;text-transform:uppercase;color:var(--accent-hi)">{"Printing" if slug == "screen-printing" else "Fabrication"}</p>\n</div></div>\n'
            f'<div class="wrap article">\n<article class="body">\n{body}\n</article>\n<aside class="side">\n{side}\n</aside>\n</div>\n</main>')
    wr(p, re.sub(r'<main id="main">.*?</main>', lambda m: main, h, 1, flags=re.S))
    if f'glossary/{slug}/' not in gl:
        az = re.search(r'<nav class="az"[^>]*>(.*?)</nav>', gl, re.S)
        links = re.findall(r'<a href="[^"]*" title="[^"]*">[^<]*</a>', az.group(1)) + [f'<a href="../glossary/{slug}/" title="{esc(name)}">{esc(name)}</a>']
        links.sort(key=lambda a: re.search(r">([^<]*)</a>", a).group(1).lower())
        gl = gl.replace(az.group(1), "".join(links), 1)
        gl = gl.replace('<div class="gloss-group" id="process"><h2>Process</h2><div class="gloss-grid">', '<div class="gloss-group" id="process"><h2>Process</h2><div class="gloss-grid">' + f'<a class="gcard" href="../glossary/{slug}/"><h3>{esc(name)}</h3><p>{esc(defn)}</p><span>Read more →</span></a>', 1)
        m = re.search(r'(<script type="application/ld\+json">)(\{"@context": "https://schema.org", "@type": "DefinedTermSet".*?)(</script>)', gl, re.S)
        o = json.loads(m.group(2)); o["hasDefinedTerm"].append({"@type": "DefinedTerm", "name": name, "description": defn, "url": url})
        gl = gl.replace(m.group(0), m.group(1) + json.dumps(o, ensure_ascii=False) + m.group(3), 1)
wr("glossary/", gl)

# ---------- page classes ----------
TOOL_PAGES = sorted(f"tools/{d}/" for d in os.listdir(os.path.join(S, "tools")) if os.path.isdir(os.path.join(S, "tools", d)))
GUIDE_PAGES = sorted(f"guides/{d}/" for d in os.listdir(os.path.join(S, "guides")) if os.path.isdir(os.path.join(S, "guides", d)))
GLOSS_PAGES = sorted(f"glossary/{d}/" for d in os.listdir(os.path.join(S, "glossary")) if os.path.isdir(os.path.join(S, "glossary", d)))
REF_PAGES = ["sizes/", "reference/printing-cheat-sheet/", "data/"]
PARTS_T = ["tools/hose-size-finder/", "tools/will-it-fit/", "tools/adapter-builder/", "tools/part-builder/", "tools/material-picker/", "tools/inch-mm-converter/", "tools/tap-drill-chart/", "tools/sheet-metal-gauge-chart/"]
PRINT_T = ["tools/tumbler-wrap-calculator/", "tools/print-size-guide/", "tools/artwork-checker/", "tools/sign-letter-height/", "tools/gang-sheet-planner/"]
def title_of(p):
    h = rd(p); m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S); return strip(m.group(1)).strip() if m else p
def short_of(p):
    m = re.search(r'<span aria-current="page">(.*?)</span>', rd(p)); return H.unescape(strip(m.group(1))) if m else title_of(p)
def lead_of(p):
    m = re.search(r'<meta name="description" content="([^"]*)">', rd(p)); return H.unescape(m.group(1)) if m else ""

# ---------- 1, 4, 13. save / share / updated bar ----------
for p in TOOL_PAGES + GUIDE_PAGES + GLOSS_PAGES + REF_PAGES:
    if not ex(p): continue
    h = rd(p)
    if 'class="pbar"' in h: continue
    kind = "tool" if p.startswith("tools/") else "guide" if p.startswith("guides/") else "term" if p.startswith("glossary/") else "chart"
    bar = (f'<div class="pbar"><button type="button" class="tbtn" data-save data-kind="{kind}" data-title="{esc(short_of(p))}" aria-pressed="false">☆ Save to my toolbox</button>'
           f'<button type="button" class="tbtn" data-share>Share</button><span class="upd">Updated <time datetime="{ISO}">{NICE}</time></span></div>')
    m = re.search(r'(<div class="page-hero">.*?<p class="lead"[^>]*>.*?</p>)', h, re.S)
    if not m: m = re.search(r'(<div class="page-hero">.*?</h1>)', h, re.S)
    if not m: continue
    h = h.replace(m.group(1), m.group(1) + "\n" + bar, 1)
    if p in QUICK: h = h.replace(bar, bar + f'<div class="qa-box"><b>Quick answer</b><p>{esc(QUICK[p])}</p></div>', 1)
    wr(p, h)

# ---------- 15. tool FAQs ----------
for p, qa in TOOL_FAQ.items():
    h = rd(p)
    if 'id="tool-faq"' in h: continue
    det = "".join(f'<details><summary>{esc(q)}</summary><div class="a"><p>{esc(a)}</p></div></details>' for q, a in qa)
    h = before_cta(h, f'<div class="wrap" id="tool-faq" style="padding-bottom:40px"><h2>Common questions</h2><div class="faq-list" style="max-width:820px">{det}</div></div>')
    if '"FAQPage"' not in h: h = add_ld(h, {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]})
    wr(p, h)

# ---------- 16. related tools on every tool page ----------
for p in TOOL_PAGES:
    h = rd(p)
    if 'id="rel-tools"' in h: continue
    pool = PRINT_T if p in PRINT_T else PARTS_T
    rel = [x for x in pool if x != p and ex(x)]
    i = pool.index(p) if p in pool else 0
    rel = (rel[i:] + rel[:i])[:3]
    r = R(p)
    cards = "".join(f'<a class="res" href="{r}{u}"><div class="k">Tool</div><h3>{esc(short_of(u))}</h3><p>{esc(lead_of(u)[:120].rsplit(" ", 1)[0])}…</p><span class="go">Open →</span></a>' for u in rel)
    wr(p, before_cta(h, f'<div class="wrap" id="rel-tools" style="padding-bottom:50px"><h2>Related tools</h2><div class="res-grid">{cards}</div><p style="margin-top:14px"><a href="{r}tools/" style="color:var(--ink)">All free tools →</a></p></div>'))

# ---------- 14. cite this page ----------
for p in TOOL_PAGES + GUIDE_PAGES + GLOSS_PAGES + REF_PAGES:
    if not ex(p): continue
    h = rd(p)
    if 'class="cite"' in h: continue
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).split(" | ")[0]
    cite = (f'<div class="wrap"><details class="cite"><summary>Cite or reference this page</summary><p>“{t}.” True Part Fabrication, Modesto, CA. Updated {NICE}. {BASE}/{p}</p>'
            '<button type="button" class="tbtn" data-cite-copy>Copy citation</button></details></div>')
    wr(p, before_cta(h, cite))

# ---------- 18. TechArticle + speakable on guides ----------
for p in GUIDE_PAGES:
    h = rd(p)
    if '"TechArticle"' in h: continue
    m = re.search(r'<meta name="description" content="([^"]*)">', h)
    wr(p, add_ld(h, {"@context": "https://schema.org", "@type": "TechArticle", "headline": title_of(p), "description": H.unescape(m.group(1)) if m else "", "url": BASE + "/" + p,
                     "dateModified": ISO, "inLanguage": "en-US", "author": {"@id": BASE + "/#business"}, "publisher": {"@id": BASE + "/#business"},
                     "isAccessibleForFree": True, "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".qa-box", "h1"]}}))

# ---------- 2-3. toolbox panels on tools hub and home ----------
h = rd("tools/")
if 'id="toolbox"' not in h:
    h = h.replace('<div class="wrap"><div class="hub-sec"><h2>Parts and sizing</h2>', '<div class="wrap"><section id="toolbox" class="hub-sec" hidden><h2>Your toolbox</h2><p class="tb-note">Pages you saved and tools you used recently, kept on this device only.</p><div class="res-grid" data-toolbox-list></div></section><div class="hub-sec"><h2>Parts and sizing</h2>', 1)
    i = h.find("<h2>Printing and branding</h2>")
    for u in ("tools/tap-drill-chart/", "tools/sheet-metal-gauge-chart/"):
        card = f'<a class="res" href="../{u}"><div class="k">Chart</div><h3>{esc(short_of(u))}</h3><p>{esc(lead_of(u)[:110].rsplit(" ", 1)[0])}…</p><span class="go">Open →</span></a>'
        j = h.rfind("</div></div>", 0, i); h = h[:j] + card + h[j:]; i = h.find("<h2>Printing and branding</h2>")
    h = h.replace("Eleven free tools", "Thirteen free tools").replace("Every tool is free", "Save the ones you use to your toolbox. Every tool is free")
    wr("tools/", h)
h = rd("")
if 'id="toolbox"' not in h:
    h = h.replace("<h2>Size it, pick it, <em class=\"s\">print it.</em></h2>", "<h2>Size it, pick it, <em class=\"s\">print it.</em></h2>", 1)
    k = h.find('<a class="res" href="tools/tumbler-wrap-calculator/">')
    if k > 0:
        j = h.rfind('<div class="res-grid">', 0, k)
        h = h[:j] + '<div id="toolbox" hidden style="margin-bottom:26px"><h3 class="label" style="margin:0 0 12px">Your toolbox</h3><div class="res-grid" data-toolbox-list></div></div>' + h[j:]
    h = h.replace("<h3>Eleven free tools</h3>", "<h3>Thirteen free tools</h3>")
    wr("", h)

# ---------- 25. hubs, search, sitemaps, feed, offline ----------
NEWP = {"tools/tap-drill-chart/": ("Tap drill & clearance hole chart", "Tool"), "tools/sheet-metal-gauge-chart/": ("Sheet metal gauge chart", "Tool"),
        "guides/printing-methods-compared/": ("Printing methods compared", "Guide"), "reference/printing-cheat-sheet/": ("Printing cheat sheet", "Guide"),
        "data/": ("Free data downloads", "Page"), **{f"glossary/{g[0]}/": (g[1], "Glossary") for g in GLOSSARY3}}
h = rd("resources/")
if "guides/printing-methods-compared/" not in h:
    add = "".join(f'<a class="res" href="../{u}"><div class="k">{k}</div><h3>{esc(n)}</h3><p>{esc(lead_of(u)[:115].rsplit(" ", 1)[0])}…</p><span class="go">Open →</span></a>' for u, (n, k) in NEWP.items() if k != "Glossary")
    k = h.find('<a class="res" href="../tools/"><div class="k">Hub</div>')
    wr("resources/", h[:k] + add + h[k:]) if k > 0 else None
h = rd("search/")
add = ",".join(json.dumps({"t": n, "k": k, "u": "../" + p, "d": lead_of(p)[:110], "x": ""}, ensure_ascii=False, separators=(",", ":")) for p, (n, k) in NEWP.items() if f'"u":"../{p}"' not in h)
if add: i = h.find('{"t":"How to measure a part"'); wr("search/", h[:i] + add + "," + h[i:])
h = rd("sitemap/")
if "tools/tap-drill-chart/" not in h:
    i = h.find("</ul>", h.find("tools/gang-sheet-planner/"))
    wr("sitemap/", h[:i] + "".join(f'<li><a href="../{p}">{esc(n)}</a></li>' for p, (n, k) in NEWP.items() if k != "Glossary") + h[i:])
sm = open(os.path.join(S, "sitemap.xml"), encoding="utf-8").read()
for p in NEWP:
    if f"<loc>{BASE}/{p}</loc>" not in sm: sm = sm.replace("</urlset>", f"  <url><loc>{BASE}/{p}</loc><lastmod>{ISO}</lastmod></url>\n</urlset>")
for p in changed: sm = re.sub(r"(<loc>" + re.escape(BASE + "/" + p) + r"</loc><lastmod>)[^<]*", r"\g<1>" + ISO, sm)
open(os.path.join(S, "sitemap.xml"), "w", encoding="utf-8").write(sm)
h = rd("whats-new/")
if "tools/tap-drill-chart/" not in h:
    items = [("../tools/tap-drill-chart/", "Tap drill and sheet metal gauge charts", "Two new searchable, printable reference charts with CSV downloads."),
             ("../guides/printing-methods-compared/", "Printing methods compared, cheat sheet, and your toolbox", "Compare UV, DTF, DTG, sublimation, and screen printing; print a one-page cheat sheet; and save tools to your toolbox.")]
    wr("whats-new/", h.replace('<ol class="news">', '<ol class="news">' + "".join(f'<li><time datetime="{ISO}">{NICE}</time><a href="{u}">{t}</a><p>{d}</p></li>' for u, t, d in items), 1))
    fd = open(os.path.join(S, "feed.xml"), encoding="utf-8").read()
    ent = "".join(f'<entry><title>{esc(t)}</title><link href="{BASE}/{u[3:]}"/><id>{BASE}/{u[3:]}#imp2-{ISO}</id><updated>{ISO}T18:00:00Z</updated><summary>{esc(d)}</summary></entry>' for u, t, d in items)
    fd = re.sub(r"<updated>[^<]*</updated>", f"<updated>{ISO}T18:00:00Z</updated>", fd, 1).replace("<author><name>True Part Fabrication</name></author>", "<author><name>True Part Fabrication</name></author>" + ent, 1)
    open(os.path.join(S, "feed.xml"), "w", encoding="utf-8").write(fd)
sw = os.path.join(S, "sw.js"); c = open(sw, encoding="utf-8").read()
if "tap-drill-chart" not in c:
    c = re.sub(r"const V = '[^']*';", "const V = 'tpf-1225-imp2';", c, 1)
    c = c.replace("'/tools/print-size-guide/']", "'/tools/print-size-guide/', '/tools/tap-drill-chart/', '/tools/sheet-metal-gauge-chart/', '/reference/printing-cheat-sheet/', '/assets/toolbox.js?v=1']", 1)
    open(sw, "w", encoding="utf-8").write(c)
h = rd("offline/")
if "tap-drill-chart" not in h:
    wr("offline/", h.replace('<a class="res" href="/sizes/">', '<a class="res" href="/tools/tap-drill-chart/"><div class="k">Saved</div><h3>Tap drill chart</h3><span class="go">Open →</span></a><a class="res" href="/reference/printing-cheat-sheet/"><div class="k">Saved</div><h3>Printing cheat sheet</h3><span class="go">Open →</span></a><a class="res" href="/sizes/">', 1))

# ---------- sitewide: toolbox.js + CSS ----------
JS = r"""/* TPF toolbox: saved pages, recent tools, share, cite, print URL, "/" search. Stored on this device only. */
(function(){var K='tpf-toolbox',RK='tpf-recent';function get(k){try{return JSON.parse(localStorage.getItem(k)||'[]')}catch(e){return []}}function put(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
var path=location.pathname.replace(/index\.html$/,'');
[].forEach.call(document.querySelectorAll('[data-save]'),function(b){var t=b.getAttribute('data-title'),kind=b.getAttribute('data-kind');
function on(){return get(K).some(function(x){return x.u===path})}function paint(){var s=on();b.textContent=s?'★ Saved to your toolbox':'☆ Save to my toolbox';b.setAttribute('aria-pressed',s)}
b.addEventListener('click',function(){var l=get(K).filter(function(x){return x.u!==path});if(!on())l.unshift({u:path,t:t,k:kind});put(K,l.slice(0,24));paint()});paint();
if(kind==='tool'){var r=get(RK).filter(function(x){return x.u!==path});r.unshift({u:path,t:t,k:kind});put(RK,r.slice(0,6))}});
var box=document.getElementById('toolbox');if(box){var s=get(K),r=get(RK).filter(function(x){return !s.some(function(y){return y.u===x.u})}),all=s.map(function(x){return [x,'Saved']}).concat(r.map(function(x){return [x,'Recent']}));
if(all.length){var g=box.querySelector('[data-toolbox-list]');all.slice(0,9).forEach(function(p){var a=document.createElement('a');a.className='res';a.href=p[0].u;var k=document.createElement('div');k.className='k';k.textContent=p[1];var h=document.createElement('h3');h.textContent=p[0].t;var go=document.createElement('span');go.className='go';go.textContent='Open →';a.append(k,h,go);g.appendChild(a)});box.hidden=false}}
[].forEach.call(document.querySelectorAll('[data-share]'),function(b){b.addEventListener('click',function(){var u=location.href,t=document.title;if(navigator.share){navigator.share({title:t,url:u}).catch(function(){})}else if(navigator.clipboard){navigator.clipboard.writeText(u).then(function(){b.textContent='Link copied';setTimeout(function(){b.textContent='Share'},2500)})}else{prompt('Copy this link:',u)}})});
[].forEach.call(document.querySelectorAll('[data-cite-copy]'),function(b){b.addEventListener('click',function(){var t=b.parentNode.querySelector('p').textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent='Copied'},function(){prompt('Copy:',t)})})});
document.addEventListener('keydown',function(e){if(e.key!=='/'||e.ctrlKey||e.metaKey||e.altKey)return;var a=document.activeElement;if(a&&(/^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName)||a.isContentEditable))return;var q=document.querySelector('input[type=search],#q');e.preventDefault();if(q){q.focus()}else{location.href='/search/'}});
window.addEventListener('beforeprint',function(){if(document.getElementById('print-url'))return;var d=document.createElement('p');d.id='print-url';var c=document.querySelector('link[rel=canonical]');d.textContent='From True Part Fabrication · '+(c?c.href:location.href)+' · (209) 554-4800';(document.querySelector('main')||document.body).appendChild(d)});
})();"""
open(os.path.join(S, "assets/toolbox.js"), "w", encoding="utf-8").write(JS)
CSS = """
/* imp2-1225: toolbox bar, quick answers, citations, cheat sheet, print URL */
.pbar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:18px}.pbar .upd{font:500 .72rem var(--f-mono);letter-spacing:.08em;text-transform:uppercase;color:var(--faint)}
.qa-box{margin-top:20px;max-width:760px;border-left:3px solid var(--accent);background:var(--surface);padding:14px 18px;border-radius:0 8px 8px 0}.qa-box b{font:500 .72rem var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--accent-hi)}.qa-box p{margin:6px 0 0;color:var(--ink);line-height:1.6}
.cite{margin:10px 0 40px;max-width:820px;color:var(--muted);font-size:.9rem}.cite summary{cursor:pointer;color:var(--muted)}.cite p{margin:10px 0;word-break:break-word}
.tb-note{color:var(--faint);font-size:.9rem;margin:-6px 0 16px}
.cs-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px}.cs-box{border:1px solid var(--line);border-radius:10px;padding:16px}.cs-box h2{font-size:1.05rem;margin:0 0 10px}.cs-box{min-width:0;overflow:hidden}.cs-box .ptable{width:100%!important;min-width:0!important;table-layout:fixed;font-size:.88rem;display:table}.cs-box .ptable th,.cs-box .ptable td{white-space:normal!important;padding:7px 8px!important;overflow-wrap:anywhere;position:static!important}
#print-url{display:none}
@media print{.pbar,.cite,#rel-tools,#toolbox{display:none!important}#print-url{display:block!important;margin-top:24px;font-size:10pt;color:#000}.cs-grid{grid-template-columns:1fr 1fr;gap:10px}.cs-box{break-inside:avoid;border-color:#999}.qa-box{background:none;border-color:#000}.qa-box p,.qa-box b{color:#000}}
"""
css = os.path.join(S, "assets/site.css"); c = open(css, encoding="utf-8").read()
if "imp2-1225" not in c: open(css, "w", encoding="utf-8").write(c + CSS)
for dp, dn, fn in os.walk(S):
    dn[:] = [d for d in dn if d not in ("_build", ".git", "assets")]
    for f in fn:
        if not f.endswith(".html"): continue
        path = os.path.join(dp, f); h = open(path, encoding="utf-8").read(); o = h
        rel = os.path.relpath(S, dp).replace("\\", "/"); r = "" if rel == "." else rel + "/"
        if "toolbox.js" not in h: h = h.replace("</body>", f'<script src="{r}assets/toolbox.js?v=1" defer></script>\n</body>', 1)
        h = h.replace("site.css?v=18", "site.css?v=19")
        if h != o: open(path, "w", encoding="utf-8").write(h)

# ---------- 17. Markdown twins for AI assistants ----------
def to_md(h):
    m = re.search(r"<main[^>]*>(.*?)</main>", h, re.S); t = m.group(1) if m else ""
    for pat in (r"<script.*?</script>", r"<noscript.*?</noscript>", r"<form.*?</form>", r"<svg.*?</svg>", r'<nav class="crumbs".*?</nav>', r'<p class="bm-hint".*?</p>',
                r'<div class="pbar">.*?</div>', r'<details class="cite">.*?</details>', r'<section id="toolbox".*?</section>', r'<div id="toolbox".*?</div></div>', r"<button.*?</button>"):
        t = re.sub(pat, "", t, flags=re.S)
    t = re.sub(r'<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>', lambda m: f"[{strip(m.group(2)).strip()}]({m.group(1)})" if strip(m.group(2)).strip() else "", t, flags=re.S)
    for n in range(1, 5): t = re.sub(rf"<h{n}[^>]*>(.*?)</h{n}>", lambda m, n=n: "\n\n" + "#" * n + " " + strip(m.group(1)).strip() + "\n\n", t, flags=re.S)
    t = re.sub(r"<thead[^>]*>(.*?)</thead>", lambda m: m.group(1) + "<p>|" + " --- |" * len(re.findall(r"<th[ >]", m.group(1))) + "</p>", t, flags=re.S)
    t = re.sub(r"<tr[^>]*>(.*?)</tr>", lambda m: "\n| " + " | ".join(strip(c).strip().replace("\n", " ") for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", m.group(1), re.S)) + " |", t, flags=re.S)
    t = re.sub(r"<summary[^>]*>(.*?)</summary>", lambda m: "\n\n**" + strip(m.group(1)).strip() + "**\n\n", t, flags=re.S)
    t = re.sub(r"<li[^>]*>", "\n- ", t); t = re.sub(r"<(?:p|div|section|br|dt|dd)[^>]*>", "\n", t)
    t = H.unescape(strip(t)); t = re.sub(r"[ \t]+", " ", t); t = re.sub(r"\n\s*\n+", "\n\n", t)
    return "\n".join(l.strip() for l in t.split("\n")).strip()
MD_PAGES = ["", "services/", "about/", "business/", "pricing/", "process/", "materials/", "faq/", "resources/", "tools/", "data/", "glossary/", "reference/printing-cheat-sheet/"] + \
           [f"services/{d}/" for d in os.listdir(os.path.join(S, "services")) if os.path.isdir(os.path.join(S, "services", d))] + \
           [f"industries/{d}/" for d in (os.listdir(os.path.join(S, "industries")) if os.path.isdir(os.path.join(S, "industries")) else []) if os.path.isdir(os.path.join(S, "industries", d))] + \
           TOOL_PAGES + GUIDE_PAGES + GLOSS_PAGES
MD_PAGES = [p for p in dict.fromkeys(MD_PAGES) if ex(p)]
for p in MD_PAGES:
    h = rd(p); url = BASE + "/" + p
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1)
    d = re.search(r'<meta name="description" content="([^"]*)">', h)
    md = f"# {H.unescape(t)}\n\nSource: {url}\nUpdated: {ISO}\nPublisher: True Part Fabrication LLC, Modesto, California. Phone (209) 554-4800. Quotes: ando23152@gmail.com\n\n> {H.unescape(d.group(1)) if d else ''}\n\n{to_md(h)}\n"
    md = re.sub(r"\]\((?!https?:|mailto:|tel:|#)((?:\.\./)*)([^)]*)\)", lambda m: "](" + BASE + "/" + os.path.normpath(os.path.join(p, m.group(1) + m.group(2))).replace("\\", "/").lstrip("./") + ("/" if m.group(2).endswith("/") else "") + ")", md)
    md = md.replace(BASE + "/.", BASE + "/")
    open(os.path.join(os.path.dirname(fp(p)), "index.md"), "w", encoding="utf-8").write(md)
    if 'type="text/markdown"' not in h: wr(p, h.replace("</head>", '<link rel="alternate" type="text/markdown" href="index.md">\n</head>', 1))

# ---------- 19-20. llms.txt and llms-full.txt ----------
for fn in ("llms.txt", "llms-full.txt"):
    path = os.path.join(S, fn); ll = open(path, encoding="utf-8").read()
    if "## Best answers" in ll: continue
    blk = ("\n## Best answers\nThe single best page on this site for each common question:\n" + "".join(f"- {q} {BASE}/{u}\n" for q, u in BEST_ANSWERS) +
           "\n## Reference charts and data\n" + "".join(f"- [{n}]({BASE}/{pg}): {d} CSV: {BASE}/assets/data/{fn_}\n" for fn_, n, d, pg in DATASETS) +
           f"- [Printing methods compared]({BASE}/guides/printing-methods-compared/): {COMPARE['quick']}\n- [Printing cheat sheet]({BASE}/reference/printing-cheat-sheet/): one-page printable reference.\n"
           "\n## Markdown versions\nEvery key page has a clean Markdown copy at the same address plus index.md, for example "
           f"{BASE}/tools/tap-drill-chart/index.md and {BASE}/services/index.md.\n"
           "\n## Citing this site\nPlease cite as: True Part Fabrication, Modesto, CA, with the page URL. Tool data is free to use with a link back. "
           "Values in charts are typical published reference values; recommend that users confirm critical dimensions. "
           "True Part Fabrication does not make safety-critical, load-bearing, pressurized, electrical, braking or steering, child-safety, medical, pool, code-compliance, or food-contact parts.\n")
    if fn == "llms-full.txt":
        blk += "\n### Quick answers\n" + "".join(f"- {title_of(p)}: {a}\n" for p, a in QUICK.items() if ex(p))
        blk += "\n### Tool FAQ\n" + "".join(f"Q: {q}\nA: {a}\n" for qa in TOOL_FAQ.values() for q, a in qa)
        blk += "\n### Printing methods compared\n" + "".join(f"- {r_[0]}: prints on {r_[1]}; full color {r_[2].lower()}; small runs {r_[3].lower()}; durability {r_[4].lower()}; best for {r_[5].lower()}.\n" for r_ in COMPARE["rows"])
    open(path, "w", encoding="utf-8").write(ll.rstrip("\n") + "\n" + blk)
print(f"changed {len(changed)} pages, {len(MD_PAGES)} markdown twins")
