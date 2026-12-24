"""Pass for AI answer engines and agents (ChatGPT, Claude, Grok, Perplexity, Gemini, Copilot), Dec 24, 2026.
Usage: python3 ai_pass.py SITE_DIR   (run after seo_pass.py; safe to run twice)
- Richer business data (services catalog, legal name, expertise) wherever the business schema appears
- Product pages: manufacturer, material, "compatible with" as structured properties
- AboutPage schema (no visible changes: everything here is for crawlers and AI agents)
- dateModified on core pages; llms.txt rewritten; llms-full.txt (full text of key pages for AI agents)
"""
import os, re, sys, json, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import NEW_PAGES, GLOSSARY

S = os.path.abspath(sys.argv[1])
BASE = "https://truepart-fabrication.onrender.com"
TODAY = "2026-12-24"
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
def fp(p): return os.path.join(S, p, "index.html") if p else os.path.join(S, "index.html")
def rd(p): return open(fp(p), encoding="utf-8").read()
def wr(p, h): open(fp(p), "w", encoding="utf-8").write(h)
def ldtag(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace("</", "<\\/") + "</script>"

SERVICES = [("services/replacement-parts/", "Replacement parts", "Discontinued and hard-to-find plastic parts measured, modeled, and remade."),
            ("services/custom-fabrication/", "Custom fabrication", "Custom brackets, mounts, jigs, fixtures, organizers, and prototypes."),
            ("services/multi-material-parts/", "Multi-material parts", "Rigid and flexible materials, or up to four colors, in one part."),
            ("services/electronics-enclosures/", "Electronics and enclosures", "Custom enclosures for circuit boards and low-voltage devices."),
            ("services/small-batch-manufacturing/", "Small-batch manufacturing", "Five to five hundred parts, no molds, no large minimums."),
            ("services/sheet-metal-parts/", "Sheet metal parts", "Laser-cut and formed steel, stainless, and aluminum brackets, plates, and covers."),
            ("services/custom-printing-branding/", "Custom printing and branding", "Logo shirts, mouse pads, and promo items in small runs."),
            ("services/uv-printing/", "UV printing", "Full-color printing on signs, name plates, awards, and tumblers."),
            ("services/dtf-transfers/", "DTF transfers and apparel", "DTF transfers and direct-to-garment printing for crew shirts, hats, and bags.")]

# ---------- 1. business schema ----------
def enrich(o):
    if o.get("@type") != "LocalBusiness": return o
    o["legalName"] = "True Part Fabrication LLC"
    o["alternateName"] = ["True Part Fabrication", "TPF", "True Part"]
    o["slogan"] = "The part that fits."
    o["description"] = ("Custom manufacturing shop in Modesto, California: replacement and custom parts, multi-material parts, enclosures, "
                        "small-batch runs, sheet metal parts, UV printing, and DTF transfers for Central Valley businesses. Ships anywhere in the United States.")
    o["email"] = "ando23152@gmail.com"
    o["knowsAbout"] = ["Additive manufacturing", "Replacement parts", "Reverse engineering", "Discontinued plastic parts", "Jigs and fixtures",
                       "Custom brackets", "Multi-material printing", "TPU flexible parts", "Electronics enclosures", "Small-batch manufacturing",
                       "Sheet metal parts", "UV printing", "DTF transfers", "Dye sublimation", "Shop vacuum and dust collection hose sizes"]
    o["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": "True Part Fabrication services", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "description": d, "url": BASE + "/" + u}} for u, n, d in SERVICES]}
    o["makesOffer"] = {"@type": "Offer", "description": "Written quote before any work; free reprint if a part doesn't fit.", "priceCurrency": "USD",
                       "priceSpecification": {"@type": "PriceSpecification", "minPrice": 75, "priceCurrency": "USD", "description": "Typical business job $75 to $800 or more"}}
    return o

for dp, dn, fn in os.walk(S):
    dn[:] = [d for d in dn if d not in ("_build", ".git", "assets")]
    for f in fn:
        if not f.endswith(".html"): continue
        path = os.path.join(dp, f); h = open(path, encoding="utf-8").read(); o = h
        rel = os.path.relpath(path, S).replace(os.sep, "/")
        def fix(m):
            try: obj = json.loads(m.group(1))
            except Exception: return m.group(0)
            t = obj.get("@type")
            if t == "LocalBusiness": obj = enrich(obj)
            elif t == "Product" and rel.startswith("parts/"):
                obj["manufacturer"] = {"@id": BASE + "/#business"}
                d = obj.get("description", "")
                mm = re.search(r"Compatible (.+?) replacement", d); mat = re.search(r"Made in ([A-Za-z0-9-]+)", d)
                props = []
                if mm: props.append({"@type": "PropertyValue", "name": "Compatible with", "value": mm.group(1)})
                if mat: obj["material"] = mat.group(1)
                props.append({"@type": "PropertyValue", "name": "Genuine brand part", "value": "No. Compatible aftermarket part made by True Part Fabrication"})
                props.append({"@type": "PropertyValue", "name": "Fit guarantee", "value": "Free reprint if it doesn't fit"})
                obj["additionalProperty"] = props
                obj["category"] = "Compatible replacement part"
            else: return m.group(0)
            return ldtag(obj)
        h = LD.sub(fix, h)
        if h != o: open(path, "w", encoding="utf-8").write(h)

# ---------- 2. dateModified on core pages ----------
CORE = ["", "about/", "business/", "services/", "process/", "materials/", "faq/", "pricing/"] + [u for u, _, _ in SERVICES] + \
       [f"industries/{x}/" for x in ("food-processing", "agriculture", "warehouse-cold-storage", "industrial-shops")]
for p in CORE:
    if not os.path.exists(fp(p)): continue
    h = rd(p)
    if '"@type": "WebPage", "url"' in h or '"@type": "AboutPage", "url"' in h: continue
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1)
    wp = {"@context": "https://schema.org", "@type": "AboutPage" if p == "about/" else "WebPage", "url": BASE + "/" + p, "name": H.unescape(t),
          "dateModified": TODAY, "inLanguage": "en", "isPartOf": {"@type": "WebSite", "url": BASE + "/"}, "about": {"@id": BASE + "/#business"},
          "publisher": {"@id": BASE + "/#business"}}
    wr(p, h.replace("</head>", ldtag(wp).replace('"@type": "' + wp["@type"] + '", "url"', '"@type": "' + wp["@type"] + '", "url"') + "\n</head>", 1))

# ---------- 3. Key facts (used in llms.txt only; nothing visible changes) ----------
FACTS = [("Business", "True Part Fabrication LLC, a custom manufacturing shop"), ("Location", "Modesto, California (Stanislaus County)"),
         ("Opening date", "January 1, 2027 (quote requests accepted now)"),
         ("Service area", "Modesto, Ceres, Turlock, Manteca, Tracy, and Stockton, with on-site measuring; ships anywhere in the United States"),
         ("What we make", "Replacement and custom parts, multi-material parts, enclosures, small-batch runs, sheet metal parts, UV printing, DTF transfers, and custom branded items"),
         ("Materials", "PETG, ASA, TPU (85A to 95A), carbon-fiber nylon, PLA; steel, stainless, and aluminum sheet through a partner shop"),
         ("Pricing", "A written quote before any work; most business jobs run about $75 to $800 or more"),
         ("Fit guarantee", "If a part doesn't fit, we reprint it free"),
         ("What we don't make", "Safety-critical, load-bearing, pressurized, electrical, braking or steering, child-safety, medical, pool-safety, code-compliance, or food-contact parts"),
         ("Compatible parts", "Aftermarket parts made by us, not genuine brand parts; brand names show fit only"),
         ("Contact", '<a href="../quote/">Quote form</a> · <a href="tel:+12095544800">(209) 554-4800</a> · <a href="https://www.ebay.com/usr/truepartfabrication" target="_blank" rel="noopener">eBay store</a>')]
# ---------- 4. llms.txt and llms-full.txt ----------
def main_text(p):
    h = rd(p); m = re.search(r"<main.*?</main>", h, re.S)
    if not m: return ""
    t = m.group(0)
    t = re.sub(r"<(script|style|svg|form|nav|template)[^>]*>.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r"<h1[^>]*>(.*?)</h1>", lambda x: "\n# " + re.sub("<[^>]+>", "", x.group(1)) + "\n", t, flags=re.S)
    t = re.sub(r"<h2[^>]*>(.*?)</h2>", lambda x: "\n## " + re.sub("<[^>]+>", "", x.group(1)) + "\n", t, flags=re.S)
    t = re.sub(r"<h3[^>]*>(.*?)</h3>", lambda x: "\n### " + re.sub("<[^>]+>", "", x.group(1)) + "\n", t, flags=re.S)
    t = re.sub(r"<summary[^>]*>(.*?)</summary>", lambda x: "\n**" + re.sub("<[^>]+>", "", x.group(1)) + "**\n", t, flags=re.S)
    t = re.sub(r"</b>\s*<span[^>]*>", ": ", t); t = re.sub(r"</dt>\s*<dd[^>]*>", ": ", t); t = re.sub(r"<dt[^>]*>", "\n- ", t)
    t = re.sub(r"<li[^>]*>", "\n- ", t); t = re.sub(r"<tr[^>]*>", "\n", t); t = re.sub(r"</t[hd]>", " | ", t)
    t = re.sub(r"</(p|div|section|ul|ol|table|details)>", "\n", t)
    t = H.unescape(re.sub(r"<[^>]+>", "", t))
    t = re.sub(r"Link to this answer", "", t)
    t = "\n".join(l.strip() for l in t.split("\n")); t = re.sub(r"\n{3,}", "\n\n", t)
    t = re.sub(r"(?m)^Home\s*/.*$", "", t)
    return t.strip()

FULL = ["about/", "services/"] + [u for u, _, _ in SERVICES] + ["business/"] + [f"industries/{x}/" for x in ("food-processing", "agriculture", "warehouse-cold-storage", "industrial-shops")] + \
       ["process/", "pricing/", "materials/", "faq/", "guides/shop-vac-hose-sizes/", "guides/how-to-measure-a-part/", "guides/replacing-a-discontinued-plastic-part/",
        "guides/vacuum-adapter-fit-problems/", "terms/"]
out = [f"# True Part Fabrication: full text of key pages\n\nSource: {BASE}/ · Updated {TODAY} · Short version: {BASE}/llms.txt\n"]
for p in FULL:
    if os.path.exists(fp(p)): out.append(f"\n---\n\nURL: {BASE}/{p}\n\n" + main_text(p))
open(os.path.join(S, "llms-full.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")

brands = sorted({re.sub(r"[^/]+/index\.html$", "", "") or d for d in os.listdir(os.path.join(S, "brands")) if os.path.isdir(os.path.join(S, "brands", d))})
nparts = len([d for d in os.listdir(os.path.join(S, "parts")) if os.path.isdir(os.path.join(S, "parts", d))])
L = [f"# True Part Fabrication",
     "",
     "> True Part Fabrication LLC is a custom manufacturing shop in Modesto, California. It makes replacement and custom parts, multi-material parts, enclosures, small-batch runs, sheet metal parts, UV-printed signs and items, and DTF-printed apparel for businesses in the Central Valley, and ships anywhere in the United States. Opening January 1, 2027; quote requests are accepted now. Phone (209) 554-4800.",
     "",
     "## Key facts",
     ""] + [f"- {k}: {re.sub('<[^>]+>', '', v)}" for k, v in FACTS[:-1]] + [
     "- Contact: quote form at " + BASE + "/quote/ · phone (209) 554-4800 · eBay store https://www.ebay.com/usr/truepartfabrication",
     "",
     "## Services", ""] + [f"- [{n}]({BASE}/{u}): {d}" for u, n, d in SERVICES] + [
     "",
     "## Industries", "",
     f"- [Food processing]({BASE}/industries/food-processing/): sensor mounts, brackets, guides, line-side holders (non-food-contact)",
     f"- [Agriculture]({BASE}/industries/agriculture/): clips, covers, spacers, mounts for growers and equipment dealers",
     f"- [Warehouse and cold storage]({BASE}/industries/warehouse-cold-storage/): label holders, scanner mounts, cable guides in cold-tolerant materials",
     f"- [Industrial shops]({BASE}/industries/industrial-shops/): jigs, fixtures, dust collection fittings",
     f"- [For business]({BASE}/business/)",
     "",
     "## Compatible parts catalog", "",
     f"- [All compatible parts]({BASE}/parts/): {nparts} parts by brand and part number (compatible aftermarket parts, not genuine brand parts)"] + \
    [f"- [{b.replace('-', ' ').title()} parts]({BASE}/brands/{b}/)" for b in brands] + [
     f"- [Part sets]({BASE}/bundles/)",
     "",
     "## Guides and reference", "",
     f"- [Shop vac hose sizes by brand]({BASE}/guides/shop-vac-hose-sizes/)",
     f"- [How to measure a part for a replacement]({BASE}/guides/how-to-measure-a-part/)",
     f"- [How to replace a discontinued plastic part]({BASE}/guides/replacing-a-discontinued-plastic-part/)",
     f"- [Shop vac adapter fit problems]({BASE}/guides/vacuum-adapter-fit-problems/)",
     f"- [Hose and port size chart, one page per model]({BASE}/sizes/)",
     f"- [Glossary]({BASE}/glossary/): materials, fits, and printing terms",
     f"- [Materials]({BASE}/materials/)",
     "",
     "## Free tools", "",
     f"- [Hose and dust port size finder]({BASE}/tools/hose-size-finder/)",
     f"- [Will it fit? compatibility checker]({BASE}/tools/will-it-fit/)",
     f"- [Adapter builder]({BASE}/tools/adapter-builder/)",
     f"- [Part builder: brackets and plates in 3D, DXF/STL export]({BASE}/tools/part-builder/)",
     f"- [Material picker]({BASE}/tools/material-picker/)",
     f"- [Inch to mm converter]({BASE}/tools/inch-mm-converter/)",
     "",
     "## Policies and help", "",
     f"- [FAQ]({BASE}/faq/)",
     f"- [Pricing and how quotes work]({BASE}/pricing/)",
     f"- [How an order works]({BASE}/process/)",
     f"- [Terms of Service]({BASE}/terms/)",
     f"- [Privacy]({BASE}/privacy/)",
     f"- [Español]({BASE}/es/)",
     "",
     "## Optional", "",
     f"- [Full text of key pages]({BASE}/llms-full.txt)",
     f"- [Sitemap]({BASE}/sitemap.xml)",
     f"- [What's new feed]({BASE}/feed.xml)", ""]
open(os.path.join(S, "llms.txt"), "w", encoding="utf-8").write("\n".join(L))
print("ok", nparts, "parts,", len(brands), "brands")
