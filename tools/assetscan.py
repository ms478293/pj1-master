import os
from PIL import Image
IMG = r"D:\PJ1-MASTER\landers\private-jetone\asset\img"
OUT = r"D:\PJ1-MASTER\previews\thumbs"
os.makedirs(OUT, exist_ok=True)
keys = ["bgWindow.webp","windowInner.webp","window-handler.webp","sky1.webp",
        "sky-poster.webp","cabin.webp","acc1.webp","airplane.webp","world.webp",
        "plane2.webp","tinyAirplane.webp"]
for k in keys:
    p = os.path.join(IMG, k)
    if not os.path.exists(p):
        print(f"{k:24} MISSING"); continue
    im = Image.open(p).convert("RGBA")
    w, h = im.size
    rgb = im.convert("RGB").resize((40, 40))
    px = list(rgb.getdata())
    n = len(px)
    avg = tuple(sum(c[i] for c in px) // n for i in range(3))
    lum = int(0.2126*avg[0] + 0.7152*avg[1] + 0.0722*avg[2])
    # alpha coverage
    a = im.split()[3].resize((40,40))
    opaque = sum(1 for v in a.getdata() if v > 16) / 1600.0
    # thumbnail
    th = im.copy(); th.thumbnail((220,220))
    th.convert("RGB").save(os.path.join(OUT, k.replace(".webp",".png")), "PNG")
    print(f"{k:24} {w}x{h:<6} avgRGB={avg} lum={lum:<3} opaque={opaque:.0%} -> {'LIGHT' if lum>150 else 'MID' if lum>80 else 'DARK'}")
print("thumbs ->", OUT)
