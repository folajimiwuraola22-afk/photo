# Survey Africa

Marketing website for **Survey Africa** — reliable surveys, fieldwork and data collection across Africa.

Design is a faithful re-creation of the MedNic (JoomShaper) template look and layout, re-coloured to a **light blue + white** scheme. Only the content has been changed.

## Pages

| Page | File | Contents |
|---|---|---|
| Home | `index.html` | Hero slider, services overview, about, coverage, 12 sectors, testimonials, insights, CTA |
| Services | `services.html` | All 7 research services in detail |
| About | `about.html` | Mission/vision, how we work, African coverage |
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

## Tech

Static HTML/CSS/JS — no build step, no framework, no Supabase.

- `css/style.css` — design system (light blue + white)
- `css/font-awesome.min.css` + `fonts/` — self-hosted Font Awesome 6 & Plus Jakarta Sans (no CDN needed)
- `js/main.js` — slider, testimonials, counters, reveal animations
- `js/booking.js` + `js/booking-config.js` — booking calendar & availability
- `images/` — AI-generated African research/fieldwork photography

Serve locally with any static server, e.g. `python3 -m http.server 8080`.
