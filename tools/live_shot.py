"""Screenshot the REAL live public site (through Cloudflare), cache-bypassed."""
from playwright.sync_api import sync_playwright

URL = "https://privatejetone.vip/?cb=livecheck-918"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True, args=["--disable-application-cache"])
    ctx = b.new_context(viewport={"width": 1920, "height": 1080}, ignore_https_errors=True, bypass_csp=True)
    ctx.set_extra_http_headers({"Cache-Control": "no-cache", "Pragma": "no-cache"})
    pg = ctx.new_page()
    pg.goto(URL, wait_until="load", timeout=45000)
    pg.wait_for_timeout(5000)
    # which css version did the LIVE page load?
    ver = pg.evaluate("() => { var l=[...document.querySelectorAll('link[href*=site-fixes]')].map(x=>x.getAttribute('href')); return l; }")
    print("live css link(s):", ver)
    pg.screenshot(path=r"D:\PJ1-MASTER\previews\live-public-top.png", clip={"x": 0, "y": 0, "width": 1920, "height": 1010})
    b.close()
print("captured live public top")
