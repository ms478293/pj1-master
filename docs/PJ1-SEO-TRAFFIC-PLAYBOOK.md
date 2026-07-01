# Private JetOne — SEO & Traffic Growth Playbook

**Goal:** Drive qualified traffic and quote-form submissions to **privatejetone.vip**, a NY-based on-demand private jet charter broker.

**Context:** The site just shipped ~79 new SEO pages — 28 city pages (`/private-jet-charter/<city>`), 30 route pages (`/routes/<slug>`), 10 aircraft pages (`/aircraft/<slug>`), 8 buyer guides, and 3 hubs — plus `sitemap.xml` and a quote form posting to `/api/public/lead`.

**How to read this doc:** Sections 1–4 are "do this week" mechanics. Sections 5–7 are ongoing programs. Section 8 is the schedule. Section 9 sets honest expectations so nobody panics when SEO takes a quarter to bite.

**Key NAP (Name / Address / Phone) — use this EXACT format everywhere:**

```
Private JetOne
420 Lexington Ave, New York, NY 10170
+1 917 750 8340
sales@privatejetone.vip
https://privatejetone.vip
```

> Consistency of NAP across every directory, profile, and ad is a ranking signal. Copy-paste it; never retype it.

---

## 1. IMMEDIATE INDEXING (do today)

Until Google and Bing have crawled the sitemap, the 79 new pages effectively don't exist in search. This is the single highest-priority technical task.

### 1.1 Google Search Console (GSC) — verify the property

1. Go to **https://search.google.com/search-console** and sign in with the Google account you'll use long-term (use a shared/brand Google account, not a personal one).
2. Click **Add property** → choose **Domain** property (covers http/https + www + all subdomains in one shot). Enter `privatejetone.vip`.
3. Google gives you a **DNS TXT record**. This is the easiest method because DNS is already in Cloudflare:
   - Cloudflare dashboard → `privatejetone.vip` zone → **DNS** → **Add record**.
   - Type: `TXT`, Name: `@`, Content: paste the `google-site-verification=...` string Google gave you, TTL: Auto, Proxy: N/A (TXT can't be proxied).
   - Save, wait 1–5 min, click **Verify** in GSC.
4. **Alternative (HTML file)** if you prefer a URL-prefix property: download the `googleXXXX.html` file Google provides, deploy it to the site root so it loads at `https://privatejetone.vip/googleXXXX.html`, then click Verify. (Domain + DNS is still recommended.)

### 1.2 Submit the sitemap

1. In GSC, left nav → **Sitemaps**.
2. Enter `sitemap.xml` in the box (the field is relative to the domain) and **Submit**.
3. Full URL for reference: `https://privatejetone.vip/sitemap.xml`.
4. **Important:** Google **retired the sitemap ping endpoint** (the old `google.com/ping?sitemap=` call) in 2023. Pinging does nothing now — **submitting in GSC is the only supported way** to tell Google about your sitemap. Don't rely on automated ping scripts.

### 1.3 Request indexing on your top pages

For the ~10 most important URLs (homepage, 3 hubs, top 3–4 city pages like NYC / Miami / LA, top 1–2 route pages), use GSC's **URL Inspection** tool → paste URL → **Request Indexing**. This nudges Google to crawl them in hours/days instead of weeks. (You can't do all 79 this way — daily quota is limited — so prioritize money pages.)

### 1.4 Bing Webmaster Tools

Bing/DuckDuckGo traffic is small but free and converts well for B2B/affluent users.

1. Go to **https://www.bing.com/webmasters**.
2. Click **Import** → **Import from Google Search Console** → authorize. Bing pulls in your verified site and sitemap automatically. (If import fails, add the site manually and verify via the same DNS TXT method, then submit `https://privatejetone.vip/sitemap.xml` under **Sitemaps**.)

### 1.5 Verify robots & sitemap health

- Confirm `https://privatejetone.vip/robots.txt` does **not** block `/private-jet-charter/`, `/routes/`, `/aircraft/`, or `/guides/`, and that it references the sitemap: `Sitemap: https://privatejetone.vip/sitemap.xml`.
- Open `sitemap.xml` in a browser and confirm all 79 URLs are present, return 200, and use `https://` + the apex domain (not `www`, not `app.`).

---

## 2. GOOGLE BUSINESS PROFILE (GBP)

A verified Google Business Profile makes Private JetOne show up in the right-hand "knowledge panel" for brand searches, in Google Maps, and in the local pack — and it's free.

### 2.1 Create / claim

1. Go to **https://business.google.com** → **Add your business**.
2. **Business name:** `Private JetOne`
3. **Category (primary):** `Charter service`. Add secondary categories: `Aviation consultant` and/or `Airport shuttle service` if offered. ("Aviation" maps to these in Google's taxonomy.)
4. **Address:** `420 Lexington Ave, New York, NY 10170`. If you don't take walk-in clients, set it as a **service-area business** and you can hide the street address while still ranking in NYC.
5. **Service areas:** add the metros you serve — New York City, Manhattan, the Hamptons, Westchester, Teterboro (TEB), White Plains (HPN), plus key destination metros you fly to (Miami, Los Angeles, Las Vegas, Aspen, Boston). You can list up to ~20.
6. **Phone:** `+1 917 750 8340`
7. **Website:** `https://privatejetone.vip`
8. **Email/contact:** `sales@privatejetone.vip`

### 2.2 Verify

Google will offer **postcard** (mailed to 420 Lexington, ~5–14 days), **phone**, **email**, or **video** verification depending on category. For service-area/aviation businesses, **video verification** is increasingly required — record a short walkthrough showing the office signage, the address, and business materials. Complete whichever method is offered promptly; the profile won't appear publicly until verified.

### 2.3 After verification (do once, maintain monthly)

- Fill **every** field: hours (24/7 if you take after-hours requests), services list (one entry per offering: "Private Jet Charter", "Empty Leg Flights", "Group Charter", "Jet Card"), business description (160+ words, include "private jet charter," "New York," "on-demand").
- Add **10+ photos** (aircraft interiors, NYC skyline, branded materials) — listings with photos get materially more clicks.
- Set the **website link to the homepage**, and use the **"Appointments / Get quote" button** pointing to your quote form URL.
- Start collecting **reviews** from real clients — even 5–10 reviews dramatically lift trust and local ranking.

### 2.4 Why it matters

Brand searches ("Private JetOne") will show a polished panel instead of nothing, which protects conversions from people who heard about you from an ad and Google you before submitting. Locally, "private jet charter near me" / "private jet NYC" can surface your profile in Maps. It also feeds NAP consistency for the citation work in Section 6.

---

## 3. GOOGLE ADS (instant traffic)

Paid search is the **only** lever that produces same-day quote submissions while SEO matures. Charter is a high-CPC vertical — expect **$8–$30+ per click** on high-intent terms — so structure tightly and lean on negatives to avoid burning budget on tire-kickers and job-seekers.

### 3.1 Account structure (Search campaigns)

Run as **separate campaigns or ad groups** so budgets and bids can be tuned independently:

| Ad group / campaign | Intent | Landing page target |
|---|---|---|
| **Brand** | People searching "Private JetOne" | Homepage `/` |
| **High-intent** | "private jet charter", "charter a private jet", "private jet rental" | Hub `/private-jet-charter/` or `/` |
| **City** (one ad group per city) | "private jet charter <city>" | `/private-jet-charter/<city>` |
| **Route** (one ad group per route) | "<origin> to <dest> private jet" | `/routes/<slug>` |
| **Cost** | "private jet charter cost", "private jet hire price" | Relevant buyer guide / cost page |
| **Empty legs** | "empty leg flights", "empty leg deals <city>" | Empty-leg page |
| **Competitor-conquesting** | Competitor brand names | Comparison page or `/` |

**Match-type policy:** Use **Phrase** and **Exact** match as the workhorses. Add **Broad match ONLY** with a Smart Bidding strategy (tROAS/Max Conversions) once you have conversion data, and **always paired with a strong negative list**. Never run naked broad match on day one in a $20-CPC vertical.

---

### Ad Group A — HIGH-INTENT (core)

**Landing page:** `https://privatejetone.vip/private-jet-charter/` (hub) or homepage.

**Keywords:**
```
[private jet charter]
[charter a private jet]
[private jet rental]
"private jet charter"
"charter a private jet"
"private jet rental"
"rent a private jet"
"private jet booking"
"on demand private jet"
"private aircraft charter"
"private jet charter service"
"book a private jet"
```

**Negative keywords (apply at campaign level to ALL ad groups):**
```
-jobs -job -salary -salaries -hiring -career -careers -intern -internship
-owner -ownership -buy -buying -"for sale" -sale -purchase -price to buy
-fractional -netjets card -jet card cost -timeshare
-"how to become" -pilot -"pilot jobs" -license -training -school -course
-cheap -cheapest -free -"for free" -budget -economy
-toy -model -rc -drone -simulator -game -gta -roblox
-wiki -wikipedia -meaning -definition -reddit
```

**RSA #1 (High-intent → hub):**
- Headlines (≤30 chars):
  1. `Private Jet Charter NYC`
  2. `Charter A Private Jet Today`
  3. `On-Demand Private Jets`
  4. `Instant Private Jet Quote`
  5. `Book A Private Jet Fast`
  6. `Fly Private From New York`
  7. `5,000+ Aircraft Worldwide`
  8. `24/7 Charter Specialists`
- Descriptions (≤90 chars):
  1. `Charter any aircraft on demand. Get a fast, no-obligation quote in minutes.`
  2. `New York based brokers. Light jets to heavy. Transparent, all-in pricing.`
  3. `Fly on your schedule. Skip the lines. Speak to a charter expert 24/7.`
  4. `Request your private jet quote now — tailored options sent within the hour.`

**RSA #2 (High-intent → hub, alt angle):**
- Headlines:
  1. `Rent A Private Jet`
  2. `Private Jet, Your Schedule`
  3. `Get A Quote In Minutes`
  4. `No-Obligation Jet Quotes`
  5. `Heavy, Mid & Light Jets`
  6. `Trusted NY Jet Brokers`
  7. `All-In, Transparent Pricing`
  8. `Fly Private — Quote Now`
- Descriptions:
  1. `On-demand charter across the US and worldwide. Tailored options, fast reply.`
  2. `From Teterboro to anywhere. Light jets to ultra-long-range. Quote in minutes.`
  3. `Dedicated charter advisor on every trip. Available day and night.`
  4. `Tell us your route and dates — we'll send curated aircraft options today.`

---

### Ad Group B — CITY (example: New York / NYC)

**Landing page:** `https://privatejetone.vip/private-jet-charter/new-york` (replicate this ad group per city, each pointed at its matching `/private-jet-charter/<city>` page).

**Keywords:**
```
[private jet charter new york]
[private jet charter nyc]
[private jet rental nyc]
"private jet charter new york"
"private jet charter nyc"
"charter a private jet new york"
"private jet rental new york"
"private jet hire nyc"
"private jet from teterboro"
"private jet manhattan"
"nyc private jet charter service"
"private jet charter from new york"
```

**Negatives:** inherit the campaign list above; additionally add city-noise negatives like `-tour -helicopter tour -sightseeing` if irrelevant.

**RSA #1 (City → NYC page):**
- Headlines:
  1. `Private Jet Charter NYC`
  2. `Fly Private From New York`
  3. `Charter From Teterboro`
  4. `NYC Jet Quote In Minutes`
  5. `Manhattan To Anywhere`
  6. `On-Demand Jets From NY`
  7. `24/7 NYC Charter Desk`
  8. `Book A Jet From New York`
- Descriptions:
  1. `Depart Teterboro, White Plains or JFK. Fast, no-obligation NYC jet quotes.`
  2. `New York's on-demand charter brokers. Light to heavy jets, your schedule.`
  3. `Skip the airport lines. Wheels-up from NY in hours. Quote now.`
  4. `Tell us your route and dates — curated NYC departures sent within the hour.`

**RSA #2 (City → NYC page, alt):**
- Headlines:
  1. `Private Jet Rental NYC`
  2. `New York Charter Experts`
  3. `Teterboro Departures`
  4. `Get Your NYC Jet Quote`
  5. `Fly From NY On Demand`
  6. `Local NYC Jet Brokers`
  7. `Hamptons & NYC Charter`
  8. `Quote A Jet From NY Now`
- Descriptions:
  1. `Based at 420 Lexington Ave. Real NYC charter specialists, available 24/7.`
  2. `Empty legs and on-demand lift from the New York metro. Transparent pricing.`
  3. `From a quick Hamptons hop to transcon — we source the right aircraft, fast.`
  4. `Request a New York private jet quote — tailored options, no obligation.`

---

### Ad Group C — COST

**Landing page:** `https://privatejetone.vip/guides/private-jet-charter-cost` (your cost buyer guide; fall back to hub if URL differs).

**Keywords:**
```
[private jet charter cost]
[how much to charter a private jet]
[private jet charter price]
"private jet charter cost"
"private jet charter price"
"cost to charter a private jet"
"private jet hire cost"
"private jet rental cost"
"private jet charter rates"
"private jet hourly rate"
"how much is a private jet charter"
"private jet cost per hour"
```

> Note: "cost" searchers are earlier-funnel. Keep bids moderate, send them to a transparent cost guide that ends in a quote CTA, and watch cost-per-quote closely.

**Negatives:** campaign list **plus** `-to buy -ownership -own a -fractional cost -jet card price` (those are purchase-intent, not charter).

**RSA #1 (Cost → guide):**
- Headlines:
  1. `Private Jet Charter Cost`
  2. `What Does It Really Cost?`
  3. `Jet Charter Price Guide`
  4. `Hourly Rates Explained`
  5. `Get An Exact Jet Quote`
  6. `Transparent Charter Pricing`
  7. `Light To Heavy Jet Rates`
  8. `No Hidden Fees — Quote Now`
- Descriptions:
  1. `See real per-hour charter rates by aircraft class. Then get an exact quote.`
  2. `Understand what drives charter pricing — and how to fly for less. Free guide.`
  3. `All-in pricing, no surprise fees. Request a tailored quote in minutes.`
  4. `From light jets to ultra-long-range — see indicative costs and book.`

**RSA #2 (Cost → guide, alt):**
- Headlines:
  1. `How Much To Charter A Jet`
  2. `Private Jet Price Breakdown`
  3. `Charter Rates By Aircraft`
  4. `Empty Legs Cut The Cost`
  5. `Quote Your Exact Trip`
  6. `Honest Jet Pricing`
  7. `Per-Hour Charter Pricing`
  8. `See Rates, Then Get Quote`
- Descriptions:
  1. `Compare light, mid, super-mid and heavy jet rates in one clear guide.`
  2. `Ask about empty-leg deals — one-way pricing on repositioning flights.`
  3. `We quote the all-in number, not a teaser rate. Request yours today.`
  4. `Plug in your route and dates for an exact charter price within the hour.`

---

### 3.2 Ad extensions (assets) — add to every campaign

**Sitelinks (4–6):**
- `Get A Quote` → quote form
- `City Charters` → `/private-jet-charter/`
- `Popular Routes` → `/routes/`
- `Empty Leg Deals` → empty-leg page
- `Our Aircraft` → `/aircraft/`
- `Charter Cost Guide` → cost guide

**Callouts (6–8):** `24/7 Availability` · `No-Obligation Quotes` · `5,000+ Aircraft` · `Transparent Pricing` · `NY Based Brokers` · `Light To Heavy Jets` · `Empty Leg Deals` · `Dedicated Advisor`

**Call extension:** `+1 917 750 8340` (enable **call reporting** so phone calls count as conversions; schedule to your staffed hours, or 24/7 if you take after-hours calls).

**Structured snippets:** Header "Services" → Jet Charter, Empty Legs, Group Charter, Jet Cards. Header "Types" → Light Jets, Midsize, Super-Midsize, Heavy, Ultra-Long-Range.

**Lead form / call-to-action extension** (optional): a Google lead-form asset can capture quote requests directly in the SERP.

### 3.3 Budget & bidding

- **Starting daily budget:** begin at **$75–$150/day total** across Brand + High-intent + 2–3 City ad groups, then scale winners. Brand can be small ($10–$20/day) and cheap; reserve the bulk for High-intent and top Cities.
- **Bidding:** start on **Manual CPC (with enhanced) or Maximize Clicks with a CPC ceiling** for the first ~15–30 conversions so you don't overpay before the algorithm has data. Set a max CPC cap (e.g. $15–$25) given the $8–$30+ CPC reality.
- **Then switch to Smart Bidding:** once conversion tracking (Section 4) has logged **~15–30 quote conversions**, move to **Maximize Conversions**, and once you can value a lead, **tROAS** or **Target CPA** (set tCPA near your acceptable cost-per-quote, e.g. $80–$150).
- **Geo-targeting:** target by **presence** (not "presence or interest") to avoid overseas clicks. Layer the US + key metros; bid up NYC.
- **Schedule:** all-day is fine if you staff a 24/7 desk; otherwise dayparting toward your response hours improves answer-rate on calls.

---

## 4. CONVERSION TRACKING (GA4 + Google Ads)

Without this you're flying blind — you can't optimize bids or know your cost-per-quote. The form already POSTs to `/api/public/lead` and shows a success message, and **UTM params (`utm_source` / `utm_medium` / `utm_campaign`) already flow into the lead**, so attribution data is captured server-side. We now mirror it client-side for Ads/GA4.

### 4.1 Add the global tags (recommended: one shared include)

Add **both** the GA4 base tag and the Google Ads tag once, in a **global include** (e.g. your site's base template `<head>`, a shared `Layout`/`_document` component, or — easiest — via **Google Tag Manager**). Putting it in a global include means it loads on every page including the quote page and thank-you state.

```html
<!-- Google tag (gtag.js) — load once globally in <head> -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());

  gtag('config', 'G-XXXXXXXXXX');        // GA4 Measurement ID
  gtag('config', 'AW-YYYYYYYYYY');       // Google Ads Conversion ID
</script>
```

Replace `G-XXXXXXXXXX` with your **GA4 Measurement ID** (GA4 → Admin → Data Streams) and `AW-YYYYYYYYYY` with your **Google Ads conversion ID** (Ads → Goals → Conversions → New conversion action → Website).

### 4.2 Fire the conversion on successful quote submit

In the form's **success handler** (the same place that shows the "thank you / we'll be in touch" message after the POST to `/api/public/lead` resolves), fire **two** events — one for GA4, one for Google Ads:

```js
// Call this ONLY after /api/public/lead returns success
function trackQuoteSubmitted(lead) {
  // GA4 lead event (recommended event name)
  gtag('event', 'generate_lead', {
    currency: 'USD',
    value: 1.0,                         // optional placeholder lead value
    lead_source: lead?.utm_source || 'direct',
    campaign: lead?.utm_campaign || ''
  });

  // Google Ads conversion (use the label from your conversion action)
  gtag('event', 'conversion', {
    send_to: 'AW-YYYYYYYYYY/ZZZZZZZZZZZ', // Conversion ID/label from Ads
    value: 1.0,
    currency: 'USD'
  });
}
```

- **GA4 event name:** use **`generate_lead`** (a recommended GA4 event — it shows up in standard reports). In GA4 → Admin → **Events**, mark `generate_lead` as a **Key event (conversion)**.
- **Google Ads:** when you create the website conversion action, copy the **conversion label** (`ZZZ...`) into `send_to`. Then in Ads → Conversions, set this as the **Primary** conversion the bidding optimizes toward.
- **Link the accounts:** Ads → Tools → **Linked accounts → Google Analytics (GA4)** → link, then import the `generate_lead` key event into Ads as a backup conversion source.

### 4.3 Verify

- Use **Google Tag Assistant** (tagassistant.google.com) or GA4 **DebugView** to submit a test quote and confirm both `generate_lead` and `conversion` fire exactly once.
- Watch for double-firing if the success state re-renders — guard with a `hasFired` flag.
- Confirm UTM values appear in GA4 **Traffic acquisition** and match what lands in `/api/public/lead`.

---

## 5. SEO — ON-PAGE / TECH CHECKLIST + CONTENT WAVES

### 5.1 Already shipped (verify, then check off)

- [x] 28 city pages, 30 route pages, 10 aircraft pages, 8 guides, 3 hubs
- [x] `sitemap.xml`
- [x] Quote form on key pages posting to `/api/public/lead`

### 5.2 Still TODO (on-page / technical)

- [ ] **Unique title tags & meta descriptions** per page (city/route/aircraft templates must interpolate the location/aircraft so no two are identical). Target pattern: `Private Jet Charter <City> | On-Demand Quotes | Private JetOne`.
- [ ] **H1 per page** that includes the primary keyword (e.g. "Private Jet Charter from New York").
- [ ] **Image alt text** on every image (aircraft photos: "Gulfstream G650 cabin interior"; city photos: "private jet at Teterboro NYC"). Currently a common gap.
- [ ] **Internal linking:** each city page links to relevant routes from that city and to aircraft pages; each route links back to both city endpoints; hubs link to all children; guides link to relevant city/route/quote pages. Add a "Popular routes from <City>" and "Recommended aircraft" block. This is the single biggest on-page lever for getting 79 pages indexed and ranking.
- [ ] **Schema / structured data (JSON-LD):** add `Organization` + `LocalBusiness` (with the NAP) site-wide; `Service` schema on city/route pages; `FAQPage` schema on guides and any page with a Q&A block; `BreadcrumbList` on all deep pages.
- [ ] **Page speed / Core Web Vitals:** run **PageSpeed Insights** on a city, route, and the homepage. Target green LCP < 2.5s, INP < 200ms, CLS < 0.1. Likely wins: compress/lazy-load aircraft hero images, serve WebP/AVIF, preload the LCP image, defer non-critical JS, ensure Cloudflare caching/CDN is on for static assets.
- [ ] **Canonical tags** on every page (self-referencing) to prevent duplicate-content dilution between similar city/route templates.
- [ ] **Breadcrumbs** (visible + schema) for UX and SERP enhancement.
- [ ] **Mobile check:** confirm the quote form and CTAs are thumb-friendly; most affluent searchers are on mobile.
- [ ] **404 / redirect hygiene:** ensure no broken internal links among the 79 pages.

### 5.3 Next content waves (in priority order)

1. **More cities** — expand from 28 toward the top 75 US private-jet metros (Naples, Scottsdale, Nantucket, Jackson Hole, Palm Beach, Cabo, Bahamas, etc.).
2. **More routes** — fill in high-search corridors (NYC↔Miami, NYC↔LA, LA↔Vegas, NYC↔Aspen, Teterboro↔Palm Beach, NYC↔London).
3. **Event pages** (seasonal, high-intent, link-magnet): **Super Bowl** charter, **Art Basel Miami**, **F1 Las Vegas / Miami GP**, **Coachella**, **Masters (Augusta)**, **Kentucky Derby**, **Cannes**, **Davos**, **Aspen ski season**. Publish 6–10 weeks before each event.
4. **Comparison pages** — "Private JetOne vs <competitor>", "Charter vs Jet Card vs Fractional", "Empty Leg vs On-Demand", "Light Jet vs Midsize: which to charter".
5. **Cost & calculator content** — "Cost to charter NYC to Miami", an interactive estimate widget (great for links + dwell time).
6. **Empty-leg landing page** kept fresh — strong conversion and link bait.

---

## 6. OFF-PAGE / CITATIONS / LINKS

### 6.1 Core citations (NAP must match Section 0 exactly)

Create/claim listings on:
- **Google Business Profile** (Section 2), **Bing Places**, **Apple Business Connect**
- **Better Business Bureau**, **Yelp**, **Yellowpages**, **Foursquare**
- **LinkedIn Company Page**, **Crunchbase**
- **Data aggregators** that feed everyone else: **Data Axle**, **Localeze/Neustar**, **Foursquare** — or just use a service like **BrightLocal / Yext / Moz Local** to push consistent NAP everywhere at once.

### 6.2 Aviation / industry directories

- **Avinode** marketplace presence (broker tooling — likely already operational on the ops side).
- Charter/aviation directories and association listings: **NBAA** member directory (if a member), **Air Charter Association** type bodies, **PrivateFly / charter aggregator** profiles, luxury-travel directories.
- Local NYC business / luxury-concierge directories.

### 6.3 Digital-PR & backlink angles

- **Data/insight PR:** publish original data ("Most-booked NYC private jet routes of 2026," "What an empty leg actually costs") and pitch to travel/finance/lifestyle journalists — these earn editorial links.
- **Event tie-ins:** pitch the event pages (Super Bowl, F1) to local outlets covering those events ("how the 1% gets to the Super Bowl").
- **Expert commentary / HARO-style** (Connectively, Featured, Qwoted): respond to journalist queries on luxury travel, aviation, business travel — earns authoritative links.
- **Partnerships:** luxury hotels, yacht charters, concierge services, high-end real estate, event planners — reciprocal links + referral flow.
- **Guest articles** on travel and finance blogs about flying private, costs, and how charter works (link to the cost guide).

### 6.4 Simple outreach approach

1. Build a list of 30–50 targets (journalists, partner sites, directories) in a sheet with name, email, angle.
2. Personalize the first line, lead with value (data, a quote, a partnership offer), keep it 4–6 sentences, one clear ask.
3. Follow up once after 5–7 days. Track replies. Aim for 5–10 quality links/quarter — quality over volume.

---

## 7. SOCIAL / RETARGETING

Most first-time visitors won't submit on visit #1 at this price point. Retargeting recovers them cheaply.

### 7.1 Pixels (install now, even before spending)

- **Meta Pixel** + Conversions API on every page; fire a `Lead` event on quote-form success (mirror the gtag logic from 4.2).
- **LinkedIn Insight Tag** site-wide (LinkedIn's audience skews to the affluent business traveler who actually charters).
- These build retargeting audiences from day one even before you run ads.

### 7.2 Retargeting campaigns

- **Meta (Instagram/Facebook) retargeting:** target all site visitors (esp. those who viewed a city/route/aircraft page but didn't submit). Creative: aircraft interior reels, "Fly NYC → Miami in 2.5 hrs," empty-leg deals, "Still thinking about it? Get your quote." Keep frequency capped.
- **LinkedIn retargeting:** target site visitors + layer firmographics (C-suite, finance, founders). Message: time savings, productivity, discretion, group/team travel.
- **Google Display/YouTube remarketing** via the GA4 audiences for broad, cheap re-touches.

### 7.3 Organic social content angles

- Aircraft tours (cabin reels), "cost of flying private explained," empty-leg deal drops, behind-the-scenes broker desk, event travel ("getting to the F1 in Vegas"), client-experience snippets. Post empty legs in real time — they're inherently shareable and urgent.

---

## 8. 30 / 60 / 90-DAY PLAN

### KPIs to watch (review weekly in GSC + GA4 + Google Ads)
1. **Impressions** (search visibility — leading SEO indicator)
2. **Clicks**
3. **CTR** (ad CTR and organic CTR)
4. **Quote submissions** (`generate_lead` conversions) — the money metric
5. **Cost per quote** (Ads spend ÷ conversions) — keep this in your target band (e.g. < $150)

### Days 0–30 — Foundation & instant traffic
- **Week 1:** GSC verify + submit sitemap + request-index top pages (Sec 1). Stand up GA4 + Google Ads conversion tracking (Sec 4). Create Google Business Profile + start verification (Sec 2). Install Meta Pixel + LinkedIn Insight Tag (Sec 7.1).
- **Week 2:** Launch Google Ads: Brand + High-intent + top 2 city ad groups, Manual CPC, $75–$150/day, full negative list and extensions (Sec 3). Confirm conversions fire on a live test submit.
- **Week 3:** Add City ad groups for remaining top metros + 2 Route ad groups + Cost ad group. Bing Webmaster import. Begin core citations (Sec 6.1).
- **Week 4:** First optimization pass — pause zero-converting keywords, harvest search-term report into negatives, raise bids on converting terms. Fix worst Core Web Vitals issues (Sec 5.2).

### Days 31–60 — Optimize & expand
- **Week 5:** Internal-linking pass across all 79 pages + add schema (Sec 5.2). Launch Meta + LinkedIn retargeting (Sec 7.2).
- **Week 6:** Switch Ads to **Maximize Conversions** once ~15–30 conversions logged. Add competitor-conquesting + empty-leg ad groups.
- **Week 7:** Publish content wave 1 (more cities/routes) + first event page (Sec 5.3). Start digital-PR/HARO outreach (Sec 6.3).
- **Week 8:** Review GSC: which pages are indexed and getting impressions? Request-index laggards, improve thin pages, add internal links to under-performers.

### Days 61–90 — Scale what works
- **Week 9:** Scale budget on profitable city/route ad groups; consider **tCPA/tROAS** bidding. Build comparison pages (Sec 5.3 #4).
- **Week 10:** Content wave 2 (more routes + 2 more event pages). Collect first GBP reviews.
- **Week 11:** Backlink push — pitch original-data PR piece; secure 3–5 partner/directory links.
- **Week 12:** Full review against KPIs. Double down on the channel/ad groups/pages with the best cost-per-quote; cut the rest. Plan next quarter's content + spend.

---

## 9. HONEST EXPECTATIONS

- **Paid search = same-day.** The day Ads goes live with tracking, you can get clicks and quote submissions. This is your near-term volume engine. Expect to **pay for it** — at $8–$30+ CPC and realistic conversion rates, early **cost-per-quote can be $80–$250+** until you optimize. Budget accordingly; this is normal for charter.
- **SEO = a quarter to bite.** Brand-name and long-tail terms can rank in **2–4 weeks**; competitive head terms ("private jet charter," "private jet charter <major city>") typically take **8–16 weeks** to show meaningful traction, and longer to reach page-1 against established brokers. The 79 pages + internal links + links from Section 6 compound over months. **Don't judge SEO before ~90 days.**
- **GBP / local** can show within days of verification and is high-ROI for brand and "near me" searches.
- **Reaching very high daily quote volume is NOT an SEO-alone outcome.** Hitting big, sustained numbers requires: **(1) continuous paid spend** across Search + retargeting + social, **(2) a repeat/empty-leg engine** (re-marketing to past requesters and pushing one-way deals), and **(3) partnerships/referrals** (concierge, hotels, events, affiliates). SEO lowers your blended cost-per-quote over time, but the volume floor is set by paid + repeat + partnerships. Plan spend and ops staffing for that reality.

---

### One-line summary
Index the pages today (GSC + sitemap), turn on conversion tracking, launch a tightly-negated Google Ads account for same-day quotes, and let SEO + GBP + retargeting compound over the next 90 days.
