"""Inspect the stacked elements across the top of the hero to locate the seam."""
import threading, functools, http.server, socketserver, json
from playwright.sync_api import sync_playwright

ROOT = r"D:\PJ1-MASTER\jet\website"
PORT = 8905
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
          function desc(el){ if(!el||el===document.documentElement) return null; var c=getComputedStyle(el); var r=el.getBoundingClientRect();
            return {tag:el.tagName, cls:(el.className||'').toString().slice(0,60), bg:c.backgroundColor,
                    img:(c.backgroundImage||'').slice(0,55), top:Math.round(r.top), h:Math.round(r.height), z:c.zIndex}; }
          var res={};
          [10,45,78,95,120,160,260].forEach(function(y){
            res['y'+y] = document.elementsFromPoint(960, y).slice(0,3).map(desc).filter(Boolean);
          });
          // hero section + its bg layers
          var hero = document.querySelector('#hero, .hero-s, [data-hero], .section-hero, section');
          res.firstSection = hero ? desc(hero) : null;
          // any element whose bg image is the sky vs the window/cabin
          res.skyEls = [...document.querySelectorAll('*')].filter(function(e){var bi=getComputedStyle(e).backgroundImage||''; return /sky/i.test(bi)||/68bf31df/.test(bi);}).slice(0,4).map(desc);
          return res;
        }""")
        print(json.dumps(out, indent=2))
finally:
    httpd.shutdown()
