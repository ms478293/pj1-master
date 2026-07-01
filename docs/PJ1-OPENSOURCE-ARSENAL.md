I have everything I need from the research JSON. Writing the brief directly as my final response.

# Private Jet One — Open-Source Integration Arsenal

> The founder's integration bible. Everything below is real, open-source, and self-hostable. Read sections 3–5 before you wire anything to a live customer or a real phone number.

---

## 1. Master catalog — grouped by PJ1 agent/module

### SCOUT — HNW/B2B research + dossier (OSINT)

| Tool | GitHub/URL | What it does | License | Maturity |
|---|---|---|---|---|
| theHarvester | github.com/laramies/theHarvester | Emails, names, subdomains, IPs/URLs for a domain from public sources | GPL-2.0 | Very mature (~16k★), in Kali |
| SpiderFoot | github.com/smicallef/spiderfoot | 200+ module OSINT correlation engine (graph) | MIT | Mature (~17k★); OSS edition |
| BBOT | github.com/blacklanternsecurity/bbot | Modern recursive recon (subdomains, emails, cloud, breaches) | GPL-3.0 | Mature, very active (~14k★) |
| Sherlock | github.com/sherlock-project/sherlock | Username across 400+ sites | MIT | Huge (~80k★) |
| Maigret | github.com/soxoj/maigret | Deep username dossier, 3000+ sites + metadata pivoting | MIT | Mature (~21k★) |
| Holehe | github.com/megadose/holehe | Email → accounts on 120+ sites (reset/registration flows) | GPL-3.0 | Mature (~9k★) |
| Photon | github.com/s0md3v/Photon | Fast crawler: URLs, emails, handles, secrets | GPL-3.0 | Popular (~11k★), **stale** |
| PhoneInfoga | github.com/sundowndev/phoneinfoga | Phone-number recon/footprint (optional) | GPL-3.0 | Mature (~13k★) |

### ENVOY — outreach (verification gate → CRM → drip/broadcast → sending infra)

| Tool | GitHub/URL | What it does | License | Maturity |
|---|---|---|---|---|
| Reacher / check-if-email-exists | github.com/reacherhq/check-if-email-exists | No-send SMTP email verification (Rust) | AGPL-3.0 / paid Commercial | Mature |
| AfterShip email-verifier | github.com/AfterShip/email-verifier | Go email verification lib (syntax/MX/SMTP/disposable) | MIT | Mature (~1.6k★) |
| mailscout | github.com/batuhanaky/mailscout | Generates + SMTP-verifies pattern emails | MIT | Newer/lightly maintained |
| Mautic | github.com/mautic/mautic | Full marketing automation: drip, scoring, campaigns | GPL-3.0 | Largest OSS; momentum slowed (post-Acquia 2024) |
| Twenty | github.com/twentyhq/twenty | Modern CRM/pipeline (React+GraphQL) | AGPL-3.0 | Fast-growing (~44k★, YC) |
| EspoCRM | github.com/espocrm/espocrm | Mature production CRM (leads/opps/BPM) | AGPL-3.0 | Very mature, stable |
| Listmonk | github.com/knadh/listmonk | High-volume newsletter/broadcast (Go+Postgres) | AGPL-3.0 | Mature (~21k★) |
| Postal | github.com/postalserver/postal | Self-hosted mail delivery platform (API + DKIM) | MIT | Mature (~16.6k★) |
| Mailu | github.com/Mailu/Mailu | Full Dockerized mail server (Postfix/Dovecot/Rspamd) | MIT | Mature |
| mailcow | github.com/mailcow/mailcow-dockerized | Full mail server suite (alt to Mailu) | GPL-3.0 (core) | Very mature |

### Web-operating agents (drive SCOUT / ENVOY / ATLAS actuation)

| Tool | GitHub/URL | What it does | License | Maturity |
|---|---|---|---|---|
| browser-use | github.com/browser-use/browser-use | De-facto LLM browser agent (DOM+vision) | MIT | Flagship (~78k★) |
| Stagehand | github.com/browserbase/stagehand | Browser-agent SDK: act/extract/observe/agent on Playwright | MIT | Production-focused |
| Skyvern | github.com/Skyvern-AI/skyvern | Vision-LLM + Playwright; great at forms | **AGPL-3.0** | Mature (~20k★) |
| Nanobrowser | github.com/nanobrowser/nanobrowser | Multi-agent Chrome extension (BYOK) | Apache-2.0 | Growing |
| LaVague | github.com/lavague-ai/LaVague | Large Action Model web agent | Apache-2.0 | Research-grade |
| Agent-E | github.com/EmergenceAI/Agent-E | Hierarchical agent (AutoGen/AG2) | MIT | Research-grade (~1.2k★) |
| Playwright | github.com/microsoft/playwright | Cross-browser automation engine (the substrate) | Apache-2.0 | Very mature (~82k★) |
| Puppeteer | github.com/puppeteer/puppeteer | Headless Chrome engine | Apache-2.0 | Very mature (~93k★) |
| Crawl4AI | github.com/unclecode/crawl4ai | Web → LLM-ready Markdown | Apache-2.0 | Very mature (~58k★) |
| ScrapeGraphAI | github.com/ScrapeGraphAI/Scrapegraph-ai | LLM + graph structured extraction | MIT | Mature (~23k★) |
| Firecrawl (core) | github.com/firecrawl/firecrawl | Search/scrape/crawl → clean output | **AGPL-3.0** | Mature |
| Self-Operating-Computer | github.com/OthersideAI/self-operating-computer | Full-desktop GUI agent (vision) | MIT | Established (~10k★) |
| OpenAdapt | github.com/OpenAdaptAI/OpenAdapt | Learn-from-demo GUI RPA | MIT | Active |
| open-computer-use | github.com/e2b-dev/open-computer-use | Sandboxed computer-use (E2B) | Apache-2.0 | Active |
| Steel Browser | github.com/steel-dev/steel-browser | Browser sandbox/API for agents (sessions, proxies) | Apache-2.0 | Active |

### ATLAS SEO + ORACLE (AI-answer / GEO-AEO visibility)

| Tool | GitHub/URL | What it does | License | Maturity |
|---|---|---|---|---|
| Astro SEO | github.com/jonasmerlin/astro-seo | pSEO meta/OG/canonical component | MIT | Mature (~1.3k★) |
| Nuxt SEO | github.com/harlan-zw/nuxt-seo | 7-module SEO suite + nuxt-ai-ready (llms.txt) | MIT | Very mature (~1.4k★) |
| next-seo | github.com/garmeeh/next-seo | Next.js meta + full JSON-LD components | MIT | De-facto Next.js standard |
| SEOnaut | github.com/StJudeWasHere/seonaut | Self-hosted Screaming-Frog-style crawler/audit | MIT | Production-ready (717★) |
| site-audit-seo | github.com/viasite/site-audit-seo | CLI crawler + per-page Lighthouse | MIT | Established |
| SerpBear | github.com/towfiqi/serpbear | Self-hosted Google rank tracker + GSC | MIT | Mature (~2k★) |
| aeo.js | github.com/multivmlabs/aeo.js | Build-time llms.txt + JSON-LD + markdown twins | MIT | Young but active |
| dualmark | github.com/dodopayments/dualmark | Serves markdown twin to AI agents + llms.txt | Apache-2.0 | Pre-1.0, production-tested |
| firecrawl llmstxt-generator | github.com/firecrawl/llmstxt-generator | Crawl → llms.txt / llms-full.txt | **Unstated** (verify) | Has deprecation notice |
| **Elmo** | github.com/elmohq/elmo | **AI-visibility tracker** across ChatGPT/Gemini/Perplexity/Copilot/Grok/AI Overviews + citations/competitors | MIT | Most mature in young category (124★) |
| AICMO / ai-cmo | github.com/AICMO/ai-cmo | AI share-of-voice monitor (Vue+Python) | MIT | Early (42★) |
| gego | github.com/AI2HU/gego | AI-answer monitoring CLI (Go) | **GPL-3.0** | Early (67★) |
| geo-aeo-tracker | github.com/danishashko/geo-aeo-tracker | Local-first BYOK AI-visibility dashboard | Verify | New/experimental |
| getcito | github.com/ai-search-guru/getcito-... | AIO/AEO/GEO monitoring + optimization | Verify | Early (~124★) |

### Supply Graph / NIMBUS / PRISM — aviation data

| Tool | GitHub/URL | What it does | License | Maturity |
|---|---|---|---|---|
| adsb.lol API | github.com/adsblol/api | **Free live ADS-B** by hex/reg/type/radius + ODbL history | ODbL-1.0 | Production-ready |
| airplanes.live API | github.com/airplanes-live/api | Free live ADS-B + explicit **LADD/PIA endpoints** | Free w/ attribution | Active |
| OpenSky REST API | opensky-network.org/data/api | Live state vectors | **Non-commercial only** | Mature — **prototype only** |
| opensky-api (py/java) | github.com/openskynetwork/opensky-api | Official OpenSky client | Apache-2.0 (code) | Official |
| pyopensky | github.com/open-aviation/pyopensky | OpenSky REST + historical (pandas) | MIT (code) | Active |
| readsb | github.com/wiedehopf/readsb | Self-hosted Mode S/ADS-B decoder | GPL-2.0/BSD | Industry-standard fork |
| tar1090-db | github.com/wiedehopf/tar1090-db | hex→reg/type/operator DB + map UI | GPL/permissive | Active |
| dump1090 (Windows) | github.com/gvanem/Dump1090 | Classic Mode S decoder | BSD/GPL | Mature |
| ADS-B Exchange | github.com/adsbexchange | Feeder code open; **data API is paid** | feeder open / API paid | Mature |
| OurAirports data | github.com/davidmegginson/ourairports-data | 78k+ airports + runway geometry (daily CSV) | **Public domain** | Gold standard |
| airportsdata | github.com/mborsetti/airportsdata | Offline IATA/ICAO→coords (Python) | MIT | Active (~monthly) |
| FAA Releasable Registry | faa.gov/.../releasable_aircraft_download | US N-number→owner/type (daily CSV) | US public data | Official, daily |
| OpenSky aircraftDatabase.csv | opensky-network.org/data/aircraft | hex→reg/type/operator (monthly) | mixed — verify | Maintained |
| Mictronics DB | mictronics.de/aircraft-database | Crowd hex→reg/type | community | Active |
| OpenAircraftType | github.com/atoff/OpenAircraftType | Type→cabin class normalization | open (see repo) | Smaller/WIP |
| geopy | github.com/geopy/geopy | Great-circle/geodesic distance (Python) | MIT | Ubiquitous |
| Turf.js | github.com/Turfjs/turf | greatCircle/distance/bearing (JS) | MIT | Mature |
| fly-app | github.com/VincentMomot/fly-app | Empty-leg marketplace **reference only (no data)** | open | Personal project |
| awesome-adsb | github.com/rickstaa/awesome-adsb | Index of ADS-B feeds/tools | list open | Active |
| open-source-aviation | github.com/lucianosrp/open-source-aviation | Curated aviation OSS index | list open | WIP |

### HERMES brain — open-weight LLMs + serving

| Tool | URL | What it does | License | Maturity |
|---|---|---|---|---|
| Nous Hermes 4 (14B/70B/405B/36B) | huggingface.co/NousResearch/Hermes-4-70B | Hybrid-reasoning, native tool-calling brain | Llama Community (70B/405B) / Apache-2.0 (14B/36B) | Aug 2025, production weights |
| Qwen3-235B-A22B-Instruct-2507 | huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507 | MoE tool-calling + Qwen-Agent | Apache-2.0 | Widely deployed |
| DeepSeek-V3.1 | huggingface.co/deepseek-ai/DeepSeek-V3.1 | Hybrid think/non-think, big SWE-bench jump | MIT (verify weights) | Mature (heavy GPU) |
| Kimi K2 | huggingface.co/moonshotai/Kimi-K2-Instruct | 1T MoE agentic leader | **Modified MIT** | 2025, API-practical |
| Mistral Small 3.2 / Devstral | huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506 | Efficient 24B tool-calling / agentic coding | Apache-2.0 | Mature |
| Llama 3.3-70B / GLM-4.6 | huggingface.co/meta-llama/Llama-3.3-70B-Instruct | Ecosystem-safe baselines | Llama Community / GLM license | Mature |
| vLLM | github.com/vllm-project/vllm | Production serving (PagedAttention) | Apache-2.0 | Very mature |
| SGLang | github.com/sgl-project/sglang | Best for multi-turn/tool-calling (RadixAttention) | Apache-2.0 | Mature |
| Ollama | github.com/ollama/ollama | Easiest local serving | MIT | Very mature |

### JUNO/VEGA concierge — orchestration, memory, omnichannel

| Tool | GitHub/URL | What it does | License | Maturity |
|---|---|---|---|---|
| LangGraph | github.com/langchain-ai/langgraph | Durable stateful graph orchestration | MIT | v1.0 (late 2025) |
| CrewAI | github.com/crewAIInc/crewAI | Role-based agent crews | MIT | Mature (~44k★) |
| AutoGen / AG2 | github.com/microsoft/autogen | Multi-agent conversation | MIT | Mature (fragmented) |
| Dify | github.com/langgenius/dify | Low-code visual agent/RAG platform | Modified Apache-2.0 | Very mature (~130k★) |
| OpenHands | github.com/OpenHands/OpenHands | Autonomous software agent (back-office) | MIT | Very mature (~65k★) |
| Letta | github.com/letta-ai/letta | MemGPT tiered-memory agent runtime | Apache-2.0 | Mature (~15k★) |
| mem0 | github.com/mem0ai/mem0 | Universal agent memory layer | Apache-2.0 | Very mature (~48k★) |
| Qdrant | github.com/qdrant/qdrant | Vector DB (Rust) | Apache-2.0 | Very mature |
| pgvector | github.com/pgvector/pgvector | Vector search in Postgres | PostgreSQL Lic | Very mature |
| WAHA | github.com/devlikeapro/waha | **Unofficial** WhatsApp REST gateway | Apache-2.0 (Core) | Popular (~6k★) |
| Baileys | github.com/WhiskeySockets/Baileys | **Unofficial** WhatsApp Web protocol lib | MIT | Mature |
| Evolution API | github.com/EvolutionAPI/evolution-api | **Unofficial** WhatsApp REST middleware | Apache-2.0 (verify) | Mature |
| whatsapp-web.js | github.com/pedroslopez/whatsapp-web.js | **Unofficial** WhatsApp via Puppeteer | Apache-2.0 | Mature |
| python-telegram-bot | github.com/python-telegram-bot/python-telegram-bot | Official Telegram Bot API (Python) | LGPL-3.0 | De-facto standard |
| grammY | github.com/grammyjs/grammY | Official Telegram Bot API (TS/JS) | MIT | Mature |
| Telethon | github.com/LonamiWebs/Telethon | Telegram MTProto (user+bot) — back-office only | MIT | Very mature |
| Pipecat | github.com/pipecat-ai/pipecat | Real-time voice/multimodal pipelines | BSD-2 | Mature |
| LiveKit Agents | github.com/livekit/agents | WebRTC + telephony voice agents | Apache-2.0 | Mature |

---

## 2. The "install-first" starter arsenal (ordered)

Wire these up in this order. Each step unlocks the next agent's capability.

1. **HERMES serving — vLLM + Nous Hermes 4 (70B)** → the brain every other agent calls. Add **SGLang** for the tool-heavy concierge traffic; **Ollama** for laptop dev.
2. **mem0 + Qdrant** (or pgvector if you already run Postgres) → persistent per-customer memory for JUNO/VEGA.
3. **LangGraph** → durable, stateful concierge orchestration. Pick ONE framework; this is it for production.
4. **Aviation static layer — OurAirports + airportsdata + FAA Releasable Registry** → airport/runway nodes, code→coords, US tail→owner/type. All public-domain/MIT, cacheable, zero commercial risk. Unlocks Supply Graph + PRISM.
5. **PRISM distance — geopy (`geodesic`) / Turf.js (`distance`)** with a **1.05–1.08× routing multiplier** → instant charter pricing math.
6. **NIMBUS live tracking — adsb.lol (primary) + airplanes.live (secondary)** → live tail positions + empty-leg map. Resolve hex→tail via **tar1090-db**, enrich with **OpenSky aircraftDatabase.csv**, authority via FAA registry. **Do NOT ship OpenSky's REST API.**
7. **SCOUT pipeline — theHarvester + BBOT + Maigret + Holehe**, plus **Crawl4AI** for clean research ingestion → enriched prospect records.
8. **Verification gate — AfterShip email-verifier (MIT)** (or Reacher) between SCOUT and ENVOY → never send to an unverified address. Use **mailscout** only to *generate* candidates, then verify.
9. **ENVOY CRM + sending — EspoCRM** (production-stable) **+ Postal** (delivery) **+ Mautic** (drip) / **Listmonk** (broadcast) on a port-25 VPS with SPF/DKIM/DMARC + IP warm-up.
10. **Web actuation — browser-use + Stagehand on Playwright** for novel tasks; raw Playwright/Crawl4AI for deterministic ATLAS/ORACLE monitoring (cheaper, no token cost).
11. **ATLAS SEO + ORACLE — Astro/Nuxt/next-seo + SEOnaut + SerpBear**, then **aeo.js/dualmark** for llms.txt twins, and **Elmo** as the AI-answer visibility tracker base.
12. **Omnichannel — python-telegram-bot/grammY** (official, low-risk) first; **Pipecat or LiveKit Agents** for voice. WhatsApp: see the callout — use the **official** Business/Cloud API for production.

---

## 3. ⚠️ Legal & ban-risk callout (blunt)

| Risk | What happens | SAFE alternative |
|---|---|---|
| **LinkedIn / gated-social scraping & automation** | ToS violation → permanent account bans, IP blocks, C&D; in the US, bypassing auth/access controls = **CFAA exposure**. Converts a low-risk OSINT stack into a litigation magnet. | Do **not** bolt it on — none of the OSINT tools need it. Buy LinkedIn data via **Sales Navigator's sanctioned exports/partners**. Stick to public-source OSINT. |
| **Unofficial WhatsApp APIs** (WAHA, Baileys, Evolution API, whatsapp-web.js) | Violates WhatsApp ToS → **permanent number bans**, especially on bulk/identical messages. | **Official WhatsApp Business Platform / Cloud API** for all customer-facing volume. If prototyping unofficially: burner numbers, 2–5s delays, never identical bulk. |
| **Cold email** (CAN-SPAM / GDPR / CASL) | US CAN-SPAM (accurate headers, physical address, working opt-out within 10 days); **Canada CASL** needs express/implied consent *before* sending, fines up to **CAD $10M**; EU/UK **GDPR+ePrivacy** needs a lawful basis. | Build compliance in: one **suppression list honored across all sending tools**, store consent/provenance per contact, physical address + one-click opt-out in every message, **geo-gate** sends. |
| **Web scraping anti-bot / ToS** | Automated browsing/scraping/form-submission breaks site ToS → bans, WAF/IP blocks. Stealth plugins (puppeteer-extra-plugin-stealth) are an arms race and may itself read as circumventing access controls. | Prefer **official APIs**; respect robots.txt; rate-limit; site-by-site policy review before any actuation. Use deterministic Playwright for monitoring, LLM agents only when needed. |
| **SMTP no-send verification** (Reacher, mailscout) | Aggressive port-25 probing of third-party servers can violate their AUPs and **blacklist your IP** (Spamhaus), wrecking real deliverability. | Use a **dedicated, reputation-isolated egress IP** for verification, separate from sending IPs. Expect ambiguous results vs Gmail/Outlook/catch-all. |
| **Holehe-style discovery** | Abuses password-reset/registration endpoints → site bans/rate-limits; borderline ToS. | Use sparingly; treat as low-volume enrichment only. |
| **AGPL in a hosted SaaS** (Skyvern, Firecrawl core, Twenty, EspoCRM, Listmonk, Reacher AGPL tier) | Network-copyleft → **source-disclosure obligations** to users who hit it over the network. | Keep AGPL out of the core, use the vendor's paid cloud, or get legal review. Prefer MIT/Apache equivalents (browser-use, Stagehand, Crawl4AI, ScrapeGraphAI, Postal, AfterShip verifier, Mailu). Buy Reacher's commercial license if needed. |
| **GPL-3.0 copyleft** (gego, BBOT, Mautic, Photon, Holehe, PhoneInfoga, mailcow) | Distributing modified versions triggers copyleft. | Run as standalone CLIs/services, not linked into closed PJ1 code. Replace gego with MIT Elmo/AICMO. |

> None of this is legal advice. Get counsel on CAN-SPAM/CASL/GDPR + platform ToS before operating outbound at scale across jurisdictions.

---

## 4. Aviation data reality

**What open data covers WELL (ship it):**
- **Static reference is excellent and permissive.** OurAirports (public domain — airports + runway geometry), airportsdata (MIT — instant code→coords), FAA Releasable Registry (US public — N-number→owner/type, daily). All cacheable/redistributable with no commercial risk.
- **Distance/routing is trivial.** geopy/Turf.js great-circle math — just apply a **1.05–1.08× routing factor** because straight-line nm understates real block distance, fuel, and time.
- **Free live ADS-B exists for commercial use.** adsb.lol (ODbL) + airplanes.live (free w/ attribution) are community/unfiltered → materially better private-jet coverage than FAA-sourced vendors.

**Where it's WEAK (design around it):**
- **OpenSky is a hard blocker for production.** Its REST API forbids operational/commercial use without a paid license. Prototype only — ship on adsb.lol/airplanes.live.
- **Private-jet tail blocking is systematic — by design.** FAA **LADD** (source/subscriber blocking) and **PIA** (rotating temporary ICAO addresses) deliberately hide exactly the HNW tails you care about. PIA aircraft appear as **anonymous, unresolvable hex with no registration link in EVERY dataset.** Use airplanes.live's explicit **LADD/PIA endpoints to flag** obscured tails rather than mislabel them. (Don't try to unmask them — NBAA/operator complaints + PR/legal blowback.)
- **Crowdsourced hex→tail DBs lag reality** (new/re-registered aircraft) and never resolve PIA. Layer the lookup: tar1090-db/Mictronics for speed → OpenSky CSV for enrichment → FAA registry as US authority.
- **FAA "owner" is usually an LLC/trust shell** — deliberate opacity; do not assert real-person identity from it.
- **Self-hosted readsb+RTL-SDR** gives feed independence but only ~150–250nm line-of-sight — FBO ramp awareness, not global coverage.

---

## 5. What still has NO good open-source option

| Gap | Reality | What to do instead |
|---|---|---|
| **Empty-leg supply / Avinode equivalent** | There is **no open empty-leg dataset**. The only open repo (VincentMomot/fly-app) contains zero real inventory. | License a **commercial supply API** (Avinode, Aviapages, FL3XX, Stratos). Use fly-app as a data-model reference and OurAirports + great-circle math to render/route legs once you have supply. |
| **Ahrefs-grade AI-answer (GEO/AEO) tracker** | The whole category is immature — every repo (Elmo, AICMO, gego, geo-aeo-tracker) is the same DIY pattern: schedule prompts, fire at LLM/Perplexity APIs (BYOK), parse for brand/competitor mentions + cited URLs, store a score. | Adopt **Elmo (MIT)** as base/reference, but **budget to build/maintain** your own prompt sets and citation parsing. No turnkey incumbent. |
| **Google AI Overviews / SERP ranking API** | None exists officially. Every tool scrapes via third-party SERP providers (serper.dev, SerpApi, Bright Data) — recurring cost + ToS gray area. | Centralize behind **one SERP-API adapter** shared by ATLAS rank tracking and ORACLE AI-Overview monitoring. SerpBear *requires* one of these. |
| **Packaged social listening** | No strong current OSS — X/Twitter, Reddit, Meta APIs are now paywalled/locked. | Build a lightweight ingester over still-open sources: **Reddit (PRAW), Bluesky, Mastodon, Hacker News, RSS, Google Alerts** → feed the same sentiment/keyword + storage layer as ORACLE. Evaluate **Aggie** for the pattern. Postiz/BrightBean are *publishers*, not listeners — don't conflate. |
| **Reliable cold-email deliverability** | OSS gives you the *features* (Postal/Mautic/Listmonk), not a *reputation*. Cloud providers block port 25 by default and many AUPs prohibit bulk/cold mail servers. | Reputation, not features, decides inbox placement. Run on a port-25-allowing VPS with SPF/DKIM/DMARC + reverse DNS + deliberate IP warm-up. You own deliverability/abuse/compliance. |
| **Anti-bot / CAPTCHA bypass for self-hosted agents** | Skyvern/Stagehand stealth + CAPTCHA solving live behind their **paid clouds**; self-hosted agents are more detectable; stealth lives in unsupported third-party plugins. | Throttle aggressively, prefer official APIs, use real authenticated sessions sparingly. Accept that self-hosted actuation is more exposed. |

**Two final hygiene notes for the founder:**
- **Pin everything.** The 2026-dated point releases (DeepSeek V4, Qwen 3.6/3.7, Kimi K2.6, GLM-5.1, Devstral 2) move fast and some claims are unverified — pin to a tagged HF revision + container image, re-benchmark before upgrading.
- **Sovereignty.** DeepSeek/Qwen/Kimi/GLM are China-origin open weights — self-hosting keeps data local, but run a data-governance/legal review if PJ1 ever handles EU personal or regulated data.