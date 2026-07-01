# PJ1 — Why You're Not Getting 200 Bookings/Day

_Diagnosis run 2026-06-22 from the MacBook. Read-only checks against the LIVE site + local source. No live infra mutated._

## TL;DR — It is NOT a broken funnel. It is a missing acquisition + measurement layer.

The machine works:
- `https://privatejetone.vip/` → **200**, 122ms.
- `https://app.privatejetone.vip/` (ops) → **200**.
- `POST /api/public/lead` → **200** + real `lead_id`. Bookings flow end-to-end.

So nothing is "broken." 200 booking REQUESTS/day = ~6,000/month. For a private-jet
brokerage that is a tens-of-millions-in-volume operation with a serious paid-media +
SDR engine behind it. A live site that accepts forms does not produce that on its own.
You are measuring an acquisition KPI against a product with **zero acquisition turned on.**

---

## The 4 holes, in order of cost to you

### 1. ZERO ANALYTICS / CONVERSION TRACKING (most critical)
- Scanned all **171 HTML pages**: no GA4, no Google Ads tag (AW-), no Meta Pixel,
  no Microsoft Clarity, no GTM. Nothing.
- Consequence A: you cannot SEE traffic, sources, or form abandonment — so "why no
  bookings" is currently unanswerable with data.
- Consequence B (the expensive one): **you cannot run paid ads** until this exists.
  Without a conversion pixel, Google/Meta optimize toward clicks, not bookings —
  you'd torch budget. **This must be fixed BEFORE spending a dollar on ads.**
- FIX: GTM container on every page → fire GA4 + Google Ads conversion + Meta Pixel
  on booking-form submit + Clarity for session replay. Form already emits a clean
  submit event we can hook. ~1 day of work, deployable to the website folder.

### 2. THE 50 EXACT-MATCH DOMAINS ARE DARK (free traffic you already paid for)
- You own 50 exact-match .coms (expire 2027-06-09) — the entire point was SEO/redirect
  traffic into the booking funnel.
- Live test: `privatejetone.com` does not even resolve (000); other .coms 301 to their
  OWN www, not to you. **Redirects were never wired up** — blocked on a Cloudflare token
  that lacks Bulk URL Redirect + Dynamic URL Redirect edit perms (noted in your own README).
- Consequence: 50 domains sending ZERO traffic to the form. Pure waste.
- FIX: a CF token with `Account → Bulk URL Redirects → Edit` + `Zone → Dynamic URL
  Redirects → Edit`, then run the redirect package (prepared, see deploy doc). 1 hour
  once the token scope is fixed.

### 3. NO DEMAND ENGINE IS RUNNING
- Empty-leg ingester is dark (`EMPTY_LEG_FEED_URL` unset) — empty-leg flights are the
  #1 organic lead magnet in charter. Off.
- LinkedIn/Sales-Nav outreach is connect-DRAFT only (human approval) — not a volume
  channel by design.
- No Google Ads, no Meta, no paid search on "private jet charter NYC", "empty leg
  flights", "private jet to [city]" — the highest-intent queries in the category.
- Consequence: the only traffic is whatever trickles in organically to a 6-week-old
  domain. SEO on a new domain takes 3–6 months to rank; you can't wait for it AND
  you're not feeding it paid traffic in the meantime.

### 4. CONVERSION-RATE CEILING (matters once traffic arrives)
- Luxury charter sites convert ~1–3% of visitors to a quote request. 200/day implies
  ~7,000–20,000 qualified visitors/day. You are nowhere near that intake.
- The booking form itself is good (multi-leg, trip-type toggle, notes, required fields,
  fires a Resend notify to doug@/info@). Minor CRO upside listed in the CRO section,
  but traffic is the bottleneck, not the form.

---

## What actually has to happen to move toward high booking volume

1. **Instrument first** (analytics + pixels). You cannot manage what you cannot measure,
   and you cannot run ads without it. → Item 1.
2. **Capture the free traffic** (wire the 50 domains). → Item 2.
3. **Buy intent traffic** (Google Search Ads on high-intent charter queries, tightly
   geo+keyword scoped, conversion-optimized). → see PJ1-PAID-ACQUISITION-PLAN.md.
4. **Turn on the organic lead magnet** (empty-leg feed) so the site has fresh,
   shareable, high-intent inventory.
5. **Then** optimize conversion rate against real funnel data.

Realistic trajectory: bookings ramp over weeks as paid search spins up + SEO matures —
not a switch that flips to 200/day. The lever that moves fastest is **paid search,
gated on analytics being live first.**

---

## Verified facts (so we're arguing from data, not vibes)
- Site/admin/booking endpoint: all 200, funnel mechanically intact.
- 171 HTML pages, 107-URL sitemap, robots.txt present, clean canonical + OG/Twitter
  meta, JSON-LD with telephone — SEO scaffolding is GOOD.
- Booking form: trip-type (One Way/Round/Multi-City), name/email/phone/departure/date/
  passengers/destination/notes + dynamic legs; POSTs to /api/public/lead.
- Analytics/pixels: NONE (0 of 171 pages).
- Phone on site: +1 917 750 8340. Public email shown via Cloudflare email-protection.
- Test lead created during diagnosis: `b1783a8d167c461284b3bfb99978ebd6` (delete from ops).
