# Moving findyourpersonalcolor.com to Cloudflare

State on 2026-12-26: live on Cloudflare from the `cloudflare` branch (Workers project `findyourpersonalcolor`, route `findyourpersonalcolor.com/*`, fail open). Nameservers: addilyn and clint.ns.cloudflare.com. `main` on Vercel stays as the fallback origin (A 216.198.79.1, proxied). To go back: put curitiba, fortaleza, maceio and salvador.ns.porkbun.com back at Porkbun. Mail: contact@ goes through Cloudflare Email Routing. www redirects to the main address (redirect rule).

- Build: `python3 src/pins.py` (images, needs playwright and the Familjen Grotesk font from npm), then `python3 src/build.py`, then `python3 src/test.py`. `build.py` starts from the files in `main`, adds the new English pages and fixes, and writes the Cloudflare project.
- Cloudflare: Workers project `findyourpersonalcolor`, production branch `cloudflare`, build command `test -f wrangler.jsonc`, deploy command `npx wrangler deploy`, preview builds off. The Worker runs for `/` only and sends visitors to their language. All other addresses are plain files.
- DNS on 2026-12-26 (nameservers at Porkbun): A 216.198.79.1; TXT google-site-verification and TXT pinterest-site-verification (keep both); MX fwd1/fwd2.porkbun.com and SPF (replace with Cloudflare Email Routing for contact@); a wildcard CNAME to Porkbun parking (drop it). www is broken today: add a redirect to the main address.
- Turn off: Real User Measurements, managed robots.txt changes.
- Pinterest plan: `src/plan.py`, 21 pins, one a day.
- `src/theme.py` applies the whole-site look at the end of the build (live since 2026-12-26). To go back to the old look, remove its line in `build2.py`.
