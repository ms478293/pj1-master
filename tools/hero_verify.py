"""Capture the header in both theme states to confirm the nav-contrast + scrim fix."""
import threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright

ROOT = r"D:\PJ1-MASTER\jet\website"
PORT = 8904
Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
Handler.log_message = lambda *a, **k: None
httpd = socketserver.TCPServer(("127.0.0.1", PORT), Handler)
threading.Thread(target=httpd.serve_forever, daemon=True).start()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", headless=True)
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        pg.goto("http://127.0.0.1:%d/" % PORT, wait_until="load", timeout=30000)
        pg.wait_for_timeout(4500)
        pg.screenshot(path=r"D:\PJ1-MASTER\previews\hero-fixed-normal.png", clip={"x": 0, "y": 0, "width": 1920, "height": 320})
        # Force the theme flip that previously made the nav dark-on-dark:
        pg.evaluate("() => { var h=document.querySelector('.header'); if(h){h.classList.add('theme_on-light'); h.classList.remove('theme_on-color');} }")
        pg.wait_for_timeout(400)
        pg.screenshot(path=r"D:\PJ1-MASTER\previews\hero-fixed-onlight.png", clip={"x": 0, "y": 0, "width": 1920, "height": 320})
        print("captured both states")
finally:
    httpd.shutdown()
