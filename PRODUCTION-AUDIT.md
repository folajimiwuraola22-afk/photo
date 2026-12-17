# Production Audit Record — Survey Africa

**Final audited build:** commit `ee52234` on `arena/550d3022-photo` (approved legal pages
published; audit history: `b51f47f` → `6b9ab9a` → `65600b1` → `0a02904` → `ee52234`).
**Package:** `dist/survey-africa-site.zip` — 2,197,065 bytes (2.1 MB), 68 files at archive
root, `index.html` at root, zip integrity OK, **68/68 files byte-identical to the audited
tree**, no development files included.

| Hash | Value |
|---|---|
| SHA-256 | `eb5d726ed46ae5584d22005d84c5e94184d5ee5e3c7714f6e9b037cbe4123f91` |
| MD5 | `a193f13d736197894e4bcfb1ade1bcdb` |

**Google Drive (downloadable, unlisted link):**
`https://drive.google.com/file/d/1DsW33voJgcb5au-W87CTVWLkmwu0oRs5/view?usp=drivesdk`
(direct download: `https://drive.google.com/uc?id=1DsW33voJgcb5au-W87CTVWLkmwu0oRs5&export=download`)
— uploaded bytes verified against the local archive (same size and MD5 reported by Drive).
Sharing: `anyoneWithLink`, role `reader`, `allowFileDiscovery=false` (link-only, not searchable).

---

## Test environment

Real Chromium (headless, puppeteer-core 26) driving the actual site files over HTTP;
viewports **1440×900 (desktop), 834×1112 (tablet), 390×844 (mobile)**.
Apache itself is not available in the build sandbox — `.htaccess` behaviour is verified by
inspection against mod_rewrite/mod_expires/mod_headers semantics, with a live spot-check
list below. External network egress is blocked from the test sandbox except through the web
fetcher (used where noted).

## Test matrix and results (final run, after all corrections)

**39 renders — 13 pages × 3 viewports: 0 FAIL, 0 WARN.**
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

**Links — 23/23 internal targets return HTTP 200** (all pages incl. both legal pages, CSS,
JS, fonts, images, anchors). The single external link (`https://www.fieldworkafrica.com/`
footer credit) was verified reachable via web fetch at audit time.

**Legal pages (published per client approval):**

- `privacy.html`: 11 sections (Who we are → Contact), 8 rights-list items, 0 empty paragraphs.
- `terms.html`: 8 sections (About these terms → Contact), 5 restriction-list items, 0 empty
  paragraphs. Governing law: Federal Republic of Nigeria (client-approved wording, inserted
  verbatim).
- No `meta robots` on either page (indexable); titles clean ("Privacy Policy — Survey Africa"
  / "Terms of Use — Survey Africa"); breadcrumbs render; zero overflow at 390 px.
- Footer links ("Privacy Policy" / "Terms of Use") present, visible and correct on all 13
  pages at desktop and mobile; both pages listed in `sitemap.xml` (13 URLs total).

**Static / configuration checks:**

- `sitemap.xml`: all 13 pages present at `https://africasurveys.com/…` (canonical URLs).
- `robots.txt`: `Allow: /` + sitemap reference.
- Secrets scan across all deployable text files: clean (no keys/tokens/credentials).
- External resource loads: **zero** (self-hosted fonts/icons/images/mark).
- Root-absolute internal refs: zero — every path relative (hosting-location independent).
- `.htaccess` (inspection-verified): www→apex 301 scoped to `www.africasurveys.com` only;
  HTTP→HTTPS 301 (AutoSSL-compatible); gzip for text types; expires (HTML 1h, CSS/JS 1 month,
  images 6 months, fonts 1 year); `Options -Indexes`; `X-Content-Type-Options`,
  `X-Frame-Options`, `Referrer-Policy`; UTF-8 default charset.
- Package exclusion: no README/docs, no `google_drive/`, `image-search/`, `content/`,
  `scripts/`, `screenshots/`, no `.git`, no test artifacts — verified entry-by-entry
  (68/68 match the deployable manifest).

**Asset payload (disk, uncompressed):** `images/` 1.2 MB (13 photos + logo/favicon/mark
suite), `fonts/` 1.3 MB (10 Plus Jakarta Sans woff2 + 11 Font Awesome files), `css/` 140 KB,
`js/` 24 KB, per-page HTML 15–30 KB. Images below the fold use native lazy-loading.

## Findings identified and fixed (this audit round + earlier)

| Finding | Where | Fix |
|---|---|---|
| Dead in-page anchors `href="#book"` | privacy.html, terms.html | → `contact.html#book` (`65600b1`) |
| Legal pages un-published: `noindex,nofollow`, unlinked, draft markers | privacy.html, terms.html + all footers + sitemap | Approved copy inserted verbatim; markers stripped; footer links added to all 13 pages; both pages added to sitemap (`ee52234`) |

## Known limitations — what could NOT be verified from this environment

1. **Live Apache behaviour on Namecheap** (redirect execution, expires, headers): verified by
   inspection only. Post-upload spot-check: `http://…` → `https://…`;
   `www.africasurveys.com` → `africasurveys.com`; any URL unaffected (all links relative).
2. **Physical `.ics` file-save dialog**: headless Chromium cannot exercise the browser
   download shelf; the generated calendar content was captured at the download hook and
   validated (412 B VCALENDAR). The site wraps the download in try/catch — if a browser
   blocks blob downloads, the mailto handoff still delivers the request.
3. **Email delivery**: not claimed and not tested. Contact and booking produce `mailto:`
   handoffs only (link construction with subject/body verified; zero network calls).
4. **Google Meet link creation**: manual reply flow by design; no automation is implemented
   (future requirements documented in README; no OAuth credentials in the site).
5. **Photographs are preview-resolution** (500–1125 px sources, web-optimised). The
   full-resolution upgrade (`scripts/fetch-fullres.sh`, 13 Pexels photos) still requires a
   run with unrestricted internet; swapping `images/` afterwards is the only step.
