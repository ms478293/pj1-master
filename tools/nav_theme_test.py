"""Probe what the header theme classes do to actual nav link/text colors."""
import threading, functools, http.server, socketserver, json
from playwright.sync_api import sync_playwright

ROOT = r"D:\PJ1-MASTER\jet\website"
PORT = 8903
Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
Handler.log_message = lambda *a, **k: None
httpd = socketserver.TCPServer(("127.0.0.1", PORT), Handler)
threading.Thread(target=httpd.serve_forever, daemon=True).start()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", headless=True)
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        pg.goto("http://127.0.0.1:%d/" % PORT, wait_until="load", timeout=30000)
        pg.wait_for_timeout(3500)
        out = pg.evaluate(r"""() => {
          const header = document.querySelector('.header');
          // find a representative nav text node + the phone/email + a nav-item
          const navText = document.querySelector('.header .t7, .header .nav-item .t7, .header .nav-item');
          const link = document.querySelector('.header a.nav-item, .header .nav-item');
          const sample = () => {
            const r = {};
            const t = document.querySelector('.header .t7') || navText;
            if (t) r.t7 = getComputedStyle(t).color;
            const a = document.querySelector('.header .nav-item') ;
            if (a) r.navItem = getComputedStyle(a).color;
            // phone/email are .t7 too; logo svg:
            const svg = document.querySelector('.header .logo svg, .header svg');
            if (svg) r.logoSvg = getComputedStyle(svg).color;
            return r;
          };
          const res = { headerClassAtLoad: header ? header.className : null };
          res.asLoaded = sample();
          if (header){ header.classList.add('theme_on-color'); header.classList.remove('theme_on-light'); }
          res.withOnColor = sample();
          if (header){ header.classList.add('theme_on-light'); header.classList.remove('theme_on-color'); }
          res.withOnLight = sample();
          return res;
        }""")
        print(json.dumps(out, indent=2))
finally:
    httpd.shutdown()
