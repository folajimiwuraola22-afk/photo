#!/usr/bin/env python3
"""Generate Survey Africa blog articles from one shared template."""
import os

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Survey Africa</title>
<meta name="description" content="{excerpt}">
<link rel="icon" href="../images/favicon.svg" type="image/svg+xml">
<link rel="icon" href="../images/favicon-32.png" sizes="32x32">
<link rel="alternate icon" type="image/x-icon" href="../images/favicon.ico">
<link rel="apple-touch-icon" href="../images/apple-touch-icon.png">
<link rel="canonical" href="https://africasurveys.com/blog/{file}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Survey Africa">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{excerpt}">
<meta property="og:url" content="https://africasurveys.com/blog/{file}">
<meta property="og:image" content="https://africasurveys.com/images/hero-1.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="../css/font-awesome.min.css">
<link rel="stylesheet" href="../css/style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>

<div class="topbar">
  <div class="container">
    <ul class="topbar-info">
      <li><span class="fa-solid fa-location-dot"></span> Lagos, Nigeria &mdash; fieldwork across African markets</li>
      <li><a href="mailto:mail@fieldworkafrica.com"><span class="fa-solid fa-envelope"></span> mail@fieldworkafrica.com</a></li>
      <li><a href="../contact.html#book"><span class="fa-solid fa-calendar-check"></span> Book a Google Meet consultation</a></li>
    </ul>
  </div>
</div>

<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="../index.html">
      <svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="saGradA" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4FA9E8"/><stop offset="1" stop-color="#0A3B6F"/></linearGradient></defs><rect x="1.5" y="1.5" width="61" height="61" rx="15" fill="url(#saGradA)"/><line x1="16" y1="12" x2="30" y2="9" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="30" y1="9" x2="40" y2="13" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="40" y1="13" x2="49" y2="22" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="49" y1="22" x2="42" y2="27" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="42" y1="27" x2="38" y2="38" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="38" y1="38" x2="31" y2="50" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="31" y1="50" x2="25" y2="40" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="25" y1="40" x2="22" y2="32" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="22" y1="32" x2="21" y2="25" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="21" y1="25" x2="15" y2="25" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="15" y1="25" x2="10" y2="20" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="10" y1="20" x2="16" y2="12" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="21" y1="25" x2="28" y2="21" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="28" y1="21" x2="40" y2="13" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="28" y1="21" x2="22" y2="32" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="15" y1="25" x2="28" y2="21" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><circle cx="16" cy="12" r="2.0" fill="#fff"/><circle cx="30" cy="9" r="1.7" fill="#fff"/><circle cx="40" cy="13" r="1.9" fill="#fff"/><circle cx="49" cy="22" r="1.7" fill="#fff"/><circle cx="42" cy="27" r="1.8" fill="#fff"/><circle cx="38" cy="38" r="1.7" fill="#fff"/><circle cx="31" cy="50" r="1.9" fill="#fff"/><circle cx="25" cy="40" r="1.6" fill="#fff"/><circle cx="22" cy="32" r="1.8" fill="#fff"/><circle cx="21" cy="25" r="2.4" fill="#BFE3FF"/><circle cx="15" cy="25" r="1.9" fill="#fff"/><circle cx="10" cy="20" r="1.7" fill="#fff"/><circle cx="28" cy="21" r="1.5" fill="#fff"/><circle cx="46" cy="36" r="1.2" fill="#fff"/><circle cx="21" cy="25" r="4.6" fill="none" stroke="#BFE3FF" stroke-width="1"/></svg>
      <span class="brand-name">Survey Africa<span>Research &amp; Fieldwork</span></span>
    </a>
    <nav class="main-nav">
      <ul>
        <li><a href="../index.html">Home</a></li>
        <li>
          <a href="../services.html">Services <span class="fa-solid fa-chevron-down"></span></a>
          <ul class="nav-dropdown">
            <li><a href="../services.html#market-research">Market Research</a></li>
            <li><a href="../services.html#consumer-research">Consumer Research</a></li>
            <li><a href="../services.html#qualitative-research">Qualitative Research</a></li>
            <li><a href="../services.html#quantitative-research">Quantitative Research</a></li>
            <li><a href="../services.html#social-research">Social Research</a></li>
            <li><a href="../services.html#monitoring-evaluation">Monitoring &amp; Evaluation</a></li>
            <li><a href="../services.html#fieldwork">Fieldwork &amp; Data Collection</a></li>
          </ul>
        </li>
        <li><a href="../about.html">About</a></li>
        <li class="active"><a href="../insights.html">Insights</a></li>
        <li><a href="../contact.html">Contact</a></li>
      </ul>
    </nav>
    <div class="header-cta">
      <a class="btn btn-primary" href="../contact.html#book"><span class="fa-solid fa-video"></span> Book a Meeting</a>
      <button class="nav-toggle" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>

<div class="offcanvas">
  <div class="offcanvas-backdrop"></div>
  <div class="offcanvas-panel">
    <button class="offcanvas-close" aria-label="Close">&times;</button>
    <a class="brand" href="../index.html">
      <svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="saGradB" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4FA9E8"/><stop offset="1" stop-color="#0A3B6F"/></linearGradient></defs><rect x="1.5" y="1.5" width="61" height="61" rx="15" fill="url(#saGradB)"/><line x1="16" y1="12" x2="30" y2="9" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="30" y1="9" x2="40" y2="13" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="40" y1="13" x2="49" y2="22" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="49" y1="22" x2="42" y2="27" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="42" y1="27" x2="38" y2="38" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="38" y1="38" x2="31" y2="50" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="31" y1="50" x2="25" y2="40" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="25" y1="40" x2="22" y2="32" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="22" y1="32" x2="21" y2="25" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="21" y1="25" x2="15" y2="25" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="15" y1="25" x2="10" y2="20" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="10" y1="20" x2="16" y2="12" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="21" y1="25" x2="28" y2="21" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="28" y1="21" x2="40" y2="13" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="28" y1="21" x2="22" y2="32" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="15" y1="25" x2="28" y2="21" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><circle cx="16" cy="12" r="2.0" fill="#fff"/><circle cx="30" cy="9" r="1.7" fill="#fff"/><circle cx="40" cy="13" r="1.9" fill="#fff"/><circle cx="49" cy="22" r="1.7" fill="#fff"/><circle cx="42" cy="27" r="1.8" fill="#fff"/><circle cx="38" cy="38" r="1.7" fill="#fff"/><circle cx="31" cy="50" r="1.9" fill="#fff"/><circle cx="25" cy="40" r="1.6" fill="#fff"/><circle cx="22" cy="32" r="1.8" fill="#fff"/><circle cx="21" cy="25" r="2.4" fill="#BFE3FF"/><circle cx="15" cy="25" r="1.9" fill="#fff"/><circle cx="10" cy="20" r="1.7" fill="#fff"/><circle cx="28" cy="21" r="1.5" fill="#fff"/><circle cx="46" cy="36" r="1.2" fill="#fff"/><circle cx="21" cy="25" r="4.6" fill="none" stroke="#BFE3FF" stroke-width="1"/></svg>
      <span class="brand-name">Survey Africa</span>
    </a>
    <ul class="offcanvas-menu">
      <li><a href="../index.html">Home</a></li>
      <li><a href="../services.html">Services</a></li>
      <li><a href="../about.html">About</a></li>
      <li><a href="../insights.html">Insights</a></li>
      <li><a href="../contact.html">Contact</a></li>
    </ul>
    <a class="btn btn-primary" href="../contact.html#book"><span class="fa-solid fa-video"></span> Book a Meeting</a>
  </div>
</div>

<main id="main">
<section class="section-pad" style="padding-top:64px">
  <div class="container">
    <article class="article-wrap">
      <div class="article-head">
        <nav class="breadcrumb" style="margin:0 0 22px"><a href="../index.html">Home</a> <span class="fa-solid fa-chevron-right"></span> <a href="../insights.html">Insights</a> <span class="fa-solid fa-chevron-right"></span> <span class="here">{cat}</span></nav>
        <div class="eyebrow">{cat}</div>
        <h1>{title}</h1>
        <div class="meta" style="margin-top:18px">
          <span><span class="fa-solid fa-clock"></span> {readtime} read</span>
          <span><span class="fa-solid fa-user"></span> Survey Africa Research Team</span>
        </div>
      </div>
      <img loading="lazy" class="article-hero-img" src="../{image}" alt="">
      <div class="article-body">
        {body}
      </div>
      <div class="article-cta">
        <div>
          <h3>Planning a study in Africa?</h3>
          <p>Book a Google Meet consultation with our research team.</p>
        </div>
        <a class="btn btn-primary" href="../contact.html#book"><span class="fa-solid fa-video"></span> Book a Google Meet</a>
      </div>
    </article>
  </div>
</section>

</main>

<footer class="site-footer">
  <div class="container footer-grid">
    <div class="footer-brand">
      <a class="brand" href="../index.html">
        <svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="saGradC" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4FA9E8"/><stop offset="1" stop-color="#0A3B6F"/></linearGradient></defs><rect x="1.5" y="1.5" width="61" height="61" rx="15" fill="url(#saGradC)"/><line x1="16" y1="12" x2="30" y2="9" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="30" y1="9" x2="40" y2="13" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="40" y1="13" x2="49" y2="22" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="49" y1="22" x2="42" y2="27" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="42" y1="27" x2="38" y2="38" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="38" y1="38" x2="31" y2="50" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="31" y1="50" x2="25" y2="40" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="25" y1="40" x2="22" y2="32" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="22" y1="32" x2="21" y2="25" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="21" y1="25" x2="15" y2="25" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="15" y1="25" x2="10" y2="20" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="10" y1="20" x2="16" y2="12" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="21" y1="25" x2="28" y2="21" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="28" y1="21" x2="40" y2="13" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="28" y1="21" x2="22" y2="32" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><line x1="15" y1="25" x2="28" y2="21" stroke="rgba(255,255,255,0.55)" stroke-width="1.1" stroke-linecap="round"/><circle cx="16" cy="12" r="2.0" fill="#fff"/><circle cx="30" cy="9" r="1.7" fill="#fff"/><circle cx="40" cy="13" r="1.9" fill="#fff"/><circle cx="49" cy="22" r="1.7" fill="#fff"/><circle cx="42" cy="27" r="1.8" fill="#fff"/><circle cx="38" cy="38" r="1.7" fill="#fff"/><circle cx="31" cy="50" r="1.9" fill="#fff"/><circle cx="25" cy="40" r="1.6" fill="#fff"/><circle cx="22" cy="32" r="1.8" fill="#fff"/><circle cx="21" cy="25" r="2.4" fill="#BFE3FF"/><circle cx="15" cy="25" r="1.9" fill="#fff"/><circle cx="10" cy="20" r="1.7" fill="#fff"/><circle cx="28" cy="21" r="1.5" fill="#fff"/><circle cx="46" cy="36" r="1.2" fill="#fff"/><circle cx="21" cy="25" r="4.6" fill="none" stroke="#BFE3FF" stroke-width="1"/></svg>
        <span class="brand-name" style="color:#fff">Survey Africa</span>
      </a>
      <p>Reliable surveys, fieldwork and data collection across Africa — connecting you with the right people for better decisions.</p>
    </div>
    <div>
      <h4>Services</h4>
      <ul class="footer-links">
        <li><a href="../services.html#market-research">Market Research</a></li>
        <li><a href="../services.html#consumer-research">Consumer Research</a></li>
        <li><a href="../services.html#qualitative-research">Qualitative Research</a></li>
        <li><a href="../services.html#quantitative-research">Quantitative Research</a></li>
        <li><a href="../services.html#social-research">Social Research</a></li>
        <li><a href="../services.html#monitoring-evaluation">Monitoring &amp; Evaluation</a></li>
        <li><a href="../services.html#fieldwork">Fieldwork &amp; Data Collection</a></li>
      </ul>
    </div>
    <div>
      <h4>Company</h4>
      <ul class="footer-links">
        <li><a href="../about.html">About us</a></li>
        <li><a href="../about.html#coverage">Coverage</a></li>
        <li><a href="../insights.html">Insights</a></li>
        <li><a href="../contact.html">Contact</a></li>
        <li><a href="../contact.html#book">Book a meeting</a></li>
      </ul>
    </div>
    <div>
      <h4>Get in touch</h4>
      <ul class="footer-contact">
        <li><span class="fa-solid fa-envelope"></span><div><strong>Email</strong><a href="mailto:mail@fieldworkafrica.com">mail@fieldworkafrica.com</a></div></li>
        <li><span class="fa-solid fa-phone"></span><div><strong>Phone</strong><a href="tel:+2348052173740">+234 805 217 3740</a></div></li>
        <li><span class="fa-solid fa-location-dot"></span><div><strong>Location</strong>Lagos, Nigeria</div></li>
        <li><span class="fa-solid fa-calendar-check"></span><div><strong>Meetings</strong>Google Meet consultations</div></li>
      </ul>
    </div>
  </div>
  <div class="container footer-bottom">
    <div>© <span id="year">2026</span> Survey Africa. All rights reserved.</div>
    <div class="footer-credit"><a class="fwa-credit" href="https://www.fieldworkafrica.com/" target="_blank" rel="noopener" title="Fieldwork Africa"><img src="https://fieldworkafrica.com/brand/fw-mark-red.png" width="20" height="20" alt="" loading="lazy" onerror="this.style.display='none'"><span>A product of Fieldwork Africa</span></a></div>
  </div>
</footer>

<script src="../js/main.js"></script>
</body>
</html>
"""

ARTICLES = [
    {
        "file": "five-questions-before-you-buy-african-sample.html",
        "title": "Five questions to ask before you buy African sample",
        "cat": "Sampling",
        "date": "12 November 2026",
        "readtime": "5 min",
        "image": "images/service-quantitative.jpg",
        "excerpt": "Sample quality varies widely across markets. Here is what to check before your next multi-country study.",
        "body": """
<p>Sample quality varies widely across African markets — and the differences rarely show up in a quote. A panel that performs well in one country can struggle in another, and offline recruitment methods carry their own risks. Before your next multi-country study, ask these five questions.</p>
<h2>1. Where does the sample actually come from?</h2>
<p>Ask for the recruitment source in each market: online panels, phone frames, in-person intercepts or community referrals. In many African countries, online-only panels skew urban, connected and higher-income. If your target audience is broader, you need a mixed recruitment strategy — and a partner who can describe it precisely.</p>
<h2>2. How is identity verified?</h2>
<p>Duplicate and fraudulent respondents are a global problem, but verification methods differ in effectiveness. Look for device fingerprinting, phone verification, attention checks and — for high-value studies — ID confirmation. Ask what share of completes were removed for quality reasons in recent projects; a partner who tracks this will answer without hesitation.</p>
<h2>3. What are the real completion and refusal rates?</h2>
<p>Incidence rate tells you how hard it is to find your audience; cooperation rate tells you how willing they are to participate. Both shape cost and fieldwork timelines. A provider who quotes only a headline "sample size" without these numbers is hiding the story.</p>
<blockquote>In our experience, the strongest predictor of data quality is not the platform — it is how carefully the local fieldwork is supervised.</blockquote>
<h2>4. Are the questionnaires culturally and linguistically adapted?</h2>
<p>Translation is not enough. Questions need to work in local languages and in the way people actually talk. Ask whether instruments are reviewed by local researchers, whether cognitive testing is available, and how concepts like brand awareness or household income are handled across contexts.</p>
<h2>5. What does quality assurance look like during fieldwork?</h2>
<p>Back-checks, spot-checks, GPS verification, interview duration monitoring and daily data reviews are the basics. The details matter: who reviews the data, how quickly, and what happens when problems appear.</p>
<ul>
  <li>Request a written quality assurance plan before fieldwork starts</li>
  <li>Agree on key indicators: completion time floors, back-check shares, quota tolerances</li>
  <li>Ask for daily fieldwork updates so issues surface early, not at the end</li>
</ul>
<p>Sample decisions made early shape everything downstream. Five careful questions at the start can save a study from findings that cannot be used with confidence.</p>
""",
    },
    {
        "file": "online-focus-groups-in-africa.html",
        "title": "Focus groups are moving online — what we learned running them in Lagos",
        "cat": "Qualitative",
        "date": "28 October 2026",
        "readtime": "4 min",
        "image": "images/service-qualitative.jpg",
        "excerpt": "Online and hybrid focus groups work differently across African markets. Lessons from recent fieldwork.",
        "body": """
<p>Online focus groups accelerated everywhere in recent years — but they work differently across African markets. Running them in Lagos taught us that convenience and reach come with real trade-offs, and that good moderation matters more online, not less.</p>
<h2>Connectivity is part of the method</h2>
<p>When participants join from home, connection quality becomes a research variable. We now budget for data stipends, test connections during screening, and keep a phone-dial-in backup for every session. A participant who drops mid-answer is not just a technical inconvenience — it can silence the quietest voice in the group.</p>
<h2>Recruitment needs more verification, not less</h2>
<p>Without a physical venue, screening and identity verification must do more work. We combine pre-screening calls, ID checks and device checks to ensure the right people show up — and to keep one enthusiastic respondent from appearing twice.</p>
<h2>Hybrid beats fully online for some topics</h2>
<p>For sensitive topics or lower-connectivity communities, a hybrid approach works best: a local moderator with a small in-person group, streamed to remote observers. Clients see the discussion live, and respondents engage more naturally in a familiar setting.</p>
<blockquote>The screen changes the room. The moderator's job is to rebuild the room around it.</blockquote>
<h2>What we changed in practice</h2>
<ul>
  <li>Shorter sessions (75–90 minutes) with a clear break structure</li>
  <li>More visual stimuli shared in advance for low-bandwidth participants</li>
  <li>Local-language moderation with same-day debrief notes in English</li>
  <li>Consent captured digitally, with a voice-over explanation for lower literacy</li>
</ul>
<p>Online focus groups are not a cheaper version of the in-person thing — they are their own method. Designed deliberately, they open up markets and voices that traditional scheduling would miss.</p>
""",
    },
    {
        "file": "data-quality-checks-in-fieldwork.html",
        "title": "Data quality checks that actually work in the field",
        "cat": "Data Quality",
        "date": "9 October 2026",
        "readtime": "6 min",
        "image": "images/service-monitoring.jpg",
        "excerpt": "Spotting careless responses and enumerator drift before they reach your dataset — practical checks we run.",
        "body": """
<p>Every research team says data quality matters. Far fewer can describe exactly how it is protected during fieldwork. These are the checks we build into every Survey Africa project — practical measures that catch problems while interviews can still be fixed.</p>
<h2>Before fieldwork: the instrument is the first checkpoint</h2>
<p>Most quality problems begin in the questionnaire. Skip patterns that cannot work, double-barrelled questions and unexplained scales create confusion that looks like respondent error later. We run instrument reviews and pilot interviews in the target market before full launch.</p>
<h2>During fieldwork: monitor the process, not just the totals</h2>
<h3>Interview duration</h3>
<p>Completions that are far faster than the pilot average deserve review. Our dashboards flag interviews below the expected duration floor for supervisor follow-up.</p>
<h3>Back-checks and spot-checks</h3>
<p>A share of every enumerator's completes is revisited by a different team member — verifying key answers and confirming the interview took place. In-person spot-checks and GPS stamps add another layer where available.</p>
<h3>Response patterns</h3>
<p>Straight-lining, extreme-pattern answering and identical open-text responses are flagged automatically and reviewed daily — not at the end of fieldwork when quotas are already closed.</p>
<blockquote>Quality assurance is not a final report. It is a daily habit during fieldwork.</blockquote>
<h2>Enumerator drift is real — manage it</h2>
<p>Even well-trained interviewers drift: paraphrasing questions differently, subtly leading respondents, or skipping probes. Daily debriefs, audio audits (with consent) and ongoing coaching keep the team consistent across the fieldwork window.</p>
<h2>After fieldwork: clean with documentation</h2>
<ul>
  <li>Every excluded interview is logged with a reason, never silently dropped</li>
  <li>Weighting decisions are documented alongside the raw data</li>
  <li>Clients receive both the clean dataset and the quality summary</li>
</ul>
<p>Data you can use with confidence is the product of dozens of small, boring, consistent checks. That is what good fieldwork looks like — and why it is worth insisting on.</p>
""",
    },
    {
        "file": "running-comparable-multi-country-trackers.html",
        "title": "From Lagos to Kigali: running comparable multi-country trackers",
        "cat": "Multi-country",
        "date": "21 September 2026",
        "readtime": "5 min",
        "image": "images/service-market.jpg",
        "excerpt": "How to keep instruments, sampling and fieldwork consistent enough to compare — without ignoring local realities.",
        "body": """
<p>Multi-country trackers promise comparable numbers across markets. In practice, comparison breaks down when instruments, sampling and fieldwork drift apart country by country. Here is how we keep studies comparable without erasing local realities.</p>
<h2>Start with a shared core, then localise deliberately</h2>
<p>We build a fixed core questionnaire — same questions, same scales, same order — and an agreed local module for market-specific issues. The core is never edited locally without central sign-off. Localisation happens where it belongs: in examples, brand lists, language and probes.</p>
<h2>Translation is a chain of decisions</h2>
<p>Forward translation, back-translation and local review catch most problems. But conceptual equivalence matters more than literal equivalence. A question about "household income" or "brand trust" may need different framing in different languages while preserving what is being measured.</p>
<h2>Harmonise sampling frames before fieldwork</h2>
<p>If one country samples online and another face-to-face, some difference is structural — not a trend. We agree the sampling approach market by market, document coverage differences explicitly, and interpret results with those differences in view.</p>
<blockquote>Comparability is not sameness. It is knowing exactly where the methods differ — and what those differences mean for the numbers.</blockquote>
<h2>Run fieldwork in parallel, review data together</h2>
<ul>
  <li>Shared fieldwork calendars keep markets in the same wave window</li>
  <li>Daily cross-market data reviews catch one-market anomalies early</li>
  <li>Central QA standards with local supervision in every market you operate in</li>
</ul>
<h2>Report trends with honest caveats</h2>
<p>When methodology changes — a new mode, a revised frame — we flag it in the trend series rather than smoothing it away. Decision-makers can handle nuance; what they cannot handle is a false trend line.</p>
<p>From Lagos to Kigali, the goal is the same: numbers that tell the truth about each market — and a structure that lets you compare them honestly.</p>
""",
    },
    {
        "file": "getting-respondent-incentives-right.html",
        "title": "Cash, airtime or vouchers? Getting respondent incentives right",
        "cat": "Incentives",
        "date": "3 September 2026",
        "readtime": "4 min",
        "image": "images/service-consumer.jpg",
        "excerpt": "Incentive choices affect participation and data quality. What works in different African communities.",
        "body": """
<p>Incentives are not just a line item — they affect who participates, how seriously respondents take the exercise, and whether your fieldwork is welcomed in a community. Getting them right matters across African markets where what is appropriate varies widely.</p>
<h2>Match the incentive to the context</h2>
<p>Mobile money and airtime work well in high-connectivity urban settings. In rural or lower-connectivity areas, cash or goods may be more practical and more appreciated. The right choice depends on local norms, respondent profile and the length of the interview.</p>
<h2>Fair, not coercive</h2>
<p>The ethical line is compensation for time and effort — not payment for answers. We set incentive levels against local norms for the time requested, and we explain clearly that participation is voluntary and answers are confidential.</p>
<h2>Be transparent about reward terms</h2>
<p>Respondents should know before the interview what they will receive and when. Unclear reward promises damage trust — not just in the study, but in the community's willingness to participate in future research.</p>
<blockquote>A well-judged incentive says: we value your time. A poorly judged one says: we are buying your opinion.</blockquote>
<h2>Practical notes from recent fieldwork</h2>
<ul>
  <li>Mobile airtime is efficient for short phone surveys and quick to deliver</li>
  <li>Mobile money works well for longer interviews and remote communities</li>
  <li>Cash remains the most universally understood option for in-person fieldwork</li>
  <li>Always budget for transportation where respondents travel to a venue</li>
</ul>
<p>Incentives are part of the research relationship. Treating them with care improves participation today and the reputation of research in the community tomorrow.</p>
""",
    },
    {
        "file": "reaching-hard-to-reach-communities.html",
        "title": "Reaching hard-to-reach communities without cutting corners",
        "cat": "Field Notes",
        "date": "18 August 2026",
        "readtime": "4 min",
        "image": "images/hero-1.jpg",
        "excerpt": "Remote areas, displaced populations and low-connectivity zones — fieldwork approaches that respect both people and method.",
        "body": """
<p>Some of the most important research questions concern the people who are hardest to reach: remote rural communities, displaced populations, low-connectivity zones and groups that rarely appear in standard sampling frames. Reaching them requires more effort — and more care.</p>
<h2>Start with local knowledge, not a map</h2>
<p>Local teams and community entry points matter enormously. Understanding language, social structures and everyday realities — who speaks for a community, when people are available, what topics need sensitivity — shapes everything from recruitment to consent.</p>
<h2>Adapt the method, keep the standard</h2>
<p>Hard-to-reach does not have to mean lower quality. It may mean paper-based collection with later digitisation, smaller clustered samples with careful weighting, or interviews scheduled around market days and farming cycles. The method flexes; the quality standards do not.</p>
<blockquote>Respect is a research method. Communities remember how they were treated long after the data is analysed.</blockquote>
<h2>Plan for the practical realities</h2>
<ul>
  <li>Longer fieldwork windows with buffer days for weather, roads and access</li>
  <li>Enumerator teams selected for language and community familiarity</li>
  <li>Consent processes adapted for literacy and local communication norms</li>
  <li>Offline-capable data collection tools with robust sync procedures</li>
</ul>
<h2>Safety and ethics first</h2>
<p>In sensitive contexts — displacement, conflict-affected areas, marginalised groups — informed consent, data protection and respondent safety take priority over sample size. If a study cannot be conducted safely and ethically, the right answer is to redesign it.</p>
<p>Reaching hard-to-reach communities is not charity work at the edge of research. For many organizations, it is the heart of the question. It deserves fieldwork that is both rigorous and respectful.</p>
""",
    },
]

os.makedirs("blog", exist_ok=True)
for a in ARTICLES:
    html = TEMPLATE.format(**a)
    with open(os.path.join("blog", a["file"]), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote blog/" + a["file"])
print("done:", len(ARTICLES), "articles")
