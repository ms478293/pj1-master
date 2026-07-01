"""Find exactly what reserves the 96px above the hero."""
import threading, functools, http.server, socketserver, json
from playwright.sync_api import sync_playwright

ROOT = r"D:\PJ1-MASTER\jet\website"
PORT = 8906
Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
Handler.log_message = lambda *a, **k: None
httpd = socketserver.TCPServer(("127.0.0.1", PORT), Handler)
threading.Thread(target=httpd.serve_forever, daemon=True).start()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", headless=True)
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        pg.goto("http://127.0.0.1:%d/" % PORT, wait_until="load", timeout=30000)
        pg.wait_for_timeout(4000)
        out = pg.evaluate(r"""() => {
          function d(e){ if(!e) return null; var c=getComputedStyle(e); var r=e.getBoundingClientRect();
            return {tag:e.tagName, cls:(e.className||'').toString().slice(0,50), pos:c.position, z:c.zIndex,
                    top:Math.round(r.top), h:Math.round(r.height), mt:c.marginTop, pt:c.paddingTop, disp:c.display}; }
          var header=document.querySelector('.header');
          var res={ header:d(header) };
          res.headerParent = header ? d(header.parentElement) : null;
          res.headerNext = header ? d(header.nextElementSibling) : null;
          res.body = d(document.body);
          // walk first-level children of body and main to see the flow + which has top 0..96
          var roots=[document.body];
          var main=document.querySelector('main,.page-wrapper,.main-wrapper,.transition-wrapper');
          if(main) roots.push(main);
          res.flow=[];
          roots.forEach(function(root){
            [...root.children].slice(0,6).forEach(function(ch){ res.flow.push({parent:(root.className||root.tagName), child:d(ch)}); });
          });
          return res;
        }""")
        print(json.dumps(out, indent=2))
finally:
    httpd.shutdown()
