# SEO and content pass, Dec 24, 2026

The published pages already had changes (the viper logo, the part builder) that the generator in `_build/` doesn't make, so this pass edits the published pages directly instead of regenerating them.

- `content.py`: all new page text. That covers titles and descriptions, extra sections, FAQs, the 5 new service pages (multi-material parts, sheet metal parts, custom printing & branding, UV printing, DTF transfers) and 5 new glossary terms.
- `seo_pass.py`: applies everything to a copy of the site (`python3 seo_pass.py SITE_DIR`). It is safe to run twice.
- `audit.py`: checks every page for SEO issues and gives a score out of 10 (`python3 audit.py SITE_DIR`).

If the site is ever rebuilt with `build.py`, run `seo_pass.py` on the output afterward.

Search engines stay blocked until go-live: robots.txt has `Disallow: /` and every page has `noindex`.

## At go-live
When robots.txt switches to `Allow: /`, also add these lines. The tool and catalog filter links (adapter builder, hose size finder, parts brand filter) create about 250 parameter URLs that all point back to one page each (OpenSEO full audit, Dec 24, 2026):

```
Disallow: /tools/adapter-builder/?
Disallow: /tools/hose-size-finder/?
Disallow: /parts/?
```
