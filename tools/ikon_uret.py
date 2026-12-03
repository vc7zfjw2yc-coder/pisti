"""Pişti ikonlarını üretir (Yönetici: yeşil, Oyuncu: bordo)."""
import os
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def font(sz, bold=True):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
def card(d, x, y, w, h, rank, suit, red, ang, base):
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle([0, 0, w - 1, h - 1], radius=int(w * .12), fill=(255, 252, 244), outline=(150, 130, 90), width=max(2, w // 60))
    col = (200, 30, 40) if red else (25, 25, 30)
    f1 = font(int(w * .30)); cd.text((w * .10, h * .05), rank, font=f1, fill=col)
    f2 = font(int(w * .62)); bb = cd.textbbox((0, 0), suit, font=f2)
    cd.text(((w - (bb[2] - bb[0])) / 2 - bb[0], (h - (bb[3] - bb[1])) / 2 - bb[1] + h * .06), suit, font=f2, fill=col)
    c = c.rotate(ang, expand=True, resample=Image.BICUBIC)
    base.alpha_composite(c, (int(x - c.width / 2), int(y - c.height / 2)))
def icon(S, bg1, bg2):
    im = Image.new('RGBA', (S, S), bg2); d = ImageDraw.Draw(im)
    for r in range(S // 2, 0, -2):
        t = r / (S / 2); col = tuple(int(bg1[i] * (1 - t) + bg2[i] * t) for i in range(3)) + (255,)
        d.ellipse([S / 2 - r * 1.4, S * .42 - r * 1.4, S / 2 + r * 1.4, S * .42 + r * 1.4], fill=col)
    w, h = int(S * .38), int(S * .53)
    card(d, S * .38, S * .48, w, h, 'J', '♣', False, 14, im)
    card(d, S * .62, S * .50, w, h, 'J', '♥', True, -12, im)
    return im.convert('RGB')
def banner(bg1, bg2, label):
    W, H = 320, 180; im = icon(H, bg1, bg2).convert('RGBA')
    b = Image.new('RGBA', (W, H), bg2); b.alpha_composite(im, (0, 0)); d = ImageDraw.Draw(b)
    f = font(44); d.text((176, 52), 'Pişti', font=f, fill=(255, 210, 122))
    if label: d.text((180, 108), label, font=font(22), fill=(255, 255, 255))
    return b.convert('RGB')
Y = ((40, 140, 90), (11, 58, 36)); P = ((150, 50, 110), (58, 20, 48))
for (cols, outdir, label, res, ios) in [(Y, R, '', 'main', 'Yonetici'), (P, os.path.join(R, 'oyuncu'), 'Oyuncu', 'oyuncu', 'Oyuncu')]:
    os.makedirs(outdir, exist_ok=True)
    icon(512, *cols).save(os.path.join(outdir, 'icon-512.png')); icon(180, *cols).save(os.path.join(outdir, 'icon-180.png'))
    rb = os.path.join(R, 'android/app/src', res, 'res')
    for k, s in [('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
        os.makedirs(os.path.join(rb, 'mipmap-' + k), exist_ok=True); icon(s, *cols).save(os.path.join(rb, 'mipmap-' + k, 'ic_launcher.png'))
    os.makedirs(os.path.join(rb, 'drawable-xhdpi'), exist_ok=True); banner(*cols, label).save(os.path.join(rb, 'drawable-xhdpi', 'banner.png'))
    icon(1024, *cols).save(os.path.join(R, 'ios', ios, 'Assets.xcassets/AppIcon.appiconset/icon-1024.png'))
print('ikonlar üretildi')
