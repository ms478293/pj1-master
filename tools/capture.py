"""Capture the private-jetone lander (scrolled stops) + jeskojets.com reference.
All paths are on D: (post-move). Output -> D:\\PJ1-MASTER\\previews."""
import threading, http.server, functools, socketserver, json, sys
from playwright.sync_api import sync_playwright

LANDER = r"D:\PJ1-MASTER\landers\private-jetone"
SHOTS = r"D:\PJ1-MASTER\previews"
PORT = 8821

import os
os.makedirs(SHOTS, exist_ok=True)

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=LANDER)
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(("127.0.0.1", PORT), handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()

errors = []
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
    pg.on("console", lambda m: errors.append("console.error: " + m.text) if m.type == "error" else None)
    pg.goto(f"http://127.0.0.1:{PORT}/", wait_until="load")
    try:
        pg.wait_for_function("getComputedStyle(document.getElementById('preloader')).display==='none'", timeout=9000)
        preloader = "cleared"
    except Exception:
        preloader = "STUCK"
    pg.wait_for_timeout(1500)
    H = pg.evaluate("document.body.scrollHeight")
    pg.screenshot(path=f"{SHOTS}\\cur-1-hero.png")
    for i, f in enumerate([0.16, 0.34, 0.5, 0.66, 0.82, 0.97]):
        pg.evaluate(f"window.scrollTo(0,{int(H*f)})")
        pg.wait_for_timeout(1400)
        pg.screenshot(path=f"{SHOTS}\\cur-{i+2}-at{int(f*100)}.png")
    # reference
    pgr = b.new_page(viewport={"width": 1440, "height": 900})
    pgr.goto("https://jeskojets.com/", wait_until="load")
    pgr.wait_for_timeout(4000)
    Hr = pgr.evaluate("document.body.scrollHeight")
    pgr.screenshot(path=f"{SHOTS}\\ref-1-hero.png")
    for i, f in enumerate([0.16, 0.34, 0.5, 0.66, 0.82, 0.97]):
        pgr.evaluate(f"window.scrollTo(0,{int(Hr*f)})")
        pgr.wait_for_timeout(1600)
        pgr.screenshot(path=f"{SHOTS}\\ref-{i+2}-at{int(f*100)}.png")
    b.close()
srv.shutdown()
print(json.dumps({"preloader": preloader, "lander_scrollHeight": H, "ref_scrollHeight": Hr, "errors": errors[:8]}, indent=1))
