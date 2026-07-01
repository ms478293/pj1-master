"""Find the hero text elements + what makes them touch/clip the viewport edges."""
import threading, functools, http.server, socketserver, json
from playwright.sync_api import sync_playwright

ROOT = r"D:\PJ1-MASTER\jet\website"
PORT = 8907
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
        out = pg.evaluate(r"""() => {
          const VW = window.innerWidth;
          function d(sel){ var e=document.querySelector(sel); if(!e) return null; var c=getComputedStyle(e); var r=e.getBoundingClientRect();
            return {sel:sel, left:Math.round(r.left), right:Math.round(r.right), w:Math.round(r.width),
                    overflowL: r.left < 0, overflowR: r.right > VW, padL:c.paddingLeft, padR:c.paddingRight,
                    ml:c.marginLeft, width:c.width, pos:c.position, fontSize:c.fontSize, transform:(c.transform||'').slice(0,30)}; }
          var sels = ['.hero-s_title-l','.hero-s_title-r','.hero-s_title-l h1','.hero-s_title-r h2',
                      '.hero-s_bot','.hero-s_bot_desc','.hero_scroll-area','.hero-s','#hero .container','.hero-s .container',
                      '.hero-s_bot_scroll'];
          return {VW: VW, els: sels.map(d).filter(Boolean)};
        }""")
        print(json.dumps(out, indent=2))
finally:
    httpd.shutdown()
