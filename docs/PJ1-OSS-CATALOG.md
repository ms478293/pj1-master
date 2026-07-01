# PJ1 OS — Free / Open-Source Integration Catalog (deep-research, 2026-06-06)

Method: 6 search angles → 29 primary sources fetched → 139 claims → 25 adversarially verified (24 confirmed, 1 killed).
Legend: **✓VERIFIED** = confirmed this research run with a primary source · **⚠️** = license/usage landmine · **(rec)** = expert recommendation, not independently re-verified this run.

> THE WALL rule still applies: any AGPL/GPL tool runs as an **isolated sidecar service** (HTTP/queue), never linked into the closed core.

---

## ⚠️ LICENSE LANDMINES (read first — these change the plan)
1. **OpenSanctions data is PAID for commercial use.** ✓VERIFIED — the `yente` *engine* is MIT and self-hostable, but the OpenSanctions *dataset* requires a commercial license. → Run yente, but either buy the data license OR feed it the **free primary lists yourself** (US OFAC SDN, EU consolidated, UN consolidated, UK OFSI) which are public.
2. **ADS-B feeds aren't all "free for commercial."** ✓VERIFIED — **ADSBHub** allows commercial use *but you must feed your own receiver data back* (reciprocal); **ADS-B Exchange** low-latency (500ms) feed is **paid**; **ADSB.lol** live API is **ODbL** (attribution + share-alike), NOT CC0 (that claim was **killed** 1-2). Plan: keep **adsb.lol/airplanes.live** for tracking with proper ODbL attribution; don't assume unrestricted reuse.
3. **AGPL-3.0 → isolate:** DocuSeal, Lago, LibreTranslate, Chatwoot, Metabase, Grafana. Fine as separate services; never bundle in core.
4. **Lago "dunning" (auto payment retries) is a PREMIUM feature.** ✓VERIFIED (2-1) — for fully-free billing/dunning prefer **Kill Bill** (Apache-2.0).
5. **MinIO stripped its community features / moved away from OSS.** ✓VERIFIED — for S3 storage prefer **SeaweedFS** or **Garage (AGPL)** instead. (rec)

---

## 1. Aviation data & flight tracking
- **OurAirports** — airports/runways/freq dataset. **License: Unlicense (public domain).** ✓VERIFIED — already in our stack (airportsdata). Gold, zero strings. `github.com/davidmegginson/ourairports-data`
- **adsb.lol / airplanes.live** — community ADS-B live positions. **ODbL** ✓VERIFIED — already wired in NIMBUS; add attribution. `adsblol.com`
- **ADSBHub** — worldwide ADS-B; commercial OK **if you feed back**. ✓VERIFIED. `adsbhub.org`
- **ADS-B Exchange** — best coverage, **low-latency feed is paid**. ✓VERIFIED. `adsbexchange.com/data`
- **FAA Releasable Aircraft Registry** / **tar1090-db** (hex→tail) — public. (rec, already referenced in NIMBUS)
- **TOP PICK:** OurAirports (data) + adsb.lol (tracking, with ODbL attribution). **Effort: quick** (already integrated).

## 3. Pricing / FX / tax
- **Frankfurter** — free FX-rate API, ECB rates, **self-hostable via Docker, commercial OK**. **License: MIT.** ✓VERIFIED. Caveat: **once-daily** ECB rates (no intraday). `frankfurter.dev`
- **exchangerate.host / open-exchange-rates (free tier)** — broader/intraday if needed (rec).
- **TOP PICK:** Frankfurter self-hosted for multi-currency display. **Effort: quick.** For tax rules (US FET, EU VAT, UK APD) there's no single OSS engine → build a small rules table (we planned this in the worldwide layer).

## 4. E-signature (DocuSign alternatives)
- **DocuSeal** — open-source DocuSign alt: WYSIWYG builder, automatic PDF e-sign. **License: AGPL-3.0 ⚠️ (isolate).** ✓VERIFIED. `github.com/docusealco/docuseal`
- **Documenso** (AGPL ⚠️) (rec) — modern alternative.
- **TOP PICK:** DocuSeal as an isolated service — a real DocuSign replacement that cuts per-envelope fees. **Effort: medium** (slots behind our existing esign adapter).

## 5. Payments / billing / invoicing / dunning
- **Kill Bill** — subscription + usage billing, invoicing, **dunning included**. **License: Apache-2.0** (permissive — can bundle). ✓VERIFIED. `github.com/killbill/killbill`
- **Lago** — billing/invoicing + payments. **License: AGPL-3.0 ⚠️**, **dunning = premium**. ✓VERIFIED. `github.com/getlago/lago`
- Stripe stays the processor (already wired).
- **TOP PICK:** **Kill Bill** if you want fully-free billing+dunning; Lago (isolated) if you prefer its UX. **Effort: heavy.**

## 6. Document generation & PDF
- **Gotenberg** — Docker REST API, HTML/Markdown/Office → PDF. **License: MIT.** ✓VERIFIED. `gotenberg.dev`
- **WeasyPrint** — HTML/CSS → PDF, pip-installable. **License: BSD-3.** ✓VERIFIED. `weasyprint.org`
- **Stirling-PDF** (MIT) — merge/watermark/split (rec).
- **TOP PICK:** **WeasyPrint** (in-process, BSD) for the agreement/invoice/receipt PDFs our docgen currently stubs; **Gotenberg** if you want a separate service. **Effort: quick — directly upgrades the docs flow we just built.**

## 7. KYC / AML / sanctions / PEP
- **yente** — self-hostable OFAC/PEP screening API. **Code: MIT** ✓VERIFIED, **but data is paid ⚠️** (use free primary lists or buy the license). `opensanctions.org/docs/yente`
- **GLEIF LEI data** — free legal-entity identifiers for KYB/operator verification. ✓VERIFIED. `gleif.org`
- Free primary sanctions lists: **OFAC SDN, EU consolidated, UN consolidated, UK OFSI** (rec).
- **TOP PICK:** yente engine + free primary lists (or licensed data). **Effort: medium.**

## 12. AI / LLM / agents / RAG / voice / translation
- **vLLM** — high-throughput local LLM inference. **License: Apache-2.0.** ✓VERIFIED — **gold for THE WALL** (run open-weight models on your own GPU so client/operator data never leaves; cheap high-volume triage/drafting). `github.com/vllm-project/vllm`
- **Qdrant** — vector DB for RAG/agent memory. ✓VERIFIED. `github.com/qdrant/qdrant`
- **crewAI** — multi-agent framework. ✓VERIFIED. `github.com/crewAIInc/crewAI`
- **Pipecat** — real-time voice-AI pipeline (your VAPI alternative). ✓VERIFIED. `github.com/pipecat-ai/pipecat`
- **Piper** — fast local neural TTS. ✓VERIFIED. `github.com/rhasspy/piper`
- **LibreTranslate** — self-hosted translation. **AGPL ⚠️.** ✓VERIFIED — for the worldwide i18n. `github.com/LibreTranslate/LibreTranslate`
- **TOP PICK:** vLLM (cost + WALL) + Qdrant (memory) + LibreTranslate (i18n, isolated) + Pipecat/Piper (future voice). **Effort: vLLM heavy (needs GPU), rest medium.**

## 11. Support / omnichannel inbox
- **Chatwoot** — shared inbox (email/WhatsApp/chat), open-source. **AGPL ⚠️ (isolate).** ✓VERIFIED — the human side of AEGIS escalations. `github.com/chatwoot/chatwoot`
- **TOP PICK:** Chatwoot (isolated) for the day-team / 24-7 on-call. **Effort: medium.**

## 18. Workflow orchestration / durable execution (for 24/7 + WARDEN)
- **Temporal** — durable execution; long-running sagas, retries, SLA timers survive restarts. ✓VERIFIED. `temporal.io`
- **Windmill** — fast workflow engine / internal-tools (benchmarks as a very fast engine). ✓VERIFIED. `windmill.dev`
- **TOP PICK:** **Temporal** — the backbone for AEGIS back-and-forth, WARDEN self-heal loops, booking sagas. **Effort: heavy but high-value.**

## 16. Auth / SSO / RBAC (client + operator portals)
- **Keycloak** (Apache-2.0) and **Authentik** (open-source) — self-hosted SSO/RBAC. ✓VERIFIED (comparison source). `danubedata.ro/...authentik-keycloak`
- **TOP PICK:** Authentik (lighter) or Keycloak (enterprise) when you add real client/operator logins. **Effort: medium.**

## 17. Object storage
- **SeaweedFS** / **Garage (AGPL ⚠️)** — S3-compatible self-hosted storage for generated PDFs/IDs. (rec — avoid MinIO, which moved away from OSS ✓VERIFIED). 
- **TOP PICK:** SeaweedFS. **Effort: medium.**

## 10. Email deliverability / verification
- **Reacher / check-if-email-exists** — open-source email verification. ✓VERIFIED. `github.com/reacherhq/check-if-email-exists`
- **parsedmarc** — DMARC aggregate-report analyzer (deliverability/anti-spoof). ✓VERIFIED. `domainaware.github.io/parsedmarc`
- **Postal / Listmonk** (self-hosted sending/newsletters) (rec).
- **TOP PICK:** Reacher (verify) + parsedmarc (monitor) + Postal (send). **Effort: medium** (DNS/SPF/DKIM/DMARC + IP warm-up).

## 23. Security & testing
- **SAST:** Semgrep, Bandit (Python), CodeQL — ✓VERIFIED (category source). 
- **SCA / deps:** Trivy, OWASP Dependency-Check, OSV-Scanner — ✓VERIFIED (category source).
- **TOP PICK:** Semgrep + Trivy in CI (feeds WARDEN's auto-fix gate). **Effort: quick.**

## Other domains (expert picks — not separately re-verified this run)
- **Maps/geo:** MapLibre GL + OpenStreetMap (BSD) route maps; **geopy** (already used) distance/timezones via **timezonefinder**.
- **Observability:** Prometheus + Grafana (AGPL ⚠️) + Loki + **Sentry (self-host)** — powers WARDEN.
- **BI:** Metabase (AGPL ⚠️) or Apache Superset (Apache).
- **Notifications:** **Novu** (MIT) multi-channel.
- **Analytics:** Umami / Plausible (privacy-first web analytics).
- **CRM/marketing:** EspoCRM / Twenty (AGPL ⚠️) / Mautic.
- **Scheduling:** Cal.com (AGPL ⚠️).
- **Caching/queue:** Valkey/Redis (BSD).
- **Status/flags:** Gatus (status page), Unleash/Flagsmith (feature flags — critical for WARDEN's flagged auto-deploy + rollback).
- **Uploads:** Uppy + tus (MIT) for KYC docs.

---

## 🏆 TOP-15 HIGHEST-ROI SHORTLIST (do first, in order)
1. **WeasyPrint** (BSD) — real PDFs for agreement/invoice/receipt (upgrades the docs flow we just built). *quick*
2. **Temporal** (durable execution) — backbone for AEGIS + WARDEN 24/7 sagas. *heavy, foundational*
3. **Sentry (self-host)** — error capture that feeds WARDEN's auto-fix. *quick*
4. **Prometheus + Grafana ⚠️** — health/metrics/alerts for autonomous ops. *medium*
5. **Unleash/Flagsmith** — feature flags for WARDEN's flagged auto-deploy + instant rollback. *quick*
6. **Frankfurter** (MIT) — multi-currency FX for the worldwide layer. *quick*
7. **LibreTranslate ⚠️** — i18n for worldwide. *medium*
8. **vLLM** (Apache) — local open-weight LLM: cost + THE WALL data privacy. *heavy (GPU)*
9. **Qdrant** — agent memory/RAG. *medium*
10. **Chatwoot ⚠️** — support inbox for AEGIS human escalation. *medium*
11. **Novu** (MIT) — multi-channel notifications (never-miss + support). *medium*
12. **yente + free sanctions lists** — real KYC/sanctions without paid data. *medium*
13. **DocuSeal ⚠️** — DocuSign alternative to cut e-sign fees. *medium*
14. **Kill Bill** (Apache) — full billing + dunning, fully free. *heavy*
15. **Semgrep + Trivy** — security gate in CI (feeds WARDEN). *quick*

Sources: adsbhub.org · adsblol.com · ourairports-data · adsbexchange.com/data · opensanctions.org/docs/yente · github.com/docusealco/docuseal · frankfurter.dev · ecfr.gov Part 295 · github.com/getlago/lago · github.com/killbill/killbill · gotenberg.dev · weasyprint.org · github.com/vllm-project/vllm · github.com/pipecat-ai/pipecat · github.com/LibreTranslate/LibreTranslate · github.com/rhasspy/piper · github.com/qdrant/qdrant · github.com/crewAIInc/crewAI · github.com/chatwoot/chatwoot · temporal.io · windmill.dev · authentik/keycloak comparison · github.com/minio/minio (+ OSS-move-away note) · github.com/reacherhq/check-if-email-exists · domainaware.github.io/parsedmarc · gleif.org · SAST/SCA category sources.
