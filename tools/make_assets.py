#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: electric-blue activity ring on blue-black,
big steps/minutes, day pills, week KPI cards and minute bars.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BLUE = (37, 99, 235)
SKY = (56, 189, 248)
DAYS = [("12-11", 18), ("12-12", 32), ("12-13", 45), ("12-14", 12),
        ("12-15", 36), ("12-16", 40), ("12-17", 28)]


def font(size, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (2, 6, 23))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(2, 6 + int(14 * y / H), 23 + int(30 * y / H)))
    d.ellipse([820, -260, 1400, 320], fill=BLUE + (60,))
    d.ellipse([-220, 460, 360, 940], fill=(3, 105, 161, 55))
    # header pills
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255, 255, 255, 16), outline=(125, 211, 252, 80))
    d.text((72, 50), "ARA 1110 · Daily Movement", font=font(26, True), fill=(224, 242, 254))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28, fill=BLUE if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True), fill=(239, 246, 255) if i == 0 else (186, 230, 253))
    d.text((52, 116), "Activity ring · your week", font=font(30, True), fill=(224, 242, 254))
    # ring card
    d.rounded_rectangle([48, 176, 560, 700], 32, fill=(15, 23, 42, 170), outline=(125, 211, 252, 70), width=2)
    cx, cy, r = 304, 400, 150
    d.arc([cx - r, cy - r, cx + r, cy + r], 0, 360, fill=(56, 189, 248, 45), width=34)
    frac = 0.933 * (0.25 + 0.75 * t) if t else 0.933
    # gradient-ish arc in segments from electric blue to sky
    steps = 90
    for i in range(steps):
        a0 = -90 + 360 * frac * i / steps
        a1 = -90 + 360 * frac * (i + 1) / steps + 2
        k = i / steps
        col = tuple(int(BLUE[j] + (SKY[j] - BLUE[j]) * k) for j in range(3))
        d.arc([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=col, width=34)
    d.text((cx, cy - 78), "ACTIVE MINUTES", font=font(17, True), fill=(147, 197, 253), anchor="ma")
    d.text((cx, cy - 46), "28", font=font(84, True), fill=(255, 255, 255), anchor="ma")
    d.text((cx, cy + 36), "5,600", font=font(36, True), fill=SKY, anchor="ma")
    d.text((cx, cy + 78), "STEPS · 93%", font=font(17, True), fill=(147, 197, 253), anchor="ma")
    # day pills
    for i, (lab, _) in enumerate(DAYS):
        x = 76 + i * 66
        on = i == 6
        d.rounded_rectangle([x, 606, x + 58, 650], 22, fill=BLUE if on else (255, 255, 255, 18),
                            outline=(125, 211, 252, 90))
        d.text((x + 29, 617), lab[3:], font=font(17, True),
               fill=(239, 246, 255) if on else (186, 230, 253), anchor="ma")
    # KPI cards
    cards = [("TOTAL MINUTES", "211"), ("ACTIVE DAYS", "7/7"),
             ("DAY STREAK", "7"), ("BREAKS", "32")]
    for i, (lab, val) in enumerate(cards):
        x = 596 + (i % 2) * 284
        y = 176 + (i // 2) * 138
        d.rounded_rectangle([x, y, x + 264, y + 120], 28, fill=(255, 255, 255, 14),
                            outline=(125, 211, 252, 60))
        d.text((x + 26, y + 18), lab, font=font(17, True), fill=SKY)
        d.text((x + 26, y + 46), val, font=font(44, True), fill=(255, 255, 255))
    # bars
    d.rounded_rectangle([596, 466, 1152, 700], 28, fill=(255, 255, 255, 12),
                        outline=(125, 211, 252, 55))
    maxv = 45
    for i, (lab, v) in enumerate(DAYS):
        x = 636 + i * 74
        h = int(140 * v / maxv * (0.7 + 0.3 * t)) if t else int(140 * v / maxv)
        d.rounded_rectangle([x, 646 - h, x + 46, 646], 12, fill=BLUE if v >= 30 else SKY)
        d.text((x + 23, 622 - h), str(v), font=font(18, True), fill=(224, 242, 254), anchor="ma")
        d.text((x + 23, 654), lab, font=font(14), fill=(147, 197, 253), anchor="ma")
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
