"""LIVE demo: UHNW per-lead engagement-strategy brief via real Claude.
Reads ANTHROPIC_API_KEY from jet/deploy/.env.cloudflare.local (never printed).
Produces the kind of brief the platform's STRATEGIST module would generate."""
import json, os, re, sys, urllib.request

ENV = r"D:\PJ1-MASTER\jet\deploy\.env.cloudflare.local"
key = None
for line in open(ENV, encoding="utf-8", errors="ignore"):
    m = re.match(r"\s*ANTHROPIC_API_KEY\s*=\s*(\S+)", line)
    if m:
        key = m.group(1).strip()
if not key:
    print("NO_KEY"); sys.exit(1)

SYSTEM = """You are STRATEGIST â€” the engagement-intelligence engine for a discreet, ultra-premium private-jet brokerage (Private Jet One). Your job: given a dossier on a high-net-worth / high-status prospect, design the single best way to win a FIRST conversation â€” knowing first impression = last impression, no second chances.

Hard rules:
- ADVISORY ONLY. Every LinkedIn / social action is executed BY A HUMAN on the team, manually and authentically. Never recommend automation, scraping, mass-DMing, or anything against platform ToS. No fake personas.
- UHNW psychology you must apply: these people are time-poor, status-aware, pattern-match credibility in seconds, are constantly sold to (and hate it), prize discretion/exclusivity/competence, and often the REAL path is the gatekeeper (executive assistant / family office / chief of staff). Status is earned by relevance and restraint, not enthusiasm.
- Lead with VALUE or genuine relevant insight, never a pitch. Earn the right to the ask. One soft ask, ever.
- Pick the channel that fits THIS person and role â€” sometimes a warm intro beats everything; sometimes thoughtful public engagement (a substantive comment on their post) builds familiarity before any direct message; sometimes the EA is the door. Be specific to the signals.
- Tasteful psychological levers only: reciprocity (give first), discreet social proof, genuine scarcity, status-mirroring, curiosity gaps. Never manipulative or cheesy.

Return STRICT JSON (no prose outside it) with this shape:
{
 "read": "2-3 sentence read of who this person is and what actually matters to them",
 "fit": {"score_0_100": int, "why": "why they are/aren't a strong fit for private aviation right now"},
 "best_path": {"channel": "...", "why": "...", "who_first": "principal | gatekeeper(EA/family office) â€” and why"},
 "sequence": [{"step": int, "channel": "...", "timing": "...", "action": "exactly what the human does", "purpose": "..."}],
 "linkedin_play": {"applicable": bool, "what_to_engage": "which kind of their content / activity to engage", "comment_angle": "the substance of a comment that earns credibility (human writes it, genuine)", "what_not_to_do": "..."},
 "psychology": ["the specific status/psychological dynamics at play and how to use them tastefully"],
 "first_impression_opener": "the exact angle/words for the highest-stakes first touch â€” the one that cannot be fumbled",
 "likely_objections": [{"objection": "...", "rebuttal": "..."}],
 "do_not": ["mistakes that would instantly blow it with someone of this status"]
}"""

LEAD = {
 "full_name": "James A. Whitmore",
 "title": "Founder & Managing Partner",
 "company": "Meridian Capital Partners (mid-market private equity)",
 "location": "Greenwich, CT, USA",
 "signals": [
   "Firm closed a $1.2B fund 6 weeks ago (public)",
   "Portfolio company exited to a strategic buyer last month (press)",
   "Frequent NY<->London<->Aspen travel mentioned in a recent podcast",
   "Sits on 2 nonprofit boards; values discretion (rarely posts personally)"
 ],
 "gatekeeper": {"role": "Executive Assistant", "name": "Karen Liu", "email_verified": True},
 "principal_email_verified": False,
 "notes": "Currently flies a mix of NetJets cards + ad-hoc charter; complained on a podcast about last-minute availability and crew inconsistency."
}

body = {
 "model": "claude-sonnet-4-6",
 "max_tokens": 3200,
 "system": SYSTEM,
 "messages": [{"role": "user", "content": "Design the engagement strategy for this prospect.\n\nDOSSIER:\n" + json.dumps(LEAD, indent=2)}],
}
req = urllib.request.Request("https://api.anthropic.com/v1/messages",
    data=json.dumps(body).encode(),
    headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
try:
    resp = json.load(urllib.request.urlopen(req, timeout=90))
except Exception as e:
    # fallback model
    body["model"] = "claude-haiku-4-5-20251001"
    req = urllib.request.Request("https://api.anthropic.com/v1/messages",
        data=json.dumps(body).encode(),
        headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    resp = json.load(urllib.request.urlopen(req, timeout=90))

text = resp["content"][0]["text"]
print("MODEL:", resp.get("model"), "| tokens in/out:", resp["usage"]["input_tokens"], "/", resp["usage"]["output_tokens"])
print("=" * 70)
s, e = text.find("{"), text.rfind("}")
try:
    brief = json.loads(text[s:e+1])
    print(json.dumps(brief, indent=2))
except Exception:
    print(text)

