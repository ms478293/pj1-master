# Private Jet One — Open-Source Build Manifest

*The verified free/open-source stack that replaces the paid SaaS bill. Built for a technical founder who self-hosts.*

---

## 1. The master replacement table

| Layer | Paid tool | ✅ Open-source winner | Why it wins | License |
|-------|-----------|----------------------|-------------|---------|
| **LLM brain** | OpenAI / Anthropic API | **Hermes 4** (8B/70B/405B) + **Qwen 3** + **DeepSeek V3.1/R1** | Trained for tool-use + JSON/Pydantic schema adherence; zero per-token cost | Llama / Apache-2.0 / MIT |
| **Inference serving** | Hosted API | **vLLM** (prod) + **Ollama** (proto) | vLLM = ~16–20× Ollama throughput, up to ~44× llama.cpp under load; OpenAI-compatible API | Apache-2.0 |
| **Agent orchestration** | Assistants / agent SaaS | **Hermes Agent** + **LangGraph** + **CrewAI** | Self-improving, persistent memory; build all 26 agents free | MIT / MIT / MIT |
| **Visual automation** | Zapier | **Activepieces** (true MIT) — *not* n8n for resale | n8n is fair-code (no SaaS resale); Activepieces is fully MIT | MIT |
| **Voice concierge** | Vapi / Retell | **Pipecat** or **LiveKit Agents** | Open real-time voice pipeline, unlimited calls | BSD / Apache-2.0 |
| **Speech-to-text** | Paid STT | **faster-whisper** / **distil-whisper** | Whisper-quality, runs local, free | MIT |
| **Text-to-speech** | ElevenLabs | **Kokoro** / **XTTS** / **Piper** | Natural voices, no per-character billing | Apache / MPL / MIT |
| **CRM** | Salesforce / HubSpot | **Twenty** (modern) / **EspoCRM** | Self-host, unlimited contacts, no seat fees | AGPL / GPL |
| **Live chat / helpdesk** | Intercom / Zendesk | **Chatwoot** | Omnichannel inbox, free | MIT-ish |
| **E-signature** | DocuSign | **Documenso** | Unlimited charter contracts signed | AGPL |
| **Email campaigns** | Mailchimp | **Listmonk** | Millions of emails, near-zero cost | AGPL |
| **Scraping / crawling** | Paid scrapers | **Crawl4AI** / **Crawlee** / **Playwright** | Feed agents unlimited web/operator data | Apache / various |
| **Analytics** | Google Analytics / Mixpanel | **PostHog** / **Plausible** | Full funnel data you own | MIT / AGPL |
| **Site search** | Algolia | **Meilisearch** / **Typesense** | Instant search, self-hosted | MIT / GPL |
| **Maps (empty-leg map)** | Google Maps / Mapbox | **MapLibre GL + OpenStreetMap** | No per-load map fees | BSD / ODbL |
| **Flight tracking** | FlightAware / FR24 | **OpenSky Network** + **ADS-B Exchange** | Free flight data (⚠️ partial private-jet coverage) | open/community |
| **KYC / sanctions** | Paid screening | **OpenSanctions** + **yente** | Free OFAC/PEP/sanctions screening | open |
| **Backend** | Firebase | **Supabase + Postgres + PostGIS** | Open, geospatial routing built-in | Apache / PostgreSQL |
| **Vector DB (memory)** | Pinecone | **Qdrant** / **pgvector** | Free, fast agent memory | Apache / PostgreSQL |
| **Billing / metering** | — | **Lago** | Open usage-based invoicing | AGPL |

---

## 2. Day-1 starter stack (deploy these first)

1. **vLLM + Hermes 70B** (or 8B to start) on a GPU box — the brain.
2. **LangGraph / CrewAI** — wire RADAR → QUILL → PRISM → CLOSER (the quote-to-book chain).
3. **Supabase + Postgres + PostGIS** — data + geospatial routing.
4. **Qdrant** — agent memory.
5. **Twenty** (CRM) + **Chatwoot** (live chat) + **Documenso** (e-sign).
6. **MapLibre + OSM** — the live empty-leg map.
7. **OpenSanctions/yente** — compliance from day one.
8. **PostHog** — funnel analytics.

---

## 3. The honest trade-off — what you CANNOT make free

Open-source is free in *license*, but **"free" ≠ "no cost."** These you still pay for:

- **Telephony minutes** — the phone carrier (Twilio/SIP) bills per minute even with open voice AI.
- **Card processing** — Stripe / money movement is regulated; cannot be open-source.
- **Avinode supply data** — proprietary; no OSS replacement. We *beat* it by aggregating sources, not replacing it.
- **GPU / compute** — self-hosting Hermes/Llama needs a GPU (~$300–800/mo) instead of pay-per-token.
- **Domains, ad spend, and your engineering time.**

> The real trade: **you swap dollars for setup time.** For a technical founder, that's the right trade.

---

## 4. Where the real 100× comes from (and where it's hype)

**Real:**
- No per-seat licenses across **26 agents** (paid CRM/automation/voice seats would be brutal at this agent count).
- **No API rate limits** — autonomous agents loop thousands of times; metered APIs explode in cost, self-hosted doesn't.
- **Full data ownership + fine-tuning** on private-aviation language.
- **Composability** — swap any piece, OpenAI-compatible endpoints mean no rewrites.

**Hype to ignore:** "open-source replaces *everything* for $0." It doesn't — see §3. And frontier raw-reasoning on the hardest novel tasks still slightly favors closed models; use a paid API as a fallback for edge cases only.

---

## 5. Monthly cost: self-hosted vs paid SaaS

| | Self-hosted OSS | Equivalent paid SaaS |
|--|----------------:|---------------------:|
| **Brain (LLM)** | GPU box ~$300–600 | $2k–6k API |
| **Voice** | included in compute + carrier minutes | $1k–4k |
| **CRM/ops/chat/email/e-sign** | VPS ~$50–150 | $1.5k–4k |
| **Analytics/search/maps/DB** | VPS ~$50–150 | $500–2k |
| **Total** | **~$450–900/mo** | **~$5k–16k/mo** |

That ~$5–15k/mo gap is exactly what funds your ad spend to hit 100 bookings.

---

*Caveat: the LLM-brain layer (Hermes 4, vLLM throughput, license terms, Activepieces-vs-n8n) is verified from current research; voice/ops/web/aviation picks are best-in-class as of 2026 — confirm exact license per checkpoint before commercial deploy.*
