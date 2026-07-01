"""Fast lander-only capture for visual iteration. Hero + 4 scroll stops."""
import threading, http.server, functools, socketserver, json, os
from playwright.sync_api import sync_playwright
LANDER = r"D:\PJ1-MASTER\landers\private-jetone"
SHOTS = r"D:\PJ1-MASTER\previews"
PORT = 8822
os.makedirs(SHOTS, exist_ok=True)
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=LANDER)
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(("127.0.0.1", PORT), handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{PORT}/", wait_until="load")
    try:
        pg.wait_for_function("getComputedStyle(document.getElementById('preloader')).display==='none'", timeout=9000)
    except Exception:
        errs.append("preloader STUCK")
    pg.wait_for_timeout(1400)
    H = pg.evaluate("document.body.scrollHeight")
    pg.screenshot(path=f"{SHOTS}\\L1.png")
    for i, f in enumerate([0.16, 0.34, 0.5, 0.66, 0.82, 0.97]):
        pg.evaluate(f"window.scrollTo(0,{int(H*f)})")
        pg.wait_for_timeout(1300)
        pg.screenshot(path=f"{SHOTS}\\L{i+2}.png")
    b.close()
srv.shutdown()
print(json.dumps({"h": H, "errs": errs[:6]}))
