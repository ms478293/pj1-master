"""Capture nav char-roll + CTA paper-plane fly-out mid-hover."""
import threading, http.server, functools, socketserver, os
from playwright.sync_api import sync_playwright
L = r"D:\PJ1-MASTER\landers\private-jetone"; SHOTS = r"D:\PJ1-MASTER\previews"; PORT = 8825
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
    # nav char-roll: hover "about", catch mid-roll
    try:
        pg.hover("text=about", timeout=3000)
        pg.wait_for_timeout(180)
        pg.screenshot(path=f"{SHOTS}\\hover-nav.png", clip={"x":0,"y":0,"width":700,"height":120})
    except Exception as e:
        print("nav hover:", e)
    # CTA fly-out: hover the floating button, catch mid-flight
    try:
        pg.hover(".flight-cta", timeout=3000)
        pg.wait_for_timeout(200)
        bb = pg.evaluate("""() => { const c=document.querySelector('.flight-cta'); const r=c.getBoundingClientRect(); return {x:Math.round(r.x-30),y:Math.round(r.y-20),w:Math.round(r.width+60),h:Math.round(r.height+40)}; }""")
        pg.screenshot(path=f"{SHOTS}\\hover-cta.png", clip={"x":max(0,bb["x"]),"y":max(0,bb["y"]),"width":bb["w"],"height":bb["h"]})
        # icon visibility: is the plane a visible color on the pill?
        vis = pg.evaluate("""() => { const img=document.querySelector('.flight-cta__icon img'); const ic=document.querySelector('.flight-cta__icon'); return {iconBg:getComputedStyle(ic).backgroundColor, imgFilter:getComputedStyle(img).filter}; }""")
        print("cta icon:", vis)
    except Exception as e:
        print("cta hover:", e)
    b.close()
srv.shutdown()
print("done")
