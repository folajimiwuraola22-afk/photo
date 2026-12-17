/* ============================================================
   Survey Africa — meeting booking widget
   Renders an availability calendar from js/booking-config.js,
   lets the visitor pick a date + time slot, and produces a
   Google Meet booking request (email + downloadable .ics).
   ============================================================ */
(function () {
  'use strict';

  const CFG = window.SURVEY_AFRICA_BOOKING;
  const root = document.getElementById('booking-widget');
  if (!CFG || !root) return;

  const monthTitle = root.querySelector('.cal-nav h4');
  const calDays = root.querySelector('.cal-days');
  const prevBtn = root.querySelector('[data-cal="prev"]');
  const nextBtn = root.querySelector('[data-cal="next"]');
  const slotsWrap = root.querySelector('.slot-grid');
  const slotsEmpty = root.querySelector('.slots-empty');
  const summaryDate = root.querySelector('[data-sum="date"]');
  const summaryTime = root.querySelector('[data-sum="time"]');
  const summaryDur = root.querySelector('[data-sum="duration"]');
  const form = root.querySelector('#booking-form');
  const successBox = root.querySelector('#booking-success');

  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December'];
  const WEEKDAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];

  const today = new Date();
  today.setHours(0, 0, 0, 0);

  const minDate = new Date(today);
  minDate.setDate(minDate.getDate() + (CFG.advanceDays || 0));

  const maxDate = new Date(today);
  maxDate.setDate(maxDate.getDate() + (CFG.horizonWeeks || 8) * 7);

  let viewYear = minDate.getFullYear();
  let viewMonth = minDate.getMonth();
  let selectedDate = null; // 'YYYY-MM-DD'
  let selectedTime = null; // 'HH:MM'

  /* ---------- helpers ---------- */
  const iso = (y, m, d) =>
    y + '-' + String(m + 1).padStart(2, '0') + '-' + String(d).padStart(2, '0');

  const parseISO = (s) => {
    const [y, m, d] = s.split('-').map(Number);
    return new Date(y, m - 1, d);
  };

  const prettyDate = (s) => {
    const dt = parseISO(s);
    return WEEKDAYS[(dt.getDay() + 6) % 7] + ', ' + dt.getDate() + ' ' +
      MONTHS[dt.getMonth()] + ' ' + dt.getFullYear();
  };

  const slotsFor = (isoDate) => {
    const dt = parseISO(isoDate);
    const override = (CFG.dateOverrides || []).find((o) => o[0] === isoDate);
    if (override) return override[1].slice();
    if ((CFG.blockedDates || []).includes(isoDate)) return [];
    return (CFG.weeklyHours && CFG.weeklyHours[dt.getDay()]) || [];
  };

  const isOpen = (isoDate) => {
    const dt = parseISO(isoDate);
    return dt >= minDate && dt <= maxDate && slotsFor(isoDate).length > 0;
  };

  /* ---------- calendar render ---------- */
  const renderCalendar = () => {
    monthTitle.textContent = MONTHS[viewMonth] + ' ' + viewYear;
    calDays.innerHTML = '';

    const first = new Date(viewYear, viewMonth, 1);
    const startPad = (first.getDay() + 6) % 7; // Monday-first
    const daysInMonth = new Date(viewYear, viewMonth + 1, 0).getDate();

    for (let i = 0; i < startPad; i++) {
      const cell = document.createElement('div');
      cell.className = 'cal-day muted';
      calDays.appendChild(cell);
    }

    for (let d = 1; d <= daysInMonth; d++) {
      const cell = document.createElement('div');
      const key = iso(viewYear, viewMonth, d);
      cell.className = 'cal-day';
      cell.textContent = d;

      if (isOpen(key)) {
        cell.classList.add('open');
        const dot = document.createElement('span');
        dot.className = 'dot';
        cell.appendChild(dot);
        if (key === selectedDate) cell.classList.add('selected');
        cell.setAttribute('role', 'button');
        cell.setAttribute('tabindex', '0');
        cell.setAttribute('aria-label', 'Select ' + key);
        cell.addEventListener('click', () => selectDate(key));
        cell.addEventListener('keydown', (e) => {
          if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); selectDate(key); }
        });
      } else {
        cell.classList.add('muted');
        cell.setAttribute('aria-disabled', 'true');
      }
      calDays.appendChild(cell);
    }

    prevBtn.disabled = viewYear === minDate.getFullYear() && viewMonth === minDate.getMonth();
    nextBtn.disabled = viewYear === maxDate.getFullYear() && viewMonth === maxDate.getMonth();
  };

  /* ---------- slots render ---------- */
  const renderSlots = () => {
    slotsWrap.innerHTML = '';
    if (!selectedDate) {
      slotsWrap.style.display = 'none';
      slotsEmpty.style.display = 'block';
      slotsEmpty.textContent = 'Pick an available date on the calendar to see meeting times.';
      return;
    }
    const slots = slotsFor(selectedDate);
    if (!slots.length) {
      slotsWrap.style.display = 'none';
      slotsEmpty.style.display = 'block';
      slotsEmpty.textContent = 'No times available on this date. Please choose another day.';
      return;
    }
    slotsEmpty.style.display = 'none';
    slotsWrap.style.display = 'grid';
    slots.forEach((t) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'slot' + (t === selectedTime ? ' selected' : '');
      b.textContent = fmt(t);
      b.addEventListener('click', () => {
        selectedTime = t;
        renderSlots();
        updateSummary();
      });
      slotsWrap.appendChild(b);
    });
  };

  const fmt = (hhmm) => {
    const [h, m] = hhmm.split(':').map(Number);
    const ampm = h >= 12 ? 'PM' : 'AM';
    const h12 = ((h + 11) % 12) + 1;
    return h12 + ':' + String(m).padStart(2, '0') + ' ' + ampm;
  };

  const selectDate = (key) => {
    selectedDate = key;
    selectedTime = null;
    renderCalendar();
    renderSlots();
    updateSummary();
  };

  const updateSummary = () => {
    summaryDate.textContent = selectedDate ? prettyDate(selectedDate) : '—';
    summaryTime.textContent = selectedTime ? fmt(selectedTime) : '—';
    summaryDur.textContent = (CFG.duration || 30) + ' minutes · ' + CFG.timezone;
  };

  /* ---------- navigation ---------- */
  prevBtn.addEventListener('click', () => {
    viewMonth--;
    if (viewMonth < 0) { viewMonth = 11; viewYear--; }
    renderCalendar();
  });
  nextBtn.addEventListener('click', () => {
    viewMonth++;
    if (viewMonth > 11) { viewMonth = 0; viewYear++; }
    renderCalendar();
  });

  /* ---------- submit: build booking request ---------- */
  const ENDPOINT = root.dataset.endpoint || '';      // optional Formspree-style URL
  const BOOKING_EMAIL = root.dataset.email || 'mail@fieldworkafrica.com';

  const buildIcs = (name, org) => {
    const dt = parseISO(selectedDate);
    const [h, m] = selectedTime.split(':').map(Number);
    dt.setHours(h, m, 0, 0);
    const end = new Date(dt.getTime() + (CFG.duration || 30) * 60000);
    const z = (n) => String(n).padStart(2, '0');
    const stamp = (d) =>
      d.getFullYear() + z(d.getMonth() + 1) + z(d.getDate()) + 'T' +
      z(d.getHours()) + z(d.getMinutes()) + '00';
    return [
      'BEGIN:VCALENDAR',
      'VERSION:2.0',
      'PRODID:-//Survey Africa//Booking//EN',
      'BEGIN:VEVENT',
      'UID:' + Date.now() + '@surveyafrica',
      'DTSTART:' + stamp(dt),
      'DTEND:' + stamp(end),
      'SUMMARY:' + CFG.meetingTitle,
      'DESCRIPTION:Requested by ' + name + (org ? ' (' + org + ')' : '') +
        '. A Google Meet link will be sent to your email once the meeting is confirmed.',
      'LOCATION:Google Meet (link provided on confirmation)',
      'END:VEVENT',
      'END:VCALENDAR'
    ].join('\r\n');
  };

  const download = (filename, text) => {
    const blob = new Blob([text], { type: 'text/calendar;charset=utf-8' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
  };

  form.addEventListener('submit', (e) => {
    e.preventDefault();

    if (!selectedDate || !selectedTime) {
      alert('Please choose a date and a time slot for your meeting.');
      return;
    }

    const name = form.querySelector('#bk-name').value.trim();
    const email = form.querySelector('#bk-email').value.trim();
    const org = form.querySelector('#bk-org').value.trim();
    const topic = form.querySelector('#bk-topic').value.trim();

    const subject = 'Meeting request: ' + prettyDate(selectedDate) + ' at ' + fmt(selectedTime);
    const body = [
      'New meeting booking request',
      '---------------------------',
      'Name:  ' + name,
      'Email: ' + email,
      'Organisation: ' + (org || '—'),
      'Date:  ' + prettyDate(selectedDate),
      'Time:  ' + fmt(selectedTime) + ' (' + CFG.timezone + ')',
      'Duration: ' + (CFG.duration || 30) + ' minutes',
      'Topic: ' + (topic || '—'),
      '',
      'A Google Meet link should be created and sent to the visitor.'
    ].join('\n');

    // Optional: POST to an email service (Formspree-style) when configured.
    if (ENDPOINT) {
      fetch(ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ name, email, organisation: org, topic, date: selectedDate, time: selectedTime, timezone: CFG.timezone, _subject: subject, message: body })
      }).catch(() => {/* fallback below still runs */});
    }

    // Always provide a direct mailto fallback so the request is never lost.
    const mailto =
      'mailto:' + BOOKING_EMAIL +
      '?subject=' + encodeURIComponent(subject) +
      '&body=' + encodeURIComponent(body);

    // Confirmation UI + .ics download + mailto handoff.
    try { download('survey-africa-meeting.ics', buildIcs(name, org)); } catch (err) { /* download unsupported — email handoff still works */ }
    successBox.classList.add('show');
    successBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    successBox.dataset.mailto = mailto;
    const link = successBox.querySelector('.mailto-link');
    if (link) link.href = mailto;
    form.reset();
  });

  /* ---------- init ---------- */
  renderCalendar();
  renderSlots();
  updateSummary();
})();
