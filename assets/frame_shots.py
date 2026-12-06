#!/usr/bin/env python3
"""
Frames raw screenshots as browser windows on a gradient background, so every
project image on the profile has the same size and look (1280x800 JPEG).

Usage: python3 assets/frame_shots.py <folder with raw screenshots>
Writes assets/shots/<name>.jpg for each image in the folder.  Needs Pillow.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

W, H = 1280, 800
WIN_X, WIN_Y, WIN_W, WIN_H = 64, 56, 1152, 712
BAR = 40
RADIUS = 18
# Cobalt → violet → amber, the portfolio's colours
STOPS = [(0.0, (39, 71, 208)), (0.55, (109, 40, 217)), (1.0, (194, 106, 0))]
OUT = Path(__file__).parent / "shots"


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient():
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        for x in range(W):
            t = (x / W) * 0.7 + (y / H) * 0.3
            for (p0, c0), (p1, c1) in zip(STOPS, STOPS[1:]):
                if t <= p1:
                    px[x, y] = lerp(c0, c1, (t - p0) / (p1 - p0))
                    break
    # soft light spots
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(glow)
    d.ellipse((-200, -260, 520, 420), fill=(255, 255, 255, 46))
    d.ellipse((860, 420, 1500, 1060), fill=(255, 255, 255, 30))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    img.paste(glow, (0, 0), glow)
    return img


def frame(src: Path, bg: Image.Image) -> Image.Image:
    shot = Image.open(src).convert("RGB")
    inner_w, inner_h = WIN_W, WIN_H - BAR
    scale = inner_w / shot.width
    shot = shot.resize((inner_w, max(1, round(shot.height * scale))), Image.LANCZOS)
    if shot.height >= inner_h:
        shot = shot.crop((0, 0, inner_w, inner_h))
    else:  # short screenshot: extend with its own bottom colour
        canvas = Image.new("RGB", (inner_w, inner_h), shot.getpixel((inner_w // 2, shot.height - 1)))
        canvas.paste(shot, (0, 0))
        shot = canvas

    out = bg.copy()
    # shadow
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((WIN_X + 6, WIN_Y + 18, WIN_X + WIN_W + 6, WIN_Y + WIN_H + 18), RADIUS, fill=(10, 8, 40, 140))
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    out.paste(sh, (0, 0), sh)
    # window
    win = Image.new("RGB", (WIN_W, WIN_H), (247, 248, 252))
    d = ImageDraw.Draw(win)
    d.rectangle((0, 0, WIN_W, BAR), fill=(236, 239, 247))
    for i, c in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
        d.ellipse((18 + i * 22, 14, 30 + i * 22, 26), fill=c)
    d.rounded_rectangle((WIN_W // 2 - 200, 9, WIN_W // 2 + 200, 31), 11, fill=(255, 255, 255))
    win.paste(shot, (0, BAR))
    mask = Image.new("L", (WIN_W, WIN_H), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, WIN_W - 1, WIN_H - 1), RADIUS, fill=255)
    out.paste(win, (WIN_X, WIN_Y), mask)
    return out


def main():
    src_dir = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    OUT.mkdir(exist_ok=True)
    bg = gradient()
    for f in sorted(src_dir.iterdir()):
        if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
            frame(f, bg).save(OUT / f"{f.stem}.jpg", quality=84, optimize=True, progressive=True)
            print("framed", f.name)


if __name__ == "__main__":
    main()
