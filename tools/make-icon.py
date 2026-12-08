# Draws the game's icon (runtime/res/soleil.ico): an original sun ("Soleil" is French for sun)
# over a deep forest-green tile, in the launcher's colours. No art from the game is used.
#   python tools/make-icon.py
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

S = 1024                                   # drawn large, then scaled down per size
GREEN_TOP, GREEN_BOTTOM = (34, 58, 40), (14, 26, 18)
GOLD, GOLD_DARK, CREAM = (240, 190, 84), (196, 128, 40), (255, 236, 186)


def tile():
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    grad = Image.new('RGBA', (S, S))
    gd = ImageDraw.Draw(grad)
    for y in range(S):
        t = y / (S - 1)
        gd.line([(0, y), (S, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(GREEN_TOP, GREEN_BOTTOM)) + (255,))
    mask = Image.new('L', (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=255)
    img.paste(grad, (0, 0), mask)
    return img


def sun(img):
    cx = cy = S / 2
    glow = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([cx - S * .36, cy - S * .36, cx + S * .36, cy + S * .36], fill=GOLD + (110,))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(S * .06)))
    d = ImageDraw.Draw(img)
    rays, r_in, r_out, half = 12, S * .25, S * .43, math.pi / 12 * .55
    for k in range(rays):
        a = k * 2 * math.pi / rays - math.pi / 2
        long = k % 2 == 0
        ro = r_out if long else r_out * .86
        pts = [(cx + r_in * math.cos(a - half), cy + r_in * math.sin(a - half)),
               (cx + ro * math.cos(a), cy + ro * math.sin(a)),
               (cx + r_in * math.cos(a + half), cy + r_in * math.sin(a + half))]
        d.polygon(pts, fill=GOLD if long else GOLD_DARK)
    r = S * .235
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD_DARK)
    r2 = S * .205
    d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=GOLD)
    # a soft highlight, upper left
    hl = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(hl).ellipse([cx - r2 * .75, cy - r2 * .8, cx + r2 * .1, cy - r2 * .05], fill=CREAM + (150,))
    img.alpha_composite(hl.filter(ImageFilter.GaussianBlur(S * .02)))
    return img


def main():
    out = Path(__file__).resolve().parent.parent / 'runtime' / 'res'
    out.mkdir(parents=True, exist_ok=True)
    big = sun(tile())
    sizes = [256, 128, 64, 48, 32, 24, 16]
    big.resize((256, 256), Image.LANCZOS).save(out / 'soleil.ico', sizes=[(s, s) for s in sizes])
    big.resize((512, 512), Image.LANCZOS).save(out / 'soleil.png')
    print('wrote', out / 'soleil.ico')


if __name__ == '__main__':
    main()
