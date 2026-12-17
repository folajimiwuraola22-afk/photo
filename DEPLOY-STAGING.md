# Deployment Guide — Survey Africa (Namecheap cPanel)

**Package:** `survey-africa-site.zip` (2.1 MB, 68 files at the zip root — extracting it places
`index.html` directly in the target folder). Audited build: commit `ee52234` on
`arena/550d3022-photo`. Full test evidence, hashes and the Google Drive download link are in
**`PRODUCTION-AUDIT.md`**. The site is fully static — no PHP, Node.js or database required.

Verified in a real browser at desktop/tablet/mobile across all 13 pages: **0 failures,
25/25 interactive checks pass**, no missing files, no broken links, no external resource
requests (fonts, icons, images and the Fieldwork Africa footer mark are all local).

---

## 1. What the package contains

| Path | Contents |
|---|---|
| `index.html`, `services.html`, `about.html`, `insights.html`, `contact.html` | Main pages |
| `privacy.html`, `terms.html` | Approved policy pages — indexable, linked in every footer, listed in the sitemap |
| `blog/` | 6 article pages |
| `css/` | `style.css`, `font-awesome.min.css` |
| `fonts/` | Plus Jakarta Sans (10 woff2) + Font Awesome 6 (11 files) — self-hosted |
| `images/` | 13 photographs, logo suite (SVG + PNG + favicons + apple-touch), FWA footer mark |
| `js/` | `main.js`, `booking.js`, `booking-config.js` — vanilla JS, no build step |
| `.htaccess`, `robots.txt`, `sitemap.xml` | Apache config + crawl files |

Never upload: `google_drive/`, `image-search/`, `content/`, `scripts/`, `screenshots/`,
`dist/`, `README.md`, `PRODUCTION-AUDIT.md`, `.git*` — none of these are in the zip.

## 2. Upload to production (africasurveys.com)

1. **Download** `survey-africa-site.zip` from the Google Drive link in `PRODUCTION-AUDIT.md`.
   (Optional integrity check: MD5 `a193f13d736197894e4bcfb1ade1bcdb`.)
2. **cPanel → File Manager** → open `public_html` → **Upload** → select the zip.
3. Right-click the uploaded zip → **Extract** → extract *here*, so `index.html` lands
   directly in `public_html` (not inside a subfolder).
4. Confirm `public_html/index.html` exists and the `blog/ css/ fonts/ images/ js/` folders
   sit beside it.
5. Open `https://africasurveys.com/` (use a hard refresh — Ctrl+F5 — if the domain was
   visited before).

**Optional preview first:** the same zip extracts unchanged into any subfolder
(e.g. `public_html/preview`) and works from there — every internal link is relative.
Protect it with cPanel **Directory Privacy** if you preview before publishing.

## 3. Test checklist after upload

- [ ] `https://africasurveys.com/` — hero slider advances (numbered rail), feature strip, services, coverage, quotes slider, blog cards
- [ ] Header links + sticky header; mobile: hamburger → off-canvas menu
- [ ] All 13 pages open: `/`, `/services.html`, `/about.html`, `/insights.html`, `/contact.html`, `/privacy.html`, `/terms.html`, and the 6 `/blog/*.html` pages
- [ ] Images all render (no broken-image icons); logo crisp in header/footer; favicon on the tab
- [ ] Fonts look right (Plus Jakarta Sans headings — not a generic fallback)
- [ ] Contact form → confirmation panel with a working `mailto:mail@fieldworkafrica.com` link
- [ ] Booking widget: open days on calendar → pick slot → fill form → confirmation with `.ics` download + `mailto:` handoff
- [ ] Footer: phone `+234 805 217 3740`, `mail@fieldworkafrica.com`, "Lagos, Nigeria", small red FW mark + "A product of Fieldwork Africa" linking to `https://www.fieldworkafrica.com/`
- [ ] Footer Privacy Policy / Terms of Use links open both pages; policy text and lists render correctly
- [ ] Redirect spot-check: `http://…` → `https://…`; `www.africasurveys.com/…` → `africasurveys.com/…` (301)

## 4. Configuration notes

- **`.htaccess`** is production-ready as shipped: HTTP→HTTPS 301 (Namecheap AutoSSL covers
  this), `www`→apex 301 scoped to `www.africasurveys.com` only, gzip for text assets,
  browser caching (HTML 1 h, CSS/JS 1 month, images 6 months, fonts 1 year — hard-refresh
  while reviewing any re-uploads), directory listing disabled, security headers, UTF-8.
  If anything loops after upload, tell me the exact URL you opened.
- **`robots.txt` / `sitemap.xml` / canonical & Open Graph URLs** reference
  `https://africasurveys.com` — correct for production; after go-live, submit the sitemap in
  Google Search Console.
- **`privacy.html` / `terms.html`** are the approved, published policy pages: indexable,
  linked in every footer, and listed in the sitemap (governing law: Nigeria).
- **Forms are email handoffs (`mailto:`)** — no server-side sending, nothing to configure on
  cPanel. Google Meet links are sent by manual reply email (by design; no automation).

## 5. Go-live verification

1. Run the checklist above over `https://africasurveys.com/`.
2. Submit `https://africasurveys.com/sitemap.xml` in Google Search Console.
3. (Optional, recommended) swap in the full-resolution photographs first — run
   `bash scripts/fetch-fullres.sh` on a machine with internet and re-upload `images/`.

## 6. Risks / requirements

1. **Images ship at preview resolution** (500–1125 px sources, web-optimised, ~1.2 MB total).
   Full-resolution swap pending a `fetch-fullres.sh` run with unrestricted internet.
2. **Caching**: CSS/JS cached 1 month by design — hard-refresh during review after re-uploads.
3. **Booking/contact do not send email themselves** — confirmations are manual (mailto
   handoff). No Google Meet links are created automatically.
4. **Legal pages** carry the client-approved copy and are published (footer-linked,
   indexable, in the sitemap).
5. **The Fieldwork Africa credit** is the only external *link* (opens in a new tab); there
   are no external *resource* requests.
