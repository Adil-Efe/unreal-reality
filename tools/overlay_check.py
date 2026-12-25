"""İki görüntünün çizgilerinin örtüşüp örtüşmediğini ölçer ve bindirme görseli üretir.

Kullanım:
  python overlay_check.py <referans> <kontrol edilen> <çıktı.png> [--maske <maske>] [--esik 0.85]

Nerede kullanılır:
  Kapı 1   sahnenin tam tepeden görüntüsü ile vaziyet planı
  Kapı 14  Unreal çıktısı ile manipülasyon uygulanmış kare
  Kapı 10  eski render ile aynı açıdan alınan kare (kamera eşleme)

İki görüntü aynı kadrajı göstermelidir; boyutları farklıysa ikincisi birincinin
boyutuna getirilir. --maske verilirse yalnızca maskenin beyaz olduğu alan ölçülür
(örneğin yalnızca mimari).

Çıktı görseli: referansın çizgileri kırmızı, kontrol edilenin çizgileri camgöbeği.
Örtüşen çizgi beyaza yakın görünür; renkli kalan çizgi kaymadır.

Örtüşme puanı 0 ile 1 arasındadır (1 = çizgiler tam örtüşüyor). Denemede:
yalnızca renk ve kontrast değişikliği 0,99; görüntü genişliğinin yüzde 1'i kadar
kayma 0,61; yüzde 4 esneme 0,54; farklı bir bina 0,14 puan aldı.
Çıkış kodu: 0 = puan eşiğin üstünde, 1 = altında, 2 = kullanım hatası.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

Image.MAX_IMAGE_PIXELS = None
WORK = 1024


def edges(im):
    g = im.convert("L").filter(ImageFilter.GaussianBlur(1.0)).filter(ImageFilter.FIND_EDGES)
    a = np.asarray(g, dtype=np.float32)[2:-2, 2:-2]
    a = np.pad(a, 2)
    # Yalnızca güçlü çizgiler: en güçlü yüzde 10. Doku gürültüsü puanı şişirmesin.
    return (a >= np.percentile(a, 90)).astype(np.float32)


def soften(a, radius):
    im = Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius))
    return np.asarray(im, dtype=np.float32) / 255


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("referans")
    ap.add_argument("kontrol")
    ap.add_argument("cikti")
    ap.add_argument("--maske")
    ap.add_argument("--esik", type=float, default=0.85)
    args = ap.parse_args()

    for p in (args.referans, args.kontrol) + ((args.maske,) if args.maske else ()):
        if not Path(p).is_file():
            print(f"HATA: dosya bulunamadı: {p}")
            return 2

    a = Image.open(args.referans).convert("RGB")
    scale = WORK / max(a.size)
    size = (max(1, round(a.width * scale)), max(1, round(a.height * scale)))
    a = a.resize(size, Image.LANCZOS)
    b = Image.open(args.kontrol).convert("RGB").resize(size, Image.LANCZOS)

    ea, eb = edges(a), edges(b)
    sa, sb = soften(ea, 2.0), soften(eb, 2.0)
    mask = np.ones_like(sa)
    if args.maske:
        mask = (np.asarray(Image.open(args.maske).convert("L").resize(size), dtype=np.float32) / 255 > 0.5).astype(np.float32)
        if mask.sum() < 100:
            print("HATA: maske boş ya da çok küçük.")
            return 2
    sel = mask.ravel() > 0
    va, vb = sa.ravel()[sel], sb.ravel()[sel]
    va, vb = va - va.mean(), vb - vb.mean()
    denom = float(np.linalg.norm(va) * np.linalg.norm(vb))
    score = max(0.0, float(va @ vb / denom)) if denom > 0 else 0.0

    out = np.zeros((size[1], size[0], 3), dtype=np.float32)
    base = np.asarray(a.convert("L"), dtype=np.float32) / 255 * 0.25
    ka, kb = np.clip(sa * 1.5, 0, 1), np.clip(sb * 1.5, 0, 1)
    out[..., 0] = np.clip(base + ka, 0, 1)
    out[..., 1] = np.clip(base + kb, 0, 1)
    out[..., 2] = np.clip(base + kb, 0, 1)
    Path(args.cikti).parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray((out * 255).astype(np.uint8)).save(args.cikti)

    ok = score >= args.esik
    print(f"Örtüşme puanı: {score:.3f}  (eşik {args.esik})  ->  {'GEÇTİ' if ok else 'KALDI'}")
    print(f"Bindirme görseli: {Path(args.cikti).as_posix()}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
