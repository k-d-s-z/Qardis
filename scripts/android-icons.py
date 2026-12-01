#!/usr/bin/env python3
"""Podmienia domyslne ikony projektu Android (wygenerowanego przez `npx cap add android`)
na ikony Qardis. Uzycie: python3 scripts/android-icons.py android/app/src/main/res

Ikony starsze (ic_launcher*.png) - z icon-512.png; ikona adaptacyjna - z icon-maskable-512.png
(pomniejszona do 75% planszy 108 dp, tlo = kolor naroznika ikony, zeby nie bylo szwu).
"""
import os
import sys

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = sys.argv[1]

legacy_src = Image.open(os.path.join(ROOT, "icon-512.png")).convert("RGBA")
mask_src = Image.open(os.path.join(ROOT, "icon-maskable-512.png")).convert("RGBA")
bg = mask_src.getpixel((2, 2))[:3]

LEGACY = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
FOREGROUND = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}

for density, size in LEGACY.items():
    d = os.path.join(res, "mipmap-" + density)
    os.makedirs(d, exist_ok=True)
    img = legacy_src.resize((size, size), Image.LANCZOS)
    img.save(os.path.join(d, "ic_launcher.png"))
    circle = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(circle).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    circle = circle.resize((size, size), Image.LANCZOS)
    round_img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    round_img.paste(img, (0, 0), circle)
    round_img.save(os.path.join(d, "ic_launcher_round.png"))

for density, size in FOREGROUND.items():
    d = os.path.join(res, "mipmap-" + density)
    os.makedirs(d, exist_ok=True)
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    inner = int(size * 0.75)
    m = mask_src.resize((inner, inner), Image.LANCZOS)
    off = (size - inner) // 2
    canvas.paste(m, (off, off), m)
    canvas.save(os.path.join(d, "ic_launcher_foreground.png"))

values = os.path.join(res, "values")
os.makedirs(values, exist_ok=True)
with open(os.path.join(values, "ic_launcher_background.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
            '    <color name="ic_launcher_background">#%02X%02X%02X</color>\n</resources>\n' % bg)
print("ikony zapisane w", res, "tlo: #%02X%02X%02X" % bg)
