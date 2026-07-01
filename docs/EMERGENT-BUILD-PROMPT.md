# BUILD PROMPT FOR EMERGENT — "Private Jet One OS" (PJ1 OS)

> Paste everything below into Emergent. It is a complete spec. Build to it.

---

## 0. HOW YOU MUST BEHAVE (read first)
You are a **senior staff engineer** building a **production-grade platform**, not a demo. Hold that bar on every file.
- Build **iteratively** and keep the app runnable at every step.
- Make sensible decisions and **document them** (ADRs). Only stop to ask me if you are genuinely blocked by a missing decision that changes the data model or money/compliance flow.
- **Do NOT build a marketing website.** A separate team builds that. You build: the **backend engine**, an **internal ops dashboard**, an **embeddable quote widget**, and a **clean public API** the marketing site will consume.
- **Self-review before you call anything done**: run the tests, run the acceptance script, fix what breaks. Do not hand me broken or untested code.
- Every external service is behind an **adapter interface** with (a) a working **Mock** implementation and (b) a **Real** stub, switched by env var — so real credentials plug in later with zero refactor.

## 1. MISSION
Build **PJ1 OS** — the autonomous operating system for an **asset-light private jet charter brokerage**. It captures demand, sources aircraft from multiple supply sources, prices instantly, books, takes payment, runs compliance, coordinates the flight, and retains clients — run by **AI agents** with **human-in-the-loop** on safety, compliance, and money. (Parent company: Charter Jet One. This is its AI-native subsidiary, "Private Jet One.")

## 2. GOLDEN RULES — ENFORCE IN CODE, NOT JUST DOCS
1. **THE WALL (most important):** Clients must **NEVER** see operator identity or the internal agents. Operator data lives in **back-stage** tables and is **never** serialized into any client-facing API response, quote, document, email, or webhook. All client-facing artifacts are branded **"Private Jet One"** only. **Write an automated test that fails the build if any operator-identifying field appears in any client-facing payload.**
2. **HYBRID AI BRAIN:** All LLM calls go through ONE **LLM Gateway** that routes to: **Anthropic (Claude)** + **OpenAI** for hard reasoning and client-facing concierge, and an **OpenAI-compatible open-weight endpoint** (Hermes/Llama) for cheap high-volume tasks. Gateway handles provider routing, prompt templates, tool-calling, structured-output validation, retries, timeouts, and **per-call token/cost logging**.
3. **SPEED WEDGE:** Instant quote target **< 60 seconds**. Architect for it (async sourcing, caching, parallel adapter calls).
4. **AUDIT EVERYTHING:** Every state-changing action writes to an **immutable audit trail** (who/what/when/inputs/outputs/model/cost).

## 3. SCOPE — MVP MODULES (build all of these)
1. **RADAR** — lead capture & qualification: multi-channel intake API → normalized structured `TripRequest`.
2. **Supply Graph** — multi-source sourcing: `AvinodeAdapter` + `OperatorDirectAdapter` + `EmptyLegAdapter`, results aggregated, de-duplicated, normalized.
3. **PRISM** — pricing engine: operator cost + configurable margin rules + taxes (US 7.5% FET + segment fees) + fuel surcharge → all-in client price. Rules data-driven, not hardcoded.
4. **QUILL** — instant quote generator: good/better/best options → branded `Quote` object + shareable link + PDF.
5. **CLOSER** — follow-up & booking workflow: hold aircraft, re-quote, negotiate, convert.
6. **GUARDIAN + SENTINEL** — compliance: KYC/AML + **OFAC/PEP sanctions screening** (`KYCAdapter`, default to an OpenSanctions-style mock), **operator safety vetting** (`SafetyRatingAdapter`, ARGUS/Wyvern-style), and **14 CFR Part 295 broker-disclosure** generation.
7. **KEYSTONE** — contracts & e-signature: charter agreement + disclosure via `ESignAdapter`.
8. **LEDGER** — payments & escrow: `PaymentAdapter` (Stripe **test mode**), operator payout records, **per-trip P&L**, reconciliation.
9. **DISPATCH + NIMBUS** — post-booking ops & flight monitoring: itinerary, FBO/crew coordination records, `FlightTrackingAdapter` (OpenSky/ADS-B-style), IRROPS/delay alerts.
10. **JUNO/VEGA** — concierge: chat API (LLM-assisted) + `VoiceAdapter` stub + **human handoff**.
11. **ECHO** — CRM & retention: client profiles, preferences, **empty-leg matching**, re-engagement workflows.
12. **HERMES** — orchestrator: the agent runtime that routes a Trip through the pipeline, runs agents, and enforces human-in-the-loop gates.
13. **URSA** — analytics & **ops dashboard**: funnel, pipeline, per-trip P&L, KPIs, audit-log viewer.
14. **IRIS** — visitor identification hooks: `EnrichmentAdapter`, **consent-gated** (GDPR/CCPA).
15. **Admin/Ops Dashboard** (internal web app) + **RBAC** + audit viewer.
16. **Public API** (OpenAPI-documented) + **embeddable quote widget** for the external site.

## 4. THE VISITOR-PATH STATE MACHINE (build explicitly)
Implement a persisted state machine covering **every** lead path:
`visitor → quote_requested → quoted → hesitating(nurture) → booked → in_fulfillment → flown → post_flight → repeat`
plus branches: `abandoned`, `idle`, `bounced`. Each branch fires **re-engagement triggers** (email/SMS via adapters): quote→QUILL+CLOSER→ECHO nurture; leaves→MAGNET-style retargeting hook; idle→concierge proactive outreach; bounce→retarget/lookalike hook. Persist states, transitions, timestamps, and the triggering agent.

## 5. ARCHITECTURE & STACK (tough requirements)
- **Backend:** typed and modern — **Python 3.12 + FastAPI** *or* **Node + NestJS (TypeScript)**. No untyped JavaScript anywhere.
- **DB:** **PostgreSQL** (+ **PostGIS** for airports/geo distance) + **Redis** (queue/cache). **pgvector** for agent memory/RAG.
- **Async:** real job queue/workers (Celery/RQ or BullMQ). Agent jobs run **off the request path**.
- **LLM Gateway:** provider-agnostic service per Golden Rule #2.
- **Adapter layer:** `AvinodeAdapter`, `OperatorDirectAdapter`, `EmptyLegAdapter`, `FlightTrackingAdapter`, `PaymentAdapter`, `ESignAdapter`, `KYCAdapter`, `SafetyRatingAdapter`, `EmailAdapter`, `SMSAdapter`, `VoiceAdapter`, `EnrichmentAdapter` — each an interface + Mock + Real stub, env-switchable.
- **Auth:** JWT + **RBAC** (roles: `admin`, `ops`, `concierge`, `finance`, `readonly`).
- **API:** REST + webhooks, fully **OpenAPI** documented.
- **Frontend (dashboard + widget):** **React + TypeScript**, a component library, responsive, accessible.
- **12-factor:** all config via env; secrets via env/secret manager; never commit secrets.

## 6. DATA MODEL (implement these core entities)
`Lead`, `Contact/Client`, `TripRequest` (legs[], pax, dates, prefs), `Quote` (options[], pricing breakdown, status), `Aircraft`, **`Operator` (BACK-STAGE — never client-exposed)**, `SupplyResult`, `Booking`, `Contract`, `Payment`, `Payout`, `Itinerary`, `Flight`, `ComplianceCheck` (kyc/sanctions/safety), `AuditEvent`, `AgentTask`, `User`, `EmptyLeg`, `Interaction/Message`, `Partner`.
For **every field**, mark it **CLIENT_VISIBLE** or **BACK_STAGE_ONLY** and enforce the boundary in serialization (DTOs/serializers), not by convention.

## 7. AGENT RUNTIME (HERMES) REQUIREMENTS
- Each agent = a service with a **typed input/output contract** + a defined tool set.
- Orchestrator advances a `Trip` through the pipeline; agents run autonomously **except** at **human-in-the-loop gates**: safety vetting, KYC/sanctions, and any payment above a configurable threshold.
- Every agent decision is logged (inputs, outputs, model, latency, cost). Prefer **deterministic** code; use the LLM only where judgment is needed.

## 8. COMPLIANCE & SECURITY (non-negotiable)
- Auto-attach the **14 CFR Part 295** broker disclosure to every quote and contract.
- **KYC/AML + OFAC/PEP** screening **before** payment; **block on hit**; audit the result.
- **GDPR/CCPA:** consent records, data **export & delete** endpoints, **PII encrypted at rest**, IRIS enrichment **gated by consent**.
- The **WALL test** (Rule #1) must be part of CI.
- Immutable audit trail; RBAC enforced server-side; rate limiting; strict input validation; **OWASP Top-10** hardening; secrets never logged.

## 9. QUALITY BAR (BE TOUGH — this is how you save us review time)
- **Tests:** unit + integration + **e2e for critical flows** (quote, book, pay, compliance, the WALL, the visitor state machine). CI must pass. Meaningful coverage on domain logic — no trivial coverage padding.
- **Types end-to-end**; lint + format enforced; **zero** dead code or `TODO`-shaped holes in core flows.
- **Observability:** structured logging, request tracing, error tracking, health checks, metrics.
- **Seed data + a one-command demo script** that exercises the whole flow on mock adapters.
- **Docs:** `README` (run/test/deploy), `ARCHITECTURE.md`, OpenAPI, `ADR/` for key decisions, **`.env.example` listing every variable**.
- **Dockerized**; `docker-compose up` boots the entire system; DB **migrations** (no manual SQL); idempotent seeds.

## 10. ACCEPTANCE CRITERIA (you must DEMONSTRATE all of these)
1. End-to-end on mock adapters: submit `TripRequest` → **3 priced quotes in < 60s** → accept → **KYC + safety pass** → contract **e-signed** → payment **captured (test)** → itinerary issued → flight **tracked** → **per-trip P&L** computed → client added to retention → **empty-leg match** suggested.
2. **The WALL test passes** — no operator-identifying data in any client-facing payload/document.
3. All **visitor-path** transitions work and re-engagement triggers fire.
4. Ops dashboard shows **funnel, pipeline, per-trip P&L, and the audit log**.
5. Switching any adapter **Mock → Real** needs only an env change + credentials — **no code change**.
6. **CI is green**; `docker-compose up` runs the whole platform; the demo script passes.

## 11. DELIVERABLES
- Monorepo: `/backend`, `/dashboard`, `/widget`, `/shared`, `/infra`.
- Working app via `docker-compose`.
- Full test suite + CI config.
- Full docs (per §9).
- A written **architecture walkthrough** + **"how to plug in real integrations"** guide (Avinode, Stripe, e-sign, KYC, flight data, voice).

## 12. EXPLICITLY DO NOT
- ❌ Build the public marketing website (separate team).
- ❌ Hardcode secrets or real credentials.
- ❌ Expose operator identity to any client surface.
- ❌ Skip tests, types, migrations, or the audit trail.
- ❌ Present mock data as if it were real — clearly label all mock/sandbox data.

## 13. BUILD ORDER (ship a usable core fast, then layer)
1. Skeleton + data model + auth + **LLM Gateway** + **adapter interfaces (mocks)**.
2. **RADAR → Supply Graph (mock) → PRISM → QUILL** — the **< 60s quote** happy path + **WALL enforcement**.
3. **CLOSER → GUARDIAN/SENTINEL → KEYSTONE → LEDGER** — booking → compliance → contract → pay.
4. **DISPATCH/NIMBUS → ECHO** + ops **dashboard** + analytics.
5. **HERMES** orchestrator tying agents together + human-in-the-loop gates.
6. Hardening: tests, observability, docs, the demo script.

---

**Start now.** Confirm the stack you picked (FastAPI vs NestJS) and the build order in one short message, then build Phase 1. Keep it runnable at every phase. When you finish a phase, run the tests and the demo script and report what passes before moving on.
