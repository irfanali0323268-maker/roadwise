ROAD WISE TAXI - GLOUCESTER (static site)
Run locally:  python3 -m http.server 8000   then open http://localhost:8000
Edit content in build.py, then run: python3 build.py  (rewrites every page, sitemap.xml, robots.txt, llms.txt, vercel.json, _headers, _redirects)
Company details (phone, email, address, WhatsApp, review link, prices, form endpoint): assets/config.js

BEFORE GOING LIVE
1. Confirm domain in SITE at top of build.py (currently https://roadwisetaxi.co.uk), then run python3 build.py.
2. Fill assets/config.js: phone, email, address. Set "form" to a Formspree/Getform URL so booking requests are sent without an email app.
3. Legal pages (privacy, cookies, terms) are general wording: have them checked before relying on them, and update if your payment or cancellation rules change.
4. Add real vehicle photos when available. Reviews page is removed for now: to bring it back, restore the P["/reviews/"] page, nav and footer entries in build.py (nothing invented).
5. Search Console + Bing Webmaster: add verification tags (comments in <head>), submit sitemap.xml.
6. Create a Google Business Profile with the SAME name, address and phone.
7. Test schema at search.google.com/test/rich-results. Add phone, address and sameAs to schema once confirmed.

DEPLOY ON VERCEL: push folder to GitHub > Add New Project > Framework Preset "Other". vercel.json handles clean URLs, redirects, headers and caching.
IndexNow key file is in the site root: https://www.bing.com/indexnow?url=https://roadwisetaxi.co.uk/&key=5870af6294acdc57bc39b794fc77014e
