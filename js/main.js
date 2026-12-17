/* ============================================================
   Survey Africa — site interactions
   ============================================================ */
(function () {
  'use strict';

  /* ---------- Sticky header shadow ---------- */
  const header = document.querySelector('.site-header');
  if (header) {
    const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 10);
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ---------- Mobile offcanvas ---------- */
  const toggle = document.querySelector('.nav-toggle');
  const offcanvas = document.querySelector('.offcanvas');
  if (toggle && offcanvas) {
    const setOpen = (open) => {
      offcanvas.classList.toggle('open', open);
      toggle.classList.toggle('open', open);
      document.body.style.overflow = open ? 'hidden' : '';
    };
    toggle.addEventListener('click', () => setOpen(!offcanvas.classList.contains('open')));
    offcanvas.querySelectorAll('.offcanvas-close, .offcanvas-backdrop, a').forEach((el) =>
      el.addEventListener('click', () => setOpen(false))
    );
  }

  /* ---------- Hero slider (auto + rail buttons + progress) ---------- */
  const hero = document.querySelector('.hero');
  if (hero) {
    const slides = [...hero.querySelectorAll('.hero-slide')];
    const railBtns = [...hero.querySelectorAll('.hero-rail button')];
    const bar = hero.querySelector('.hero-progress .bar');
    let idx = 0;
    let timer = null;
    let start = 0;
    const DURATION = 7000;

    const show = (i) => {
      idx = (i + slides.length) % slides.length;
      slides.forEach((s, k) => s.classList.toggle('active', k === idx));
      railBtns.forEach((b, k) => b.classList.toggle('active', k === idx));
      start = performance.now();
    };

    const tick = (now) => {
      if (bar) {
        const pct = Math.min(1, (now - start) / DURATION);
        bar.style.width = (pct * 100).toFixed(1) + '%';
        if (pct >= 1) show(idx + 1);
      }
      timer = requestAnimationFrame(tick);
    };

    railBtns.forEach((b, k) =>
      b.addEventListener('click', () => {
        show(k);
      })
    );

    show(0);
    timer = requestAnimationFrame(tick);

    hero.addEventListener('mouseenter', () => {
      if (bar) bar.style.opacity = '0.35';
    });
    hero.addEventListener('mouseleave', () => {
      if (bar) bar.style.opacity = '1';
    });
  }

  /* ---------- Testimonials (avatar tabs) ---------- */
  const testi = document.querySelector('.testimonials');
  if (testi) {
    const tabs = [...testi.querySelectorAll('.testi-avatars button')];
    const quoteEl = testi.querySelector('.testi-quote');
    const dataEl = testi.querySelector('#testi-data');
    if (tabs.length && quoteEl && dataEl) {
      const data = JSON.parse(dataEl.textContent);
      const stars = (n) => '★'.repeat(n) + '☆'.repeat(5 - n);
      const render = (i) => {
        const t = data[i];
        quoteEl.querySelector('.stars').textContent = stars(t.rating || 5);
        quoteEl.querySelector('blockquote').textContent = t.quote;
        quoteEl.querySelector('.attrib strong').textContent = t.name;
        quoteEl.querySelector('.attrib span').textContent = t.role;
        tabs.forEach((b, k) => b.classList.toggle('active', k === i));
      };
      tabs.forEach((b, k) => b.addEventListener('click', () => render(k)));
      render(0);
    }
  }

  /* ---------- Reveal on scroll ---------- */
  const revealEls = [...document.querySelectorAll('.reveal')];
  if (revealEls.length && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add('in');
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12 }
    );
    revealEls.forEach((el) => io.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('in'));
  }

  /* ---------- Animated counters ---------- */
  const counters = [...document.querySelectorAll('[data-count]')];
  if (counters.length && 'IntersectionObserver' in window) {
    const cio = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (!e.isIntersecting) return;
          const el = e.target;
          const target = parseFloat(el.dataset.count);
          const suffix = el.dataset.suffix || '';
          const t0 = performance.now();
          const dur = 1600;
          const step = (now) => {
            const p = Math.min(1, (now - t0) / dur);
            const eased = 1 - Math.pow(1 - p, 3);
            el.textContent = Math.round(target * eased) + suffix;
            if (p < 1) requestAnimationFrame(step);
          };
          requestAnimationFrame(step);
          cio.unobserve(el);
        });
      },
      { threshold: 0.4 }
    );
    counters.forEach((el) => cio.observe(el));
  }

  /* ---------- Footer year ---------- */
  const yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();
})();
