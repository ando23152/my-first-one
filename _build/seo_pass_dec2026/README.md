# SEO and content pass, Dec 24, 2026

The published pages already had changes (the viper logo, the part builder) that the generator in `_build/` doesn't make, so this pass edits the published pages directly instead of regenerating them.

- `content.py`: all new page text. That covers titles and descriptions, extra sections, FAQs, the 5 new service pages (multi-material parts, sheet metal parts, custom printing & branding, UV printing, DTF transfers) and 5 new glossary terms.
- `seo_pass.py`: applies everything to a copy of the site (`python3 seo_pass.py SITE_DIR`). It is safe to run twice.
- `audit.py`: checks every page for SEO issues and gives a score out of 10 (`python3 audit.py SITE_DIR`).

- `ai_pass.py`: back-end changes for AI assistants and agents. It enriches the business, product, and page data, rewrites `llms.txt`, and builds `llms-full.txt`. Nothing visible on the site changes.
- `robots-go-live.txt`: the robots.txt to use at go-live. It allows search engines and AI crawlers and skips the filter URLs.

If the site is ever rebuilt with `build.py`, run `seo_pass.py` and then `ai_pass.py` on the output.

Search engines stay blocked until go-live: robots.txt has `Disallow: /` and every page has `noindex`.

## At go-live
Use `robots-go-live.txt` (replace BASE). It includes these lines. The tool and catalog filter links (adapter builder, hose size finder, parts brand filter) create about 250 parameter URLs that all point back to one page each (OpenSEO full audit, Dec 24, 2026):

```
Disallow: /tools/adapter-builder/?
Disallow: /tools/hose-size-finder/?
Disallow: /parts/?
```

Also at go-live: verify the site in Bing Webmaster Tools and submit the sitemap. ChatGPT search and Copilot rely on Bing's index. Then send new and changed URLs with IndexNow (OpenSEO's submit_indexnow_urls does this).
