import json, html, os

SRC = r"C:\Users\tjfal\AppData\Local\Temp\claude\C--Users-tjfal\9965f7e0-a5bc-4d4c-9b72-b7e2bbd48044\tasks\wuam9ob01.output"
OUT = r"D:\PJ1-MASTER\domain-website-prompts.md"

data = json.load(open(SRC, encoding="utf-8"))["result"]
prompts = data["prompts"]

CATS = {
  "Booking / get-a-jet": ["getaprivatejet.com","instantjetquote.com","instantcharterquote.com","lastminuteprivatejet.com","samedayprivatejet.com","privatejetforaday.com","privatejetcharternearme.com","onewayprivatejet.com"],
  "Pricing / cost": ["costtoflyprivate.com","howmuchtoflyprivate.com","howmuchtocharterajet.com","jetpricecalculator.com","chartercostcalculator.com","jetcostperhour.com","privatejetcostperperson.com","privatejetpricelist.com","splitjetcost.com","cheapestwaytoflyprivate.com","flyprivatecheap.com","cheapjetcharter.com","cheapprivatejetflights.com"],
  "Routes / destinations": ["privatejetnytomiami.com","privatejettoaspen.com","privatejettocabo.com","privatejettodubai.com","privatejettoibiza.com","privatejettolasvegas.com","privatejetlatovegas.com","privatejettomykonos.com","privatejettopalmbeach.com","privatejettothehamptons.com","privatejethamptons.com","privatejetlondontodubai.com","privatejetlondontonewyork.com","privatejetlondontonice.com","teterborojets.com"],
  "Deals / empty-legs": ["emptylegalerts.com","emptylegsnearme.com","deadheadflights.com","lastminutejetdeals.com","jetdealfinder.com","uberforjets.com"],
  "Comparison": ["bestprivatejetcompany.com","compareprivatejets.com","jetcardvscharter.com","privatejetvsfirstclass.com"],
  "Shared / by-the-seat": ["semiprivateflights.com","sharedjetflights.com","buyajetseat.com","jetbytheseat.com"],
}
by_domain = {p["domain"]: p for p in prompts}

def dec(s): return html.unescape(s or "").replace("\\n", "\n")

lines = []
lines.append("# Private Jet One — 50 EMD Website Build Prompts\n")
lines.append("One unique, intent-matched website per domain. Paste each `build_prompt` into your AI site builder (v0 / Lovable / Bolt / Claude) or hand it to a dev. Each is deliberately distinct (Google penalizes 50 clones), funnels to the live platform with per-domain UTM tracking, and carries the Part 295 footer.\n")
lines.append("---\n")
lines.append("## Shared spec (applies to every site)\n")
lines.append("- **Brand:** Private Jet One — discreet, ultra-premium, asset-light charter broker. Vary palette/layout per site.\n")
lines.append("- **Compliance footer (every site):** *Private Jet One is an air charter broker under 14 CFR Part 295, not a direct air carrier. All flights are operated by FAA-licensed Part 135 carriers holding operational control.*\n")
lines.append("- **Conversion:** primary CTA → `https://privatejetone.vip/widget?utm_source=<domain>&utm_medium=emd` (deal/empty-leg domains → `/empty-legs?...`). Secondary: inline lead capture (name + email + route).\n")
lines.append("- **SEO/tech:** static, fast, mobile-first, unique `<title>`+meta+OG+schema.org, 1 page.\n")
lines.append("- **Trust points:** 24/7 concierge, 174-country coverage, instant 3-option quotes, ARGUS/Wyvern-rated Part 135 operators, discretion.\n")

n = 0
for cat, domains in CATS.items():
    lines.append(f"\n---\n\n# {cat}\n")
    for d in domains:
        p = by_domain.get(d)
        if not p:
            lines.append(f"\n## {d}\n_(missing)_\n"); continue
        n += 1
        lines.append(f"\n## {n}. {d}\n")
        lines.append(f"**Search intent:** {dec(p['intent'])}\n")
        lines.append(f"**Unique angle:** {dec(p['angle'])}\n")
        lines.append("**Build prompt:**\n")
        lines.append("```text\n" + dec(p["build_prompt"]).strip() + "\n```\n")

open(OUT, "w", encoding="utf-8").write("\n".join(lines))
print("wrote", OUT, "| domains:", n, "| size:", os.path.getsize(OUT), "bytes")
