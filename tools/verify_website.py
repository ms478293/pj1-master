"""Local verification of the integrated PJ1 marketing/quotation website."""
import json, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright

ROOT = r"D:\PJ1-MASTER\jet\website"
PORT = 8899
results = {"console": [], "errors": []}

Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
Handler.log_message = lambda *a, **k: None
httpd = socketserver.TCPServer(("127.0.0.1", PORT), Handler)
threading.Thread(target=httpd.serve_forever, daemon=True).start()

reqs = []
lead = {}
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page()
        page.on("request", lambda r: reqs.append(r.url))
        page.on("pageerror", lambda e: results["errors"].append(str(e)[:200]))

        page.goto("http://127.0.0.1:%d/" % PORT, wait_until="load", timeout=30000)
        page.wait_for_timeout(4000)
        results["title"] = page.title()
        results["external_leaks"] = sorted({u for u in reqs if any(
            d in u for d in ("webflow.com", "website-files.com"))})
        # new quote fields present?
        results["fields"] = {f: page.locator("#" + f).count() for f in
                             ["Name", "Email", "Phone", "Departure", "Date", "Passengers", "Arriving"]}
        # footer NYC address visible in DOM?
        results["footer_address_count"] = page.locator("text=420 Lexington Ave, New York, NY 10170").count()

        # form submit test — fill ALL required fields incl. new ones
        def on_req(r):
            if "/api/public/lead" in r.url:
                lead["url"] = r.url
                try:
                    lead["body"] = r.post_data
                except Exception:
                    lead["body"] = None
            if "webflow.com/api/v1/form" in r.url:
                lead["webflow"] = r.url
        page.on("request", on_req)
        page.evaluate(
            "() => {"
            "  var pop = document.querySelector('[pop-up=\"cta\"]');"
            "  if (pop) { pop.style.display='block'; pop.style.opacity='1'; pop.style.visibility='visible'; }"
            "  var f = document.getElementById('wf-form-Book-the-Flight');"
            "  f.querySelector('#Name').value = 'Test User';"
            "  f.querySelector('#Email').value = 'test@example.com';"
            "  f.querySelector('#Phone').value = '+15551234567';"
            "  f.querySelector('#Departure').value = 'New York (KTEB)';"
            "  f.querySelector('#Date').value = '2026-07-04';"
            "  f.querySelector('#Passengers').value = '4';"
            "  f.querySelector('#Arriving').value = 'London (EGLL)';"
            "  f.querySelector('#checkbox').checked = true;"
            "  f.requestSubmit();"
            "}"
        )
        page.wait_for_timeout(2500)
        results["form_posts_to_lead"] = lead.get("url")
        results["form_posts_to_webflow"] = lead.get("webflow")
        results["lead_body"] = lead.get("body")
        browser.close()
finally:
    httpd.shutdown()

print(json.dumps(results, indent=2))
