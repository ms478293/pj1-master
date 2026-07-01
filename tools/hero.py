"""Capture the hero fly-through at fine scroll increments."""
import threading, http.server, functools, socketserver, os
from playwright.sync_api import sync_playwright
L = r"D:\PJ1-MASTER\landers\private-jetone"; SHOTS = r"D:\PJ1-MASTER\previews"; PORT = 8824
os.makedirs(SHOTS, exist_ok=True)
h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=L)
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(("127.0.0.1", PORT), h)
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(f"http://127.0.0.1:{PORT}/", wait_until="load")
    try: pg.wait_for_function("getComputedStyle(document.getElementById('preloader')).display==='none'", timeout=9000)
    except Exception: pass
    pg.wait_for_timeout(1200)
    # body horizontal overflow check
    ov = pg.evaluate("({sw:document.documentElement.scrollWidth, cw:document.documentElement.clientWidth})")
    print("overflowX:", ov, "->", "OVERFLOW" if ov["sw"] > ov["cw"]+2 else "ok")
    H = pg.evaluate("document.body.scrollHeight")
    for i, px in enumerate([0, 350, 700, 1050, 1400, 1750]):
        pg.evaluate(f"window.scrollTo(0,{px})")
        pg.wait_for_timeout(900)
        pg.screenshot(path=f"{SHOTS}\\H{i}.png")
    b.close()
srv.shutdown()
print("done")
