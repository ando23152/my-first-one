"""Local SEO audit of every page in a built static site.
Usage: python3 audit.py SITE_DIR [--json out.json]
Checks every .html page for the same issues OpenSEO's site audit reports,
plus structured data, social tags and internal-link health, and scores the site out of 10.
"""
import os, re, sys, json, collections
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse, unquote

ROOT = os.path.abspath(sys.argv[1])
SKIP_DIRS = {"_build", ".git", "assets", "node_modules"}

class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.title = None; s._t = False; s.metas = {}; s.links = []; s.hrefs = []
        s.h = []; s._h = None; s.imgs = []; s.ld = []; s._ld = False; s.text = []
        s._skip = 0; s.lang = None; s.hreflang = []; s.canonical = None
    def handle_starttag(s, tag, a):
        a = dict(a)
        if tag == "html": s.lang = a.get("lang")
        if tag == "title": s._t = True; s.title = ""
        if tag == "meta":
            k = a.get("name") or a.get("property")
            if k: s.metas[k.lower()] = a.get("content", "")
        if tag == "link":
            rel = (a.get("rel") or "").lower()
            if rel == "canonical": s.canonical = a.get("href")
            if rel == "alternate" and a.get("hreflang"): s.hreflang.append((a["hreflang"], a.get("href")))
        if tag == "a" and a.get("href"): s.hrefs.append(a["href"])
        if re.fullmatch(r"h[1-6]", tag): s._h = [int(tag[1]), ""]
        if tag == "img": s.imgs.append(a)
        if tag == "script":
            s._skip += 1
            if (a.get("type") or "") == "application/ld+json": s._ld = True; s.ld.append("")
        if tag in ("style", "noscript", "template"): s._skip += 1
    def handle_endtag(s, tag):
        if tag == "title": s._t = False
        if re.fullmatch(r"h[1-6]", tag) and s._h: s.h.append((s._h[0], s._h[1].strip())); s._h = None
        if tag == "script": s._skip -= 1; s._ld = False
        if tag in ("style", "noscript", "template"): s._skip -= 1
    def handle_data(s, d):
        if s._t: s.title += d
        if s._ld: s.ld[-1] += d
        if s._h is not None: s._h[1] += d
        if not s._skip and not s._t: s.text.append(d)

pages = {}
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in SKIP_DIRS]
    for f in fn:
        if f.endswith(".html"):
            full = os.path.join(dp, f); rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
            url = "/" + (rel[:-10] if rel.endswith("index.html") else rel)
            p = P(); p.feed(open(full, encoding="utf-8", errors="replace").read()); pages[url] = p

def resolve(src_url, href):
    if href.startswith(("mailto:", "tel:", "javascript:", "#", "data:", "sms:")): return None
    u = urlparse(urljoin("https://x" + src_url, href))
    if u.netloc not in ("x", ""): return None
    path = unquote(u.path)
    if path.endswith("index.html"): path = path[:-10]
    return path

inlinks = collections.Counter(); broken = []
for url, p in pages.items():
    for h in set(p.hrefs):
        t = resolve(url, h)
        if t is None: continue
        fs = os.path.join(ROOT, t.lstrip("/"))
        ok = (t in pages) or os.path.isfile(fs) or os.path.isfile(os.path.join(fs, "index.html"))
        if not ok: broken.append((url, h))
        elif t != url: inlinks[t] += 1

NOINDEX_OK = {"/404.html"}
issues = collections.defaultdict(list)
titles = collections.defaultdict(list); descs = collections.defaultdict(list)
for url, p in pages.items():
    robots = p.metas.get("robots", "")
    utility = url in NOINDEX_OK or ("noindex" in robots and any(k in url for k in ("/cart", "/order", "/search", "/request-list", "/my-shop", "/reorder")))
    t = re.sub(r"\s+", " ", p.title or "").strip(); d = re.sub(r"\s+", " ", p.metas.get("description", "")).strip()
    words = len(re.findall(r"[A-Za-zÀ-ÿ0-9]+", " ".join(p.text)))
    p.words = words; p.utility = utility
    if not t: issues["missing-title"].append(url)
    else:
        titles[t].append(url)
        if len(t) > 60: issues["title-too-long"].append((url, len(t)))
        if len(t) < 30: issues["title-too-short"].append((url, len(t)))
    if not d: issues["missing-meta-description"].append(url)
    else:
        descs[d].append(url)
        if len(d) > 160: issues["meta-description-too-long"].append((url, len(d)))
        if len(d) < 70: issues["meta-description-too-short"].append((url, len(d)))
    h1 = [x for x in p.h if x[0] == 1]
    if not h1: issues["missing-h1"].append(url)
    if len(h1) > 1: issues["multiple-h1"].append(url)
    prev = 0
    for lvl, _ in p.h:
        if prev and lvl > prev + 1: issues["heading-order-skip"].append(url); break
        prev = lvl
    if any(not im.get("alt") and im.get("alt") != "" for im in p.imgs) or any("alt" not in im for im in p.imgs):
        issues["images-missing-alt"].append(url)
    if not utility and words < 250: issues["thin-content"].append((url, words))
    if not p.canonical: issues["missing-canonical"].append(url)
    else:
        cu = urlparse(p.canonical).path
        if cu.endswith("index.html"): cu = cu[:-10]
        if cu != url and not utility and url != "/404.html": issues["canonical-mismatch"].append((url, p.canonical))
    if not p.lang: issues["missing-lang"].append(url)
    if not p.ld: issues["no-structured-data"].append(url)
    else:
        for blk in p.ld:
            try: json.loads(blk)
            except Exception: issues["invalid-structured-data"].append(url); break
    for k in ("og:title", "og:description", "og:image"):
        if k not in p.metas: issues["missing-social-tags"].append(url); break
    if "viewport" not in p.metas: issues["missing-viewport"].append(url)
    if not utility and url != "/" and inlinks[url] == 0: issues["orphan-page"].append(url)
    outs = [h for h in p.hrefs if resolve(url, h) is not None]
    if not outs: issues["no-outgoing-links"].append(url)
for t, us in titles.items():
    if len(us) > 1: issues["duplicate-title"].append((t, us))
for d, us in descs.items():
    if len(us) > 1: issues["duplicate-meta-description"].append((d, us))
issues["broken-internal-link"] = broken

# Score: each check weighted; score = 10 * weighted pass rate across content pages
W = {"missing-title": 5, "duplicate-title": 4, "title-too-long": 2, "title-too-short": 2, "missing-meta-description": 4,
     "duplicate-meta-description": 3, "meta-description-too-long": 1.5, "meta-description-too-short": 1.5, "missing-h1": 4,
     "multiple-h1": 2, "heading-order-skip": 1, "images-missing-alt": 2, "thin-content": 3, "missing-canonical": 3,
     "canonical-mismatch": 3, "missing-lang": 1, "no-structured-data": 2, "invalid-structured-data": 3, "missing-social-tags": 1,
     "missing-viewport": 2, "orphan-page": 2, "no-outgoing-links": 1, "broken-internal-link": 5}
N = len(pages)
def affected(k):
    v = issues.get(k, [])
    if k in ("duplicate-title", "duplicate-meta-description"): return sum(len(us) for _, us in v)
    if k == "broken-internal-link": return len({u for u, _ in v})
    return len({x[0] if isinstance(x, tuple) else x for x in v})
tot = sum(W.values()); score = 10 * sum(W[k] * (1 - min(1, affected(k) / N)) for k in W) / tot
print(f"Pages: {N}   Score: {score:.2f}/10")
for k in W:
    a = affected(k)
    if a: print(f"  {k:30s} {a:4d} pages")
for k in issues:
    if k not in W and issues[k]: print(f"  {k:30s} {len(issues[k])}")
if "--json" in sys.argv:
    out = sys.argv[sys.argv.index("--json") + 1]
    json.dump({"score": score, "pages": N, "issues": {k: v for k, v in issues.items()},
               "words": {u: p.words for u, p in pages.items()},
               "titles": {u: re.sub(r"\s+", " ", p.title or "").strip() for u, p in pages.items()},
               "descs": {u: p.metas.get("description", "") for u, p in pages.items()},
               "h1": {u: [x[1] for x in p.h if x[0] == 1] for u, p in pages.items()}}, open(out, "w"), indent=1, default=str)
