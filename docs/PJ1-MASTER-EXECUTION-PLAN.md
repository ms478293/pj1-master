# PJ1 — MASTER EXECUTION PLAN (Handoff Brief for the Build AI)

> **Paste this entire document into the build AI (Claude Code).** It is your single source of truth. Another architect ("the boss") reviews your output after each layer. Build **layer by layer, in order**. Keep the app runnable at every step. Never break THE WALL or the audit trail.

---

## 0. WHO YOU ARE & HOW TO OPERATE

You are a senior staff engineer taking over an **existing** project and fusing **three disconnected pieces** into one living, production-grade machine:

1. **The software** — repo: `https://github.com/ms478293/jet` — a Phase-1 "PJ1 OS" skeleton for an asset-light private jet brokerage. The bones are good (8.5/10): THE WALL, audit trail, repository abstraction, LLM gateway, state machine, 25+ data models, PRISM pricing, adapter pattern, JWT/RBAC, a HERMES pipeline, a React ops dashboard + embeddable widget. **But every real integration is a `NotImplementedError` stub, agent logic is shallow, and nothing is connected to a website.**
2. **The website** — local folder: `C:\Users\tjfal\Downloads\jesko-previews\private-jetone` — a **stunning static luxury landing page** (Tailwind v4, GT-America font, scroll animations, brand "Private JetOne"). Integration-readiness: **2/10** — zero forms, zero API calls, no chat, empty `section3`, the "book the flight" button links nowhere.
3. **The agents** — currently only conceptual (the Hunter for outbound, the concierge, omnipresence). They must become real services.

**Rules of engagement:**
- Work **one layer at a time, in the order below.** After each layer: run `pytest`, run the demo script, run the WALL test, and report what passes before moving on. Commit per layer.
- **Never** let operator identity reach a client surface (THE WALL). **Never** mutate the audit trail.
- Use **mock adapters** to keep everything runnable; wire **real** adapters where credentials exist; leave clean `Real` stubs elsewhere (env-switchable, no code change to flip).
- Ask the boss ONLY if blocked by a money/compliance decision. Otherwise decide, document (ADR), proceed.
- **Hybrid AI brain:** Claude + OpenAI for hard reasoning & client-facing concierge; open-weight (Hermes/Llama) for cheap high-volume. All via the existing LLM gateway.

---

## 1. THE TARGET (what "done" looks like)

```
WEBSITE (luxury front)  →  PJ1 OS API (the engine)  →  AGENTS (hunter + concierge + omnipresence)  →  OPERATORS
   instant quote widget       <60s quote, book, pay,        SCOUT/ENVOY hunt HNW,                     (hidden behind
   + concierge chat           compliance, fulfil, retain     JUNO/VEGA concierge,                      THE WALL)
   + lead capture                                            ATLAS/ORACLE omnipresence
```
One funnel. The website converts, the OS runs the deal, the agents fill the funnel and service it, the client never sees the operator.

---

## 2. WHAT TO KEEP vs. BUILD (don't rebuild the good parts)

**KEEP (verified solid — extend, don't replace):** THE WALL (3-layer + CI test), append-only audit trail, `db/repository.py` abstraction, `core/llm_gateway.py`, `domain/state_machine.py`, the 25+ Pydantic models, PRISM pricing, the Mock+Real adapter pattern, JWT/RBAC, the HERMES pipeline skeleton, the React dashboard + `Widget.jsx`.

**BUILD/FIX (the gaps):** real adapters, agent depth, multi-leg, human-in-the-loop resume, website↔API fusion, the concierge chat, the Hunter, omnipresence, test coverage, `.env.example` + `docker-compose.yml`, observability.

---

## 3. THE BUILD PLAN — LAYER BY LAYER

### LAYER 0 — Foundation hardening (make it real & runnable) ⏱️ do first
**Goal:** anyone can boot it, tests are honest, the WALL can't be bypassed.
1. Add **`.env.example`** documenting EVERY variable (adapter modes, LLM providers/models, Mongo URI, pricing rules: FET 7.5%, fuel surcharge %, segment fees, margin %, payment HITL threshold, JWT secret).
2. Add **`docker-compose.yml`** booting backend + frontend + **MongoDB as a single-node replica set** (REQUIRED so payment/payout/audit transactions work — see ADR-0001).
3. **Fix the WALL false-negative properly:** `assert_wall_clean` must catch nested/dynamic keys via regex (`margin`, `*_margin`, `*_cost`, `operator*`, `tail*`, `_supply_result_id`), not just literal keys. Add a test that scans the **rendered widget JSON/DOM** for the string "MARGIN".
4. **Seal the audit trail:** make `Repository.delete()` private or add a sealed `AuditRepository` that forbids update/delete at the type level (don't rely on grep-guard alone).
5. Add Mongo indexes: `audit_events(actor_id, created_at)`, `(entity_type, created_at)`, `(action, created_at)`.
6. Write `README` (run/test/deploy) + `TEST.md` (how tests run, fixtures, mock data lifecycle).
**Acceptance:** `docker-compose up` boots everything; `pytest` green; demo script passes; the WALL test catches margin in a nested dict AND in rendered widget output.

### LAYER 1 — Quote-engine depth (the <60s wedge)
**Goal:** the instant quote is real, multi-leg, abuse-proof, and never stalls.
1. **Multi-leg:** make `hermes.run_quote_pipeline()` iterate ALL `trip.legs` (today it uses `legs[0]`), source per leg, aggregate + price the full itinerary, store a segment-by-segment breakdown.
2. **Real aviation data (open-source, zero cost):** wire **OurAirports** (public domain) + **airportsdata** (MIT) for airport/runway/coords, **FAA Releasable Registry** for US tail data. Use **geopy** great-circle distance × **1.05–1.08 routing factor** in PRISM for distance-based pricing.
3. **Empty-leg hold/expiry:** add an `EmptyLegHold` table (booking_id, empty_leg_id, expires_at, 30-min TTL) so two clients can't book the same leg; background job cleans expired holds.
4. **Rate-limit** the public `/api/public/quote` endpoint (e.g. 5/min/IP) or require email+activation — prevent bots burning supply/LLM calls.
5. **Dynamic LLM fallback:** if the concierge model times out, fall back to the cheap model; log the fallback in audit.
6. **PRISM unit tests** (parametrized): margin, FET, fuel surcharge, segment fees, tiering, empty-leg discount.
**Acceptance:** a 3-leg quote returns in <60s with per-leg breakdown; empty legs can't double-book; quote endpoint rate-limited; PRISM fully unit-tested; WALL still clean.

### LAYER 2 — Real supply (the "better than Avinode" graph)
**Goal:** PJ1 sees more inventory than Avinode-only brokers.
1. **Avinode Real adapter** — HTTP client + `AVINODE_API_KEY`, POST marketplace search (airports, pax, cabin), map results to `SupplyResult`. (Primary supply — requires the user's Avinode credentials.)
2. **OperatorDirect adapter** — ingest CJ1's direct operators from CSV/Google Sheet; filter by route/capacity; apply preferred pricing.
3. **EmptyLeg adapter** — real feed/polling where available.
4. **Aggregation layer (SOURCER):** dedupe across sources; **ORACLE** price-benchmark to flag the cheapest; mark **instant-confirm** inventory.
**Acceptance:** real/sandbox Avinode returns offers; aggregation dedupes + ranks; instant-confirm flagged; WALL clean (operator identity stays back-stage).

### LAYER 3 — Trust & money (compliance, contracts, payments)
**Goal:** legitimate, auditable booking → contract → payment, with human gates.
1. **GUARDIAN/SENTINEL:** wire **OpenSanctions + yente** (KYC/OFAC/PEP) and **ARGUS Cheq / Wyvern PASS** (operator safety) real adapters; **block on hit**; auto-attach **14 CFR Part 295** broker disclosure to every quote/contract.
2. **Human-in-the-loop RESUME (critical gap):** when ops approves a flagged check via `/api/ops/compliance/{id}/decision`, call a new `hermes.resume_book_pipeline(booking_id)` that continues from KEYSTONE onward. Add async ops notification (email) when a check needs review. Today bookings orphan in limbo.
3. **KEYSTONE:** **Documenso** (open, AGPL — keep out of core) or DocuSign real adapter; html→PDF; verify webhook signatures.
4. **LEDGER:** **Stripe** real adapter (test mode first); refunds; payment webhooks; optional installments; enforce Mongo **replica-set transactions** on payment+payout+booking writes.
**Acceptance:** booking blocks on a sanctions hit and **resumes** after ops approval; Part 295 disclosure attached; contract e-signed; payment captured (test); every step audited.

### LAYER 4 — Post-booking ops & retention (the daily operation behind the wall)
1. **DISPATCH:** FBO geo-lookup (default FBO from airport via a Partner/FBO table); itinerary issuance.
2. **NIMBUS:** real flight tracking via **adsb.lol** (primary) + **airplanes.live** (secondary) — **NOT OpenSky's API** (non-commercial). Resolve hex→tail via tar1090-db. IRROPS: detect delays/diversions → alert client + ops → trigger rebooking. **Flag LADD/PIA-obscured tails — do NOT attempt to unmask them.**
3. **ECHO:** empty-leg → client-route matching; **idle/bounced re-engagement** background jobs (nurture / retarget after N days); post-flight survey → operator rating feedback loop.
**Acceptance:** a booked flight tracks live; a simulated disruption fires a rebooking alert; re-engagement jobs run; post-flight survey recorded.

### LAYER 5 — WEBSITE ↔ SOFTWARE FUSION (the piece that's missing entirely)
**Goal:** the gorgeous site becomes a converting front-end wired to the OS. Work in `C:\Users\tjfal\Downloads\jesko-previews\private-jetone`.
1. **Instant-quote widget:** fill the empty `section3` with a quote builder (Departure → Destination → Date → Pax → Get Quote) that **POSTs to `/api/public/quote`** and renders the good/better/best options live (<60s). Reuse the React `Widget.jsx` from the repo (mount it) or build a vanilla equivalent against the same API.
2. **Lead capture:** inline/modal form (name, email, phone, consent) → **POST `/api/leads`** (RADAR). Success toast + error handling.
3. **Concierge chat:** fixed bottom-right chat widget → **`/api/chat`** (JUNO) with unread badge and human-handoff.
4. **Plumbing:** wire nav anchors; add **SEO meta + Open Graph + schema.org + `llms.txt`** (feeds Layer 8); add GA4/analytics with a `trackEvent()` wrapper; implement **mobile responsiveness**; basic **accessibility** (alt text, aria, headings); remove personal artifacts (`hani.png`, `me.png`); move API base URL + contact info to a `config.js`.
**Acceptance:** a visitor gets a **live quote** and can **chat with the concierge** on the site; a lead lands in the CRM; the site is mobile + SEO-ready; WALL clean end-to-end (the public quote shows no operator/margin).

### LAYER 6 — The concierge (web chat + omnichannel)
1. **JUNO (chat) + VEGA (voice):** real hybrid-LLM concierge that can answer, quote, book, and hand off to a human. Memory via **mem0 + Qdrant** (or pgvector).
2. **Omnichannel:** **WhatsApp via the OFFICIAL Business/Cloud API** (NOT unofficial libs — number-ban risk) and **Telegram** (official Bot API). Same concierge brain across web + WhatsApp + Telegram.
**Acceptance:** concierge holds a real conversation, produces a quote, and hands off; works on web chat + WhatsApp + Telegram.

### LAYER 7 — THE HUNTER (outbound HNW acquisition)
**Goal:** research a specific rich person (and their gatekeeper), reach out, build interest, hand a warm lead to CLOSER.
1. **SCOUT (research):** build a dossier pipeline using **theHarvester + BBOT + Maigret + Holehe** (public-source OSINT) and **Crawl4AI / browser-use** for reading public pages; enrich + verify emails with **AfterShip email-verifier** (or Reacher). Target HNW **AND their Executive Assistants / family offices** (the real buyers). Add **trigger signals** (funding rounds, IPOs, exec moves, events like Davos/F1/Super Bowl).
2. **ENVOY (outreach):** personalized, perfectly-timed, multi-channel sequences via **EspoCRM/Mautic + Postal** (self-hosted sending, SPF/DKIM/DMARC, IP warm-up). Hand warm replies to **CLOSER**.
3. **HARD GUARDRAILS (do not violate):**
   - ❌ **No LinkedIn scraping/automation** (ToS ban + CFAA). Use **Sales Navigator's sanctioned exports** only.
   - ✅ **Cold-email law:** one suppression list honored across all tools; store consent/provenance per contact; physical address + one-click opt-out in every message; geo-gate sends (CAN-SPAM / GDPR / CASL).
   - ✅ Precision over volume: low-volume, hyper-personalized (also what keeps you unbanned).
**Acceptance:** given a target, SCOUT outputs a compliant dossier; ENVOY drafts a personalized, law-compliant sequence; replies flow into the funnel + CRM; suppression/consent enforced.

### LAYER 8 — Omnipresence (be the answer everywhere)
1. **ATLAS:** programmatic SEO route pages (every city-pair) optimized for **Google + Bing** (Bing feeds ChatGPT/Copilot); schema.org + `llms.txt` twins.
2. **ORACLE:** AI-answer visibility monitoring with **Elmo** (MIT) — track whether "Private JetOne" appears in ChatGPT/Gemini/Perplexity/Copilot/AI Overviews; brand-mention monitoring over open sources (Reddit/PRAW, Bluesky, RSS, Google Alerts). Feed gaps back to ATLAS as content/PR targets.
**Acceptance:** route pages live + indexed in Google & Bing; ORACLE produces a weekly AI-answer visibility report.

### LAYER 9 — Hardening, observability, deploy
1. **Tests:** unit tests for ALL modules (PRISM, GUARDIAN, LEDGER, DISPATCH, ECHO…); failure-path integration tests (empty supply, payment fail, KYC reject); **frontend tests** (Vitest snapshot incl. the "no MARGIN in DOM" regression).
2. **Observability:** structured logs, request tracing, metrics, per-adapter `/health/adapters` endpoints, alerts on `mode=real & health=configure_me`.
3. **Production DB:** execute the **Postgres + PostGIS + pgvector** migration from ADR-0001 (repository layer only) when ready; move VectorStore to pgvector.
4. **Deploy:** Docker images, CI/CD (tests gate merges), secrets manager, staged rollout.
**Acceptance:** CI green with real coverage; observability live; production deploy with real adapters flipped via env.

---

## 4. INTEGRATION MAP (capability → tool → layer)

| Capability | Use (open-source unless noted) | Layer | Powers |
|---|---|---|---|
| Brain | Claude + OpenAI (hard) / Hermes 4 + Qwen3 via vLLM (cheap) | all | HERMES, all agents |
| Agent memory | mem0 + Qdrant (→ pgvector prod) | 6 | JUNO/VEGA |
| Airports/geo | OurAirports + airportsdata + FAA registry + geopy | 1 | PRISM, Supply, map |
| Supply | **Avinode (commercial)** + OperatorDirect + EmptyLeg | 2 | Supply Graph |
| KYC/sanctions | OpenSanctions + yente | 3 | GUARDIAN |
| Safety | ARGUS Cheq / Wyvern PASS (commercial) | 3 | SENTINEL |
| E-sign | Documenso (AGPL—isolate) or DocuSign | 3 | KEYSTONE |
| Payments | Stripe | 3 | LEDGER |
| Flight tracking | adsb.lol + airplanes.live (NOT OpenSky API) | 4 | NIMBUS |
| Web chat / omnichannel | JUNO + official WhatsApp Business API + Telegram | 5–6 | concierge |
| Voice | Pipecat / LiveKit Agents | 6 | VEGA |
| OSINT research | theHarvester, BBOT, Maigret, Holehe + browser-use + Crawl4AI | 7 | SCOUT |
| Email verify + send | AfterShip email-verifier + EspoCRM/Mautic + Postal | 7 | ENVOY |
| SEO / AEO | Astro/Next SEO + SerpBear + Elmo | 8 | ATLAS, ORACLE |

(Full repo URLs + licenses are in `PJ1-OPENSOURCE-ARSENAL.md`.)

---

## 5. NON-NEGOTIABLES (restate to yourself every layer)
- **THE WALL** — operator identity/cost/margin never on a client surface. Enforced by the CI test (regex + DOM scan). If you can make it leak, you broke it.
- **Audit trail** — append-only, every state change, never mutated.
- **Compliance** — Part 295 disclosure on every quote/contract; KYC/sanctions before payment; GDPR/CCPA consent + export/delete.
- **Legal / ban-safety** — no LinkedIn scraping; official WhatsApp API only; cold-email law (suppression/consent/opt-out); never unmask LADD/PIA tails; keep AGPL (Documenso, Skyvern, Firecrawl, Twenty, EspoCRM, Listmonk) OUT of the closed core.
- **Hybrid AI** + **<60s quote** + **Mongo replica-set for money**.

---

## 6. HOW TO REPORT BACK (after every layer)
Post: (1) what you built, (2) `pytest` + demo + WALL results, (3) what's mocked vs real, (4) any decision you made + why, (5) what's next. Then the boss reviews and clears you for the next layer.

**Start with LAYER 0. Confirm you've read this, list the exact files you'll touch first, then build.**
