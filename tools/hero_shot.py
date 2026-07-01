"""Screenshot the top of the local PJ1 site (header + hero) for visual debugging."""
import threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright

ROOT = r"D:\PJ1-MASTER\jet\website"
PORT = 8902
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
        pg.screenshot(path=r"D:\PJ1-MASTER\previews\hero-check-top.png", clip={"x": 0, "y": 0, "width": 1920, "height": 1010})
        # nav computed styles
        info = pg.evaluate(
            "() => {"
            "  function pick(sel){var e=document.querySelector(sel); if(!e) return null; var c=getComputedStyle(e);"
            "    return {sel:sel, color:c.color, bg:c.backgroundColor, opacity:c.opacity, mixBlend:c.mixBlendMode};}"
            "  return ['.nav-bar','.nav','[class*=nav]','.menu-bar','.theme_on-color','header','.w-nav','body'].map(pick).filter(Boolean);"
            "}")
        print(__import__('json').dumps(info, indent=2))
finally:
    httpd.shutdown()
