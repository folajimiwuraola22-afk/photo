# Survey Africa

Marketing website for **Survey Africa** — reliable surveys, fieldwork and data collection across Africa.

Design is a faithful re-creation of the MedNic (JoomShaper) template look and layout, re-coloured to a **light blue + white** scheme. Only the content has been changed.

## Pages

| Page | File | Contents |
|---|---|---|
| Home | `index.html` | Hero slider, services overview, about, coverage, 12 areas of work, approach quotes, insights, CTA |
| Services | `services.html` | All 7 research services in detail |
| About | `about.html` | Why Survey Africa, how we work, African coverage |
| Insights | `insights.html` | Blog listing (6 articles) |
| Contact | `contact.html` | Contact form + **Google Meet booking widget** |
| Blog posts | `blog/*.html` | 6 research insight articles |

## Booking a meeting (Google Meet)

The "Book a Meeting" flow lives on `contact.html#book`:

1. Visitors pick an **available date** on the calendar and a **time slot**.
2. The widget produces a booking request (email handoff) and downloads a **.ics calendar file**.
3. On confirmation, a **Google Meet link** is sent to the visitor by email.

**To select YOUR available dates/times, edit `js/booking-config.js`:**

- `weeklyHours` — default time slots per weekday (0 = Sunday)
- `dateOverrides` — force-open a closed date with custom times
- `blockedDates` — close holidays / days off
- `duration`, `advanceDays`, `horizonWeeks` — meeting length, notice period, booking window

### Optional: wire the forms to an email service

Both forms currently fall back to `mailto:` (zero backend, works anywhere). To post submissions to a Formspree-style endpoint instead, set `data-endpoint="https://formspree.io/f/XXXX"` on `#contact-form` and `#booking-widget` in `contact.html`, and set your real address in `data-email`.

## Brand assets

| Asset | Files |
|---|---|
| Primary horizontal logo | `images/logo-horizontal.svg` (+ `logo-horizontal.png`) |
| Compact logo | `images/logo-compact.svg` (+ `logo-compact.png`) |
| Standalone symbol | `images/logo-symbol.svg` (+ `logo-symbol.png`) |
| Favicon set | `images/favicon.svg`, `images/favicon-32.png`, `images/favicon.ico`, `images/apple-touch-icon.png` |

The symbol is an original "constellation Africa" mark (connected research nodes
forming an abstract African continent) in the brand blues; the wordmark is
Plus Jakarta Sans (Outlines are baked into the SVGs, so they render anywhere).

## Contact details (confirmed)

- Email: [mail@fieldworkafrica.com](mailto:mail@fieldworkafrica.com) (contact form, booking handoff, all pages)
- Phone: [+234 805 217 3740](tel:+2348052173740) (clickable `tel:` link)
- Location: Lagos, Nigeria

## Photography

All photos are real, human photography from **Pexels** (Pexels License). Full
source list with photo-page URLs and licences: **`content/image-credits.md`**.
Section placement rules (market/consumer/qualitative/quantitative/M&E/fieldwork)
are documented in that file. To upgrade the current preview-resolution files to full-resolution originals,
run **`bash scripts/fetch-fullres.sh`** on any machine with internet access —
it downloads the exact same photos (verified Pexels IDs), keeps filenames,
aspect ratios and optimisation, and needs only curl + Pillow.

**Windows:** install [Git for Windows](https://gitforwindows.org/) (includes
Git Bash and curl) and [Python 3](https://www.python.org/downloads/) with
Pillow (`py -3 -m pip install pillow`), then run the script from **Git Bash**:

```bash
bash scripts/fetch-fullres.sh
```

or from **PowerShell** (uses the Bash that Git for Windows installs):

```powershell
cd C:\path\to\photo
bash scripts/fetch-fullres.sh
# if `bash` is not on PATH, call it directly:
& "C:\Program Files\Git\bin\bash.exe" scripts/fetch-fullres.sh
```

The script finds Python automatically (`python3`, `python`, or the Windows
`py -3` launcher) and checks that Pillow is installed before downloading
anything. Set `$env:PYTHON` only to force a specific interpreter.

The script validates every download as a real image before replacing anything
in `images/`, only ever writes the 13 photo files listed in it, and aborts
with a clear message if any download fails (leaving `images/` untouched).

## Fieldwork Africa attribution

The footer carries a subtle **"A product of Fieldwork Africa"** credit with the
FWA mark, linking to **https://www.fieldworkafrica.com/** (opens in a new tab).
The FWA mark is stored locally as `images/fw-mark.png` (vector master:
`images/fw-mark.svg`) — the official Fieldwork Africa mark taken from the
supplied Fieldwork Africa site package (`google_drive/african-panel-website.zip`,
`images/logo-mark.*`), the same red "FW" mark as their email design
(`google_drive/FWA-email-design-preview.html`). This is
the **only** Fieldwork Africa branding on the site — Survey Africa keeps its own
identity in the header, hero, services and everywhere else.

## Deploying to Namecheap cPanel (africasurveys.com)

The site is fully static — no PHP, Node.js, or database required.

> **Ready to deploy.** The audited production package — `dist/survey-africa-site.zip`
> (68 files, verified at desktop/tablet/mobile, 25/25 interactive checks) — and the
> cPanel deployment guide are in **`DEPLOY-STAGING.md`**; full test evidence and the
> Google Drive download link are in **`PRODUCTION-AUDIT.md`**.

1. **Deployment directory:** `public_html` (the domain's document root on
   cPanel). All URLs are relative, so the site also works from a subfolder or
   a subdomain without changes.
2. **Upload:** use cPanel File Manager or SFTP/FTP to copy the site files
   (`index.html`, `services.html`, `about.html`, `insights.html`, `contact.html`,
   `blog/`, `css/`, `js/`, `fonts/`, `images/`, `robots.txt`, `sitemap.xml`,
   `.htaccess`) into `public_html`. **Do not delete unrelated files** already in
   `public_html` (e.g. anything for email scripts, cgi, or other apps) — upload
   over the top; only remove files this site owns.
3. **`.htaccess`** (included): forces HTTPS + `www`→apex redirect, enables
   compression and caching, turns off directory listing. Apache honours it on
   cPanel automatically (AllowOverride enabled by default).
4. **HTTPS:** cPanel → *SSL/TLS Status* → run **AutoSSL** (free) for
   `africasurveys.com` and `www.africasurveys.com`. The `.htaccess` redirect
   starts working as soon as the certificate is active.
5. **Future updates:** re-upload only the changed files (or mirror the whole
   site over the top). `google_drive/`, `image-search/`, `content/`,
   `screenshots/`, `scripts/` and `README.md` are development-only and do
   **not** need uploading.
6. After launch, verify `https://africasurveys.com/sitemap.xml` and submit it
   in Google Search Console.

## Legal pages (pending)

`privacy.html` and `terms.html` exist as **structural drafts** — visibly marked
pending, `noindex`, and intentionally **not linked** from any navigation or
footer. The `[Required]` markers in each page list the exact legal input needed
(entity details, lawful basis, retention, rights text, governing law). Once
approved copy is supplied, the pages get their content and the footer links.

## Tech

Static HTML/CSS/JS — no build step, no framework, no Supabase.

- `css/style.css` — design system (light blue + white)
- `css/font-awesome.min.css` + `fonts/` — self-hosted Font Awesome 6 & Plus Jakarta Sans (no CDN needed)
- `js/main.js` — slider, testimonials, counters, reveal animations
- `js/booking.js` + `js/booking-config.js` — booking calendar & availability
- `images/` — AI-generated African research/fieldwork photography

Serve locally with any static server, e.g. `python3 -m http.server 8080`.
