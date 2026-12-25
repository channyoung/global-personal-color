# Moving findyourpersonalcolor.com to Cloudflare

State on 2026-12-26: live on Cloudflare from the `cloudflare` branch (Workers project `findyourpersonalcolor`, route `findyourpersonalcolor.com/*`, fail open). Nameservers: addilyn and clint.ns.cloudflare.com. `main` on Vercel stays as the fallback origin (A 216.198.79.1, proxied). To go back: put curitiba, fortaleza, maceio and salvador.ns.porkbun.com back at Porkbun. Mail: contact@ goes through Cloudflare Email Routing. www redirects to the main address (redirect rule).

- Build: `python3 src/pins.py` (images, needs playwright and the Familjen Grotesk font from npm), then `python3 src/build.py`, then `python3 src/test.py`. `build.py` starts from the files in `main`, adds the new English pages and fixes, and writes the Cloudflare project.
- Cloudflare: Workers project `findyourpersonalcolor`, production branch `cloudflare`, build command `test -f wrangler.jsonc`, deploy command `npx wrangler deploy`, preview builds off. The Worker runs for `/` only and sends visitors to their language. All other addresses are plain files.
- DNS now: A 216.198.79.1 (Vercel fallback, proxied); www CNAME to the main address; TXT google-site-verification and TXT pinterest-site-verification (keep both); MX route1-3.mx.cloudflare.net for contact@. Removed: Porkbun parking wildcard, Porkbun MX and SPF, old _acme-challenge records.
- Turn off: Real User Measurements, managed robots.txt changes.
- Pinterest: 21 pins scheduled from 2026-12-30 to 2027-01-19, daily at 10:00 KST, board "12 Season Color Palettes", marked as made with AI. Text, links and dates are in `src/plan.py`.
- `src/theme.py` applies the whole-site look at the end of the build (live since 2026-12-26). To go back to the old look, remove its line in `build2.py`.
- English guides: `src/guides_a.py`, `src/guides_b.py` (text) and `src/guides.py` (installs them, builds the color tables). About, contact and terms for the other six languages: `src/info_text.py`. The Pantone and WGSN colors in the trends guide need an update every December.
- Korean guides: `src/guides_ko_a.py`, `src/guides_ko_b.py` (text) and `src/guides_ko.py` (Korean color names, tables, installation). The guides in ja, es, zh, de and pt are still the old short versions.
- English first (decided 2026-12-26 from Search Console and GA4: Korea was 5 of 40 search clicks and 7 of 123 visitors in 90 days). `src/home_en.py` holds the English home page, quick quiz and guide index wording. `src/compare.py` holds the four comparison pages at `/en/seasons/X-vs-Y.html`.
