"""Aynı karenin ham ve temiz sürümünü birleştirir (hata kaydı RK12, RK13).

Kullanım: python combine_frames.py <ham.png> <temiz.png> <çıktı.png> [--cam <camlar.json>]

Ham: gürültü giderici kapalı, yüksek örnek; dokuyu taşır. Temiz: giderici açık; düz
yüzeyi taşır. Dokunun olduğu yerde ham, düz ve çok parlak yerde temiz kare ağır basar.
Doku ölçüsü ortancadır: tek bir kenar (cam çerçevesi) doku sayılmaz.
--cam: camların kameraya göre köşeleri (inside/glass.py yazar); cam içinde temiz kare kullanılır.

Var olan dosyanın üzerine yazmaz. Çıkış kodu: 0 = yazıldı, 2 = yazılmadı.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

LOW, SPAN, MOST = .003, .010, .85  # doku eşiği, geçiş genişliği, ham karenin en büyük payı


def floats(image):
    return np.asarray(image, np.float32)


def hull(points):
    """Dışbükey çevre: cam kutusunun sekiz köşesi ekranda hangi sırada olursa olsun tek çokgen verir."""
    points = sorted(set(points))
    half = []
    for order in (points, points[::-1]):
        line = []
        for p in order:
            while len(line) > 1 and (line[-1][0] - line[-2][0]) * (p[1] - line[-2][1]) <= (line[-1][1] - line[-2][1]) * (p[0] - line[-2][0]):
                line.pop()
            line.append(p)
        half += line[:-1]
    return half


def glass_mask(size, path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    (w, h), mask = size, Image.new("L", size)
    scale, draw = data["odak"] / (data["sen"][0] / 2) * w / 2, ImageDraw.Draw(mask)
    for corners in data["cam"]:
        if min(c[0] for c in corners) > 10:
            shape = hull([(w / 2 + c[1] / c[0] * scale, h / 2 - c[2] / c[0] * scale) for c in corners])
            if len(shape) > 2:
                draw.polygon(shape, fill=255)
    return floats(mask.filter(ImageFilter.GaussianBlur(1.5)))[..., None] / 255


def combine(raw, clean, glass=None):
    """(birleşik kare, ham karenin ortalama payı)"""
    if raw.size != clean.size:
        raise ValueError("karelerin boyutları farklı")
    grey = clean.convert("L")
    light = floats(grey.filter(ImageFilter.GaussianBlur(6))) + 8
    detail = np.abs(floats(grey) - floats(grey.filter(ImageFilter.GaussianBlur(2)))) / light
    d = Image.fromarray(np.clip(detail * 2550, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1))
    d = d.resize((d.width // 2, d.height // 2), Image.BILINEAR).filter(ImageFilter.MedianFilter(9))
    d = floats(d.filter(ImageFilter.GaussianBlur(1.5)).resize(clean.size, Image.BILINEAR)) / 2550
    share = np.clip((d - LOW) / SPAN, 0, 1) * MOST * np.clip((205 - light) / 60, 0, 1)
    share = share[..., None]
    if glass:
        share = share * (1 - .85 * glass_mask(clean.size, glass))
    mixed = floats(raw) * share + floats(clean) * (1 - share)
    return Image.fromarray(np.clip(mixed + .5, 0, 255).astype(np.uint8)), float(share.mean())


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("ham", "temiz", "cikti"):
        ap.add_argument(name)
    ap.add_argument("--cam")
    a = ap.parse_args()
    try:
        if Path(a.cikti).exists():
            raise ValueError(f"{a.cikti} zaten var")
        image, share = combine(Image.open(a.ham).convert("RGB"), Image.open(a.temiz).convert("RGB"), a.cam)
        image.save(a.cikti)
    except (OSError, ValueError, KeyError) as e:
        print(f"YAZILMADI: {e}")
        return 2
    print(f"yazıldı, ham karenin payı %{share * 100:.0f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
