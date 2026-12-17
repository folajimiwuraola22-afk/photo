# Staging Deployment Guide — Survey Africa (Namecheap cPanel)

**Package:** `dist/survey-africa-site.zip` (2.1 MB, 68 files at the zip root —
extracting it places `index.html` at the top of the target folder).
Built from commit `b51f47f` on `arena/550d3022-photo`. Verified in a real
browser in both hosting layouts: as a site root (subdomain) and inside a
subfolder — all 13 pages load with **no missing files, no broken links and no
external resource requests** (fully self-contained; fonts, icons, images and
the Fieldwork Africa footer mark are all local).

---

## 1. What the package contains

| Path | Contents |
|---|---|
| `index.html`, `services.html`, `about.html`, `insights.html`, `contact.html` | Main pages |
| `privacy.html`, `terms.html` | Legal scaffolds — `noindex`, unlinked, marked "Pending Approval" (unpublished; safe to keep or delete on the server) |
| `blog/` | 6 article pages |
| `css/` | `style.css`, `font-awesome.min.css` |
| `fonts/` | Plus Jakarta Sans (10 woff2) + Font Awesome 6 (11 files) — self-hosted |
| `images/` | 13 photographs, logo suite (SVG + PNG + favicons + apple-touch), FWA footer mark |
| `js/` | `main.js`, `booking.js`, `booking-config.js` — vanilla JS, no build step |
| `.htaccess`, `robots.txt`, `sitemap.xml` | Apache config + crawl files |

Not included (development-only, never deploy): `google_drive/`, `image-search/`,
`content/`, `scripts/`, `screenshots/`, `dist/`, `README.md`, `.git*`.

## 2. Recommended staging setup — cPanel subdomain

A subdomain is the cleanest staging host: isolated URL, own password protection,
and the included `.htaccess` works **unchanged** (its redirect rules only target
`www.africasurveys.com`, so other hostnames are untouched; the HTTP→HTTPS rule
is covered by Namecheap AutoSSL for subdomains).

1. **cPanel → Domains → Subdomains** — create e.g. `staging.africasurveys.com`,
   document root `public_html/staging` (default suggestion is fine).
2. **cPanel → File Manager** → open `public_html/staging` → **Upload** →
   `dist/survey-africa-site.zip` → right-click → **Extract** (extract *here*,
   so `index.html` lands directly in the folder).
3. **Optional but strongly recommended — cPanel → Directory Privacy**: password-
   protect `public_html/staging` so the staging site and its pending legal
   pages are never indexed or seen by the public.
4. Open `https://staging.africasurveys.com/` (enter the password if set).

**Alternative — subfolder on the live domain** (`africasurveys.com/staging`):
extract the same zip into `public_html/staging`. All links/assets are relative
(verified working from a subpath). Caveats: it sits under the live domain's
`robots.txt` and is harder to hide from search engines — use Directory Privacy,
and note it is not the recommended option.

**No code or path edits are required for either option.** The site uses only
relative URLs for navigation and assets.

## 3. Test checklist after upload

- [ ] `https://staging.<domain>/` — hero slider advances (numbered rail), feature strip, services, coverage, quotes slider, blog cards
- [ ] Header links + sticky header; mobile: hamburger → off-canvas menu
- [ ] All 13 pages open: `/`, `/services.html`, `/about.html`, `/insights.html`, `/contact.html`, `/privacy.html`, `/terms.html`, and the 6 `/blog/*.html` pages
- [ ] Images all render (no broken-image icons); logo crisp in header/footer; favicon appears on the tab
- [ ] Fonts look right (Plus Jakarta Sans headings — not a generic serif/sans fallback)
- [ ] Contact form → shows confirmation with a working `mailto:mail@fieldworkafrica.com` link
- [ ] Booking widget: calendar shows open days → pick slot → fill form → confirmation with `.ics` download + `mailto:` handoff
- [ ] Footer: phone `+234 805 217 3740`, `mail@fieldworkafrica.com`, "Lagos, Nigeria", small red FW mark + "A product of Fieldwork Africa" linking to `https://www.fieldworkafrica.com/`
- [ ] Hard-refresh (Ctrl+F5) after any re-upload — CSS/JS are cached for 1 month by `.htaccess` (see risks)

## 4. Configuration notes (staging)

- **`.htaccess`** — safe as-is on staging: the `www`→apex redirect is scoped to
  `www.africasurveys.com` only; the HTTP→HTTPS rule is desirable on staging too
  (AutoSSL covers subdomains). Verified by inspection against Apache
  mod_rewrite semantics (Apache itself is not available in the build sandbox —
  do the redirect spot-check in item 5 after upload).
- **`robots.txt` / `sitemap.xml` / canonical & Open Graph URLs** intentionally
  reference the production domain `https://africasurveys.com`. Do **not** edit
  them for staging — canonicals pointing at the final production URL is correct
  practice, and staging is protected by the directory password instead.
- **`privacy.html` / `terms.html`** ship as visibly-pending, `noindex`,
  unlinked drafts. Delete them from the staging folder if you prefer not to
  show them yet (the rest of the site does not reference them).
- **Static hosting only** — no PHP, no database, no Node: plain HTML/CSS/JS,
  exactly what Namecheap shared hosting serves by default.

## 5. Post-upload redirect spot-check (2 minutes)

- `http://staging.<domain>/` → should land on `https://staging.<domain>/`
- `https://www.africasurveys.com/any-page` behaviour unchanged (production rule)
- If anything loops or redirects to the production root, tell me the exact URL
  you opened — the one rule that could interact oddly with unusual hosts is the
  `www`→apex redirect, which is host-scoped and should not engage on `staging.*`.

## 6. Go-live (later — only with explicit approval)

1. Copy/extract the same package into `public_html` (production root).
2. Remove the staging password / staging folder when done.
3. Verify `https://africasurveys.com/sitemap.xml` and submit it in Google
   Search Console.
4. Run `bash scripts/fetch-fullres.sh` first if the full-resolution photos are
   to be part of launch (currently preview-resolution images ship in the zip).

## 7. Risks / requirements

1. **Images are preview-resolution** (500–1125 px sources, web-optimised).
   Full-resolution swap = run `scripts/fetch-fullres.sh` on a machine with
   internet, then re-zip/re-upload `images/`.
2. **Browser caching**: CSS/JS cached 1 month, images 6 months (intentional for
   production). During staging iteration, hard-refresh or temporarily lower the
   `ExpiresByType` values in `.htaccess`.
3. **Booking/contact are email handoffs (`mailto:`)** — no server-side sending;
   nothing to configure on cPanel, but also no auto-confirmation. Google Meet
   links arrive by manual reply email (by design).
4. **Legal pages are unpublished** (`noindex`, unlinked, pending approval) —
   do not link them publicly until approved copy replaces the drafts.
5. **Staging is not private by default** (anyone who guesses the URL can view
   it) — apply cPanel Directory Privacy (step 2.3).
6. **The Fieldwork Africa credit links off-site** to `https://www.fieldworkafrica.com/`
   (opens in a new tab) — the only external *link*; there are no external
   *resource* requests.
