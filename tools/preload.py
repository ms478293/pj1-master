"""Capture the preloader shade-lift exit sequence (fresh context = first visit)."""
import threading, http.server, functools, socketserver, os
from playwright.sync_api import sync_playwright
L = r"D:\PJ1-MASTER\landers\private-jetone"; SHOTS = r"D:\PJ1-MASTER\previews"; PORT = 8826
os.makedirs(SHOTS, exist_ok=True)
h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=L)
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(("127.0.0.1", PORT), h)
threading.Thread(target=srv.serve_forever, daemon=True).start()
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    ctx = b.new_context(viewport={"width": 1440, "height": 900})  # fresh sessionStorage
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{PORT}/", wait_until="domcontentloaded")
    import time
    # capture frames across the hold + lift (first visit hold ~1.5s, lift ~0.95s)
    for i, ms in enumerate([400, 1200, 1900, 2150, 2400, 2900]):
        pg.wait_for_timeout(ms if i == 0 else ms - [400,1200,1900,2150,2400,2900][i-1])
        pg.screenshot(path=f"{SHOTS}\\P{i}.png")
    # confirm the chain completed: preloader gone, page interactive
    state = pg.evaluate("""() => ({
        preloaderDisplay: (document.getElementById('preloader')||{}).style ? getComputedStyle(document.getElementById('preloader')).display : 'gone',
        bodyOverflow: document.body.style.overflow,
        scrollH: document.body.scrollHeight,
    })""")
    print("state:", state, "errs:", errs[:4])
    b.close()
srv.shutdown()
