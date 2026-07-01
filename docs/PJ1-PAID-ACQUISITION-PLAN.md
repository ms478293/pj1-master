# PJ1 — Paid Acquisition Launch Plan (Google Ads first)

_Goal: turn on real, high-intent demand into the booking funnel. Gated on analytics
being live (see PJ1-BOOKINGS-GAP-DIAGNOSIS.md, item 1). Do NOT spend until the Google
Ads conversion tag fires on form submit._

## 0. Prerequisites (DO THESE FIRST — 1 day)
- [ ] GTM container on all pages.
- [ ] GA4 property + GTM tag.
- [ ] Google Ads account + conversion action "Booking Request" → fires on /api/public/lead
      success (form submit). Import into GA4 as key event too.
- [ ] Meta Pixel + "Lead" event (for later Meta/IG retargeting).
- [ ] Microsoft Clarity (free session replay — watch real users hit the form).
- [ ] Call tracking: the site shows +1 917 750 8340. Use a Google Ads call extension +
      a tracked number (or at minimum a dynamic tel: with gclid logging) so phone leads
      are attributed. In charter, a LOT of high-value leads call instead of form-fill.

## 1. Account structure (Google Search, exact + phrase)
Campaign A — "Charter Core" (highest intent, highest budget)
  Ad groups (tight, 1 theme each, exact+phrase):
    - private jet charter / private jet rental
    - private jet charter [near me / nyc / new york] (geo-scope to your strongest markets)
    - charter a private jet / book a private jet
  Negatives: jobs, salary, cost calculator-only tire-kickers, "cheap", "fractional"
    (separate campaign), "jet ski", "netjets"/"vistajet" brand (separate competitor camp).

Campaign B — "Empty Legs" (price-sensitive, high volume, great lead magnet)
  Ad groups: empty leg flights, empty leg [route], discounted private jet
  Landing page: /empty-leg-flights (already exists — turn on EMPTY_LEG_FEED_URL so it has
    live inventory; a static empty-leg page converts far worse than a live one).

Campaign C — "Routes / Occasion" (your SEO landers double as ad LPs)
  You already built route + occasion pages (los-angeles-to-scottsdale, wedding-,
  group-, last-minute-, business-, with-pets). Each maps to an ad group with matching
  intent → send the click to the exact lander, not the homepage.

Campaign D — "Competitor / Comparison" (you already have the content)
  pj1-vs-netjets, vs-fractional-ownership, vs-jet-card, vs-first-class.
  Bid on competitor + comparison terms; LP = the matching comparison page.

## 2. Budget & bidding (start conservative, let data drive)
- Start: $150–300/day across A+B only. Manual CPC or Maximize Clicks for the first
  ~2 weeks to gather conversion data, THEN switch to tCPA/Maximize Conversions once
  you have 15–30 conversions.
- Charter CPCs are high ($8–25+ on core terms). Expect a small number of high-value
  leads, not 200/day from ads alone. ONE booked charter (~$20k–100k+ revenue) pays for
  months of ad spend — that's the math that makes this work.
- Geo: start with your strongest catchments (NYC metro given the 420 Lexington Ave
  address + TEB/HPN proximity), expand as ROAS proves out.

## 3. Conversion tracking events to define
- booking_request (form submit success) — PRIMARY
- phone_call (call extension / tracked number) — PRIMARY
- empty_leg_inquiry
- scroll_75 + form_open (micro-conversions for optimization signal)

## 4. Landing page rules
- High-intent ad → matching deep page (route/occasion/comparison), NOT the homepage.
- Booking CTA above the fold on every LP. Form already strong; keep it 1-click-open.
- Add trust signals near the form: safety standards, 24/7, response-time promise.

## 5. Beyond Google (sequence after Google proves out)
- Meta/IG: retargeting site visitors + lookalikes off the lead list (pixel already
  installed in prereqs). Prospecting on IG works for luxury/aspirational charter creative.
- LinkedIn: you're already connected (Doug Cohen) — sponsored content to
  finance/exec/title audiences for the business-charter angle.
- Empty-leg email/SMS: once the feed is live, empty legs are the best re-engagement hook.

## 6. Reporting cadence
- Weekly: spend, clicks, CPC, conv, CPL, cost/booked-charter by campaign.
- Kill/scale rule: pause ad groups with 0 conv after ~50 clicks; scale ones under target CPL.

## Honest expectation setting
Paid search is the fastest lever but it buys QUALIFIED LEADS, not 200 instant bookings.
The path to high volume is: instrument → buy intent traffic → convert well → reinvest
booked-charter margin into more spend + let SEO (already scaffolded) mature over 3–6 months.
