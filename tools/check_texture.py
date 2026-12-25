"""Bir doku setini doku kalitesi eşikleriyle denetler (Kapı 4'ün girişi).

Kullanım:
  python check_texture.py <doku seti klasörü> --genislik-m <gerçek genişlik, metre>
                          [--plan yakin|orta|uzak] [--json]

Klasör tek bir malzemenin haritalarını içermelidir (renk, normal, pürüzlülük,
yükseklik ...). Haritalar dosya adındaki anahtar sözcüklerden tanınır.

Denetlenenler:
  yoğunluk     metre başına piksel: yakın 2000, orta 1000, uzak 500
  harita seti  renk, normal, pürüzlülük zorunlu; yakın planda yükseklik de
  gerçek ölçü  --genislik-m verilmediyse doku reddedilir
  netlik       büyütülmüş ya da bulanık doku (ince ayrıntı enerjisi)
  fizik aralığı renk haritasının en koyu ve en açık değerleri
  dikiş        karşılıklı kenarların uyumu (tekrar eden döşemede ek yeri)
  biçim        normal ve pürüzlülük haritasında kayıplı sıkıştırma (jpg)

Bu betiğin ölçemediği: renk haritasına gömülü gölge ya da parlama. Onu
nötr muayene ışığında gözle kontrol edin.

Çıkış kodu: 0 = geçti, 1 = reddedildi, 2 = kullanım hatası.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
DENSITY = {"yakin": 2000, "orta": 1000, "uzak": 500}
KEYS = {
    "renk": ["basecolor", "base_color", "albedo", "diffuse", "color", "_col", "_diff", "_bc"],
    "normal": ["normal", "_nrm", "_nor", "_n."],
    "puruzluluk": ["roughness", "rough", "_rgh", "_r.", "gloss"],
    "yukseklik": ["displacement", "height", "_disp", "_h."],
    "metal": ["metal"],
    "ao": ["ambientocclusion", "_ao", "occlusion"],
}
EXTS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".tga", ".webp", ".bmp"}


def classify(name):
    low = name.lower()
    for kind in ("normal", "puruzluluk", "yukseklik", "metal", "ao", "renk"):
        if any(k in low for k in KEYS[kind]):
            return kind
    return None


def gray(path, size=None):
    im = Image.open(path)
    if im.mode not in ("L", "RGB"):
        im = im.convert("RGB")
    if size:
        im = im.resize(size, Image.BILINEAR)
    return np.asarray(im.convert("L"), dtype=np.float32) / 255


def sharpness(path):
    """İnce ayrıntı enerjisi: görüntü ile yarı çözünürlükten geri büyütülmüş hali arasındaki fark."""
    im = Image.open(path).convert("L")
    w, h = im.size
    box = ((w - min(w, 1024)) // 2, (h - min(h, 1024)) // 2)
    crop = im.crop((box[0], box[1], box[0] + min(w, 1024), box[1] + min(h, 1024)))
    small = crop.resize((crop.width // 2, crop.height // 2), Image.BILINEAR).resize(crop.size, Image.BILINEAR)
    a = np.asarray(crop, dtype=np.float32) / 255
    b = np.asarray(small, dtype=np.float32) / 255
    return float(np.abs(a - b).mean()), float(a.std())


def seam(path):
    """Karşı kenarlar arasındaki fark / komşu sütunlar arasındaki olağan fark."""
    a = gray(path, (512, 512))
    inner_x = np.abs(np.diff(a, axis=1)).mean()
    inner_y = np.abs(np.diff(a, axis=0)).mean()
    edge_x = np.abs(a[:, 0] - a[:, -1]).mean()
    edge_y = np.abs(a[0, :] - a[-1, :]).mean()
    return float(edge_x / max(inner_x, 1e-4)), float(edge_y / max(inner_y, 1e-4))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("klasor")
    ap.add_argument("--genislik-m", type=float, help="dokunun kapladığı gerçek genişlik (metre)")
    ap.add_argument("--plan", default="yakin", choices=list(DENSITY))
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    folder = Path(args.klasor)
    if not folder.is_dir():
        print(f"HATA: klasör bulunamadı: {folder}")
        return 2
    maps = {}
    for f in sorted(folder.iterdir()):
        if f.suffix.lower() in EXTS:
            kind = classify(f.name)
            if kind and kind not in maps:
                maps[kind] = f
    checks = []

    def add(name, ok, detail):
        checks.append({"kontrol": name, "sonuc": "gecti" if ok else ("uyari" if ok is None else "kaldi"), "ayrinti": detail})

    need = ["renk", "normal", "puruzluluk"] + (["yukseklik"] if args.plan == "yakin" else [])
    missing = [k for k in need if k not in maps]
    add("harita seti", not missing, "eksik: " + ", ".join(missing) if missing else "bulunan: " + ", ".join(maps))

    if args.genislik_m is None or args.genislik_m <= 0:
        add("gerçek ölçü", False, "--genislik-m verilmedi; ölçüsü bilinmeyen doku girmez")
    else:
        add("gerçek ölçü", True, f"{args.genislik_m} m")

    ref = maps.get("renk") or next(iter(maps.values()), None)
    if ref is None:
        add("dosya", False, "tanınan harita yok")
    else:
        w, h = Image.open(ref).size
        if args.genislik_m and args.genislik_m > 0:
            ppm = w / args.genislik_m
            add("yoğunluk", ppm >= DENSITY[args.plan],
                f"{w} px / {args.genislik_m} m = {ppm:.0f} px/m (eşik {DENSITY[args.plan]}, plan: {args.plan})")
        sizes = {k: Image.open(p).size for k, p in maps.items()}
        add("boyut uyumu", len(set(sizes.values())) == 1 or None,
            ", ".join(f"{k} {s[0]}x{s[1]}" for k, s in sizes.items()))

        hf, std = sharpness(ref)
        blurry = hf < 0.004 and std > 0.02
        add("netlik", not blurry, f"ince ayrıntı enerjisi {hf:.4f} (eşik 0.004), genel değişim {std:.3f}")

        sx, sy = seam(ref)
        worst = max(sx, sy)
        add("dikiş", True if worst <= 3 else None,
            f"kenar farkı / olağan fark: yatay {sx:.1f}, düşey {sy:.1f} (3 üstü: ek yeri görünebilir)")

    if "renk" in maps:
        a = np.asarray(Image.open(maps["renk"]).convert("RGB").resize((512, 512)), dtype=np.float32)
        lum = a @ np.array([0.2126, 0.7152, 0.0722])
        p1, p99 = np.percentile(lum, [1, 99])
        add("fizik aralığı", p1 >= 30 and p99 <= 243,
            f"renk haritası %1 ile %99 arası: {p1:.0f} ile {p99:.0f} (izin verilen 30 ile 243, 8 bit)")

    lossy = [k for k in ("normal", "puruzluluk", "yukseklik") if k in maps and maps[k].suffix.lower() in (".jpg", ".jpeg")]
    add("biçim", None if lossy else True,
        ("kayıplı sıkıştırma: " + ", ".join(lossy)) if lossy else "veri haritaları kayıpsız")

    failed = any(c["sonuc"] == "kaldi" for c in checks)
    result = {"klasor": str(folder), "plan": args.plan, "sonuc": "reddedildi" if failed else "gecti",
              "haritalar": {k: p.name for k, p in maps.items()}, "kontroller": checks}
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
    else:
        print(f"{folder.name}  (plan: {args.plan})")
        for c in checks:
            mark = {"gecti": "GEÇTİ", "kaldi": "KALDI", "uyari": "UYARI"}[c["sonuc"]]
            print(f"  [{mark}] {c['kontrol']}: {c['ayrinti']}")
        print("  SONUÇ: " + ("REDDEDİLDİ" if failed else "GEÇTİ"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
