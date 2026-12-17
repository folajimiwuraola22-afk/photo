/* ============================================================
   Survey Africa — BOOKING AVAILABILITY CONFIG
   ------------------------------------------------------------
   This is where YOU choose the dates and times offered on the
   "Book a meeting" page. Edit the values below and refresh.

   • timezone ......... IANA label shown to visitors (display only)
   • duration ......... meeting length in minutes
   • weeklyHours ...... default time slots per weekday (0 = Sunday)
   • dateOverrides .... add ["YYYY-MM-DD", ["09:00","10:30"]]
                        to force-open a closed date with custom times
   • blockedDates ..... ["YYYY-MM-DD"] to close a date that would
                        otherwise be open
   • advanceDays ...... minimum notice in days (0 = same day)
   • horizonWeeks ..... how many weeks ahead visitors may book
   ============================================================ */
window.SURVEY_AFRICA_BOOKING = {
  timezone: 'Africa/Lagos (WAT)',
  duration: 30,
  meetingTitle: 'Survey Africa — Discovery call (Google Meet)',
  weeklyHours: {
    0: [],                          // Sunday — closed
    1: ['09:00', '10:00', '11:00', '14:00'],   // Monday
    2: ['09:00', '10:00', '11:00', '14:00'],   // Tuesday
    3: ['09:00', '10:00', '11:00', '14:00'],   // Wednesday
    4: ['09:00', '10:00', '11:00', '14:00'],   // Thursday
    5: ['09:00', '10:00', '11:00'],            // Friday
    6: []                           // Saturday — closed
  },
  dateOverrides: [
    // Force-open examples (uncomment / edit as needed):
    // ['2026-12-20', ['10:00', '11:30', '15:00']],
  ],
  blockedDates: [
    // Public holidays / days off:
    '2026-12-25',
    '2026-12-26',
    '2027-01-01'
  ],
  advanceDays: 1,
  horizonWeeks: 8
};
