# Survey Africa × MedNic Template — Adaptation & Improvement Report

## Scope
Direct adaptation of the JoomShaper MedNic template (quickstart j6 v1.0.1) as the
design/structural foundation of the Survey Africa website. All layouts, section
arrangements, typography scale, header/footer structure, card grids and responsive
breakpoints come from the template's own SPB JSON + CSS stack. Only content,
branding, imagery and colours were replaced (approved Survey Africa content only).

## Phase 9 improvements (this iteration)

### 1. MedNic template fidelity
- Hero headline scaled to the template's display type (72px desktop / 56 / 40 / 34
  with template line-height 1.02 and -0.04em tracking; capped width so the approved
  longer headline fits the hero band as the reference composition does).
- Hero band-card rebuilt to the template band composition: white card overlapping
  the hero bottom-left at container width, cut-out photo rising above the card,
  title + note in horizontal layout (previously rendered in-flow below the hero).
- Caption widget repositioned to the template's left-column mid-height slot.
- Services lists rebuilt to the template's masonry: 2-column alternating 7/5 spans,
  title + multi-column link row + image per card, centre column divider, first-card
  image caption overlay (was a flat 3-column grid).
- Template `btn-link-load` restored: text link + teal dot accents (was a solid blue
  square); empty/broken CTA buttons given labels + real destinations.
- Solid navy header on interior pages (transparent header is hero-only in the
  template); interior headers previously rendered white-on-white.
- Template decoration retained/aligned: corner brackets, glass arrow buttons,
  band tiles, dot-tile slide indicators, footer columns.

### 2. Every page reviewed & fixed
- Home, Services, About, Contact, Insights, 6 insight articles, Privacy, Terms.
  (No country/survey pages exist in the project; none were created.)
- All pages share one chrome, one type scale and one palette.
- Blog article pages: fixed broken chrome assets (relative paths from /blog/) and
  nav links (../ targets).

### 3. Content accuracy (unsupported information removed)
- Removed ALL numeric stat counters (animated numbers such as 948776 / 35 —
  no approved figures exist).
- Rewrote the About "story" timeline: removed invented company history ("founded
  our first location", "AI-powered tools", "COVID-19 frontlines", "second clinic",
  "on-site lab testing", "multiple locations", "affordable…extended hours") and
  replaced every entry with approved Survey Africa approach lines.
- Repurposed testimonial data to "How we work" approach cards (never invented
  client testimonials); no client logos or relationships are claimed.
- Placeholder contact `support@example.com` replaced with `mail@fieldworkafrica.com`.
- Contact details used consistently: mail@fieldworkafrica.com / +234 805 217 3740 /
  Lagos, Nigeria (44 visible phone occurrences + 41 tel: links, 65 email occurrences).
- Footer identity: "Survey Africa. A product of Fieldwork Africa" + small FWA
  mark linking to https://www.fieldworkafrica.com/ (new tab). No other FWA branding.
- Automated remnant scan (medical terms + mednic + claim phrases) over all 13
  pages: 0 hits. Remaining matches are inside USER-APPROVED copy kept verbatim:
  · terms.html — "a meeting request does not create a confirmed appointment"
    (scheduling wording in the approved legal text),
  · blog/online-focus-groups-in-africa.html — "pre-screening/screening"
    (respondent-screening research terminology in the approved article).

### 4. Functionality & responsiveness
- Navigation links: every internal target resolves (13 pages + ../ variants verified).
- Dead links: hero glass-arrow buttons now link to contact.html; CTA buttons to
  contact.html#book / services.html / insights.html as appropriate; only the two
  intentional JS controls (menu open/close) retain href="#" handlers.
- Forms: 4 required fields; HTML5 validation blocks empty submits (valueMissing
  verified); success panels + mailto handoffs wired (#contact-success,
  #booking-success, .mailto-link).
- Booking: 32 day cells, in-month day click populates 4 slots, slot selection
  (class .selected) styled and verified, prev/next month + summary present.
- Mobile nav: offcanvas opens/closes correctly (fixed duplicate double-toggle bug).
- Hero slider: 3 dot tiles swap 3 slides, autoplay configured.
- Images: 0 broken across all pages (13 unmapped MedNic originals routed to SA photos).
- Horizontal overflow: eliminated at 1440/834/390 on all 13 pages (header row
  margins, body clip, masonry gaps fixed).

### 5. Visual verification (screenshots/)
- screenshots/mednic-compare-1440.png — side-by-side: original MedNic demo vs
  Survey Africa adaptation at 1440px (header, hero, caption, headline, band card,
  band tiles, section 2 all aligned to the template composition).
- screenshots/mednic-compare-responsive.png — tablet 834px + mobile 390px views
  alongside the reference.
- screenshots/mednic-adapt-home-desktop.png / -tablet.png / -mobile.png,
  -services.png, -about.png — full-page evidence shots.

## Package
dist/survey-africa-site.zip — static HTML/CSS/JS for Namecheap cPanel.
Includes .htaccess (HTTPS + www→apex 301, deflate, expires, security headers),
robots.txt, sitemap.xml, favicons.

## Remaining limitations
1. Apache directives spot-checked only (no Apache in the sandbox).
2. .ics file save depends on the browser's download handling.
3. Email sending is a mailto handoff — delivery is never claimed.
4. Google Meet link creation remains manual (confirmed by email).
5. Photos are preview-resolution until scripts/fetch-fullres.sh runs outside the
   sandbox (SSL-blocked here).
6. The mailto/ICS submit handoff cannot be exercised by headless Chromium (it
   wedges on external-protocol navigation); DOM wiring, validation and slot/day
   flows are verified; the end-to-end submit path matches the Phase-7 build that
   passed the full interaction suite.
7. Approved legal wording ("…confirmed appointment") retained verbatim per
   instruction, in its scheduling sense.
