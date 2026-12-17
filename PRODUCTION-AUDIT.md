# Production Audit Record — Survey Africa

**Final audited build:** commit `65600b1` on `arena/550d3022-photo` (audit fix on top of `6b9ab9a`).
**Package:** `dist/survey-africa-site.zip` — 2,195,312 bytes (2.1 MB), 68 files at archive root,
`index.html` at root, zip integrity OK, **68/68 files byte-identical to the audited tree**,
no development files included.

| Hash | Value |
|---|---|
| SHA-256 | `b80229c812ad8f1275dc735814e3f26aea809f52adad916db292b1c2fbd6fd84` |
| MD5 | `001b4a9ca37bfcff8a3c8b836e8cb776` |

**Google Drive (downloadable, unlisted link):**
`https://drive.google.com/file/d/1_aJ7LgNDzrsWyKq9iTppHZontthiDnZK/view?usp=drivesdk`
(direct download: `https://drive.google.com/uc?id=1_aJ7LgNDzrsWyKq9iTppHZontthiDnZK&export=download`)
— uploaded bytes verified against the local archive: Drive reports the same size and MD5.
Sharing: `anyoneWithLink`, role `reader`, `allowFileDiscovery=false` (link-only, not searchable).

---

## Test environment

Real Chromium (headless, puppeteer-core 26) driving the actual site files over HTTP;
viewports **1440×900 (desktop), 834×1112 (tablet), 390×844 (mobile)**.
Apache itself is not available in the build sandbox — `.htaccess` behaviour is verified by
inspection against mod_rewrite/mod_expires/mod_headers semantics, with a live spot-check
list below. External network egress is blocked from the test sandbox except through the web
fetcher (used where noted).

## Test matrix and results (final run, after corrections)

**39 renders — 13 pages × 3 viewports: 0 FAIL, 0 WARN** (8 informational lazy-image notes).
Every render checked: HTTP status, failed requests, console/page errors, external requests,
image decode (all `naturalWidth>0`), webfonts (Plus Jakarta Sans + Font Awesome active),
CSS applied, sticky header, horizontal overflow, `<title>`, meta description, canonical,
Open Graph, viewport meta, `lang`, single `h1`, `img alt` presence, form-control labels,
accessible names on links/buttons, positive-tabindex, in-page anchor targets.

**Interactive flows — 25/25 PASS:**

| Flow | Evidence |
|---|---|
| Hero slider | slide advances on rail click (0→1), buttons have accessible names |
| Testimonial tabs | quote text switches on tab click |
| Mobile nav (all 13 pages) | opens (aria-expanded + panel visible) and closes every page at 390px |
| Contact form | success panel + `mailto:mail@fieldworkafrica.com?subject=Enquiry…&body=NAME…`; **0 http(s) requests** during submit (pure client-side handoff) |
| Booking calendar | renders 32 day cells / 9 open days; open day + slot both selectable |
| Booking submit | success panel + `mailto:mail@fieldworkafrica.com?subject=Meeting request: …`; **0 http(s) requests** |
| Booking `.ics` | captured at the download hook: `survey-africa-meeting.ics`, 412 bytes, valid `BEGIN:VCALENDAR / VERSION:2.0 / PRODID / BEGIN:VEVENT / DTSTART` |

**Links — 21/21 internal targets return HTTP 200** (all pages, CSS, JS, fonts, images, anchors).
The single external link (`https://www.fieldworkafrica.com/` footer credit) was verified
reachable via web fetch at audit time ("Market Research Across Africa - Fieldwork Africa").

**Static / configuration checks:**

- `sitemap.xml`: all 11 public pages present at `https://africasurveys.com/…` (canonical URLs);
  legal drafts intentionally excluded while unpublished.
- `robots.txt`: `Allow: /` + sitemap reference.
- `privacy.html` / `terms.html`: `noindex, nofollow`, unlinked from all public pages (verified),
  visibly marked pending — unpublished by design.
- Secrets scan across all deployable text files: clean (no keys/tokens/credentials).
- External resource loads: **zero** (self-hosted fonts/icons/images/mark).
- Root-absolute internal refs: zero — every path relative (hosting-location independent).
- `.htaccess` (inspection-verified): www→apex 301 scoped to `www.africasurveys.com` only;
  HTTP→HTTPS 301 (AutoSSL-compatible); gzip for text types; expires (HTML 1h, CSS/JS 1 month,
  images 6 months, fonts 1 year); `Options -Indexes`; `X-Content-Type-Options`,
  `X-Frame-Options`, `Referrer-Policy`; UTF-8 default charset.
- Package exclusion: no README/docs, no `google_drive/`, `image-search/`, `content/`, `scripts/`,
  `screenshots/`, no `.git`, no test artifacts — verified entry-by-entry (68/68 match the
  deployable manifest).

**Asset payload (disk, uncompressed):** `images/` 1.2 MB (13 photos + logo/favicon/mark suite),
`fonts/` 1.3 MB (10 Plus Jakarta Sans woff2 + 11 Font Awesome files), `css/` 140 KB
(`font-awesome.min.css` 102 KB + `style.css` 38 KB), `js/` 24 KB, per-page HTML 15–30 KB.
Images below the fold use native lazy-loading. (Headless transfer-size instrumentation
under-reports; these are the real file sizes.)

## Finding identified and fixed

| Finding | Where | Fix |
|---|---|---|
| Dead in-page anchors `href="#book"` (CTA links to a section that only exists on contact.html) | privacy.html, terms.html — 2 links each | now `contact.html#book`, matching every other page (`65600b1`) |

Post-fix re-run of the complete suite: 0 FAIL / 0 WARN, 25/25 interactions.

## Known limitations — what could NOT be verified from this environment

1. **Live Apache behaviour on Namecheap** (redirect execution, expires, headers): verified by
   inspection only. Post-upload spot-check: `http://…` → `https://…`; `www.africasurveys.com` →
   `africasurveys.com`; any URL under `/preview`-style subfolders unaffected (all links relative).
2. **Physical `.ics` file-save dialog**: headless Chromium cannot exercise the browser download
   shelf; the generated calendar content was captured at the download hook and validated
   (412 B VCALENDAR). The site wraps the download in try/catch — if a browser blocks blob
   downloads, the mailto handoff still delivers the request.
3. **Email delivery**: not claimed and not tested. Contact and booking produce `mailto:`
   handoffs only (link construction with subject/body verified; zero network calls).
4. **Google Meet link creation**: manual reply flow by design; no automation is implemented
   (future requirements documented in README; no OAuth credentials in the site).
5. **Photographs are preview-resolution** (500–1125 px sources, web-optimised). The
   full-resolution upgrade (`scripts/fetch-fullres.sh`, 13 Pexels photos) still requires a
   run with unrestricted internet; swapping `images/` afterwards is the only step.
6. Legal pages remain **unpublished** pending approved copy (noindex + unlinked by design).
