import threading, http.server, functools, socketserver, json, os
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

L = r"D:\PJ1-MASTER\landers\private-jetone"

# --- favicon: dark rounded square with a light upward jet glyph ---
sz = 64
im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.rounded_rectangle([2, 2, sz-2, sz-2], radius=14, fill=(23, 23, 23, 255))
# simple plane (triangle nose + wings)
d.polygon([(32, 12), (38, 40), (32, 35), (26, 40)], fill=(244, 242, 238, 255))
d.polygon([(32, 30), (52, 44), (32, 38)], fill=(244, 242, 238, 230))
d.polygon([(32, 30), (12, 44), (32, 38)], fill=(244, 242, 238, 230))
im.save(os.path.join(L, "favicon.ico"), sizes=[(16,16),(32,32),(48,48),(64,64)])
print("favicon.ico written")

# --- structural duplicate check via Playwright ---
PORT = 8823
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=L)
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(("127.0.0.1", PORT), handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    errs = []
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.goto(f"http://127.0.0.1:{PORT}/", wait_until="load")
    try:
        pg.wait_for_function("getComputedStyle(document.getElementById('preloader')).display==='none'", timeout=9000)
    except Exception:
        pass
    pg.wait_for_timeout(800)
    rpt = pg.evaluate("""() => {
      const ids = [...document.querySelectorAll('[id]')].map(e=>e.id);
      const dupIds = ids.filter((v,i)=>ids.indexOf(v)!==i);
      const secs = [...document.querySelectorAll('section')].map(s=>s.id||s.className.split(' ')[0]);
      return {
        sections: secs.length,
        sectionList: secs,
        duplicateIds: [...new Set(dupIds)],
        videos: document.querySelectorAll('video').length,
        navs: document.querySelectorAll('nav').length,
        footers: document.querySelectorAll('footer').length,
        preloaders: document.querySelectorAll('#preloader').length,
      };
    }""")
    # scroll to settle pins, then count pin-spacers
    H = pg.evaluate("document.body.scrollHeight")
    for f in range(10, 101, 15):
        pg.evaluate(f"window.scrollTo(0,{int(H*f/100)})"); pg.wait_for_timeout(250)
    rpt["pinSpacers"] = pg.evaluate("document.querySelectorAll('.pin-spacer').length")
    rpt["consoleErrors"] = errs[:6]
    b.close()
srv.shutdown()
print(json.dumps(rpt, indent=1))
