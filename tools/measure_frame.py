"""Bir kareyi ölçer ve hava profili ailesinin sayısal sınırlarıyla karşılaştırır.

Kullanım:
  python measure_frame.py <görsel> [--aile gunduz] [--ayar gercekci] [--json]

Ölçüm yöntemi tools/analyze_references.py ile aynıdır; böylece Unreal karesi
references/ içindeki gerçek fotoğraflarla aynı ölçekte kıyaslanır.
Görsel 8 ya da 16 bit, ekranda görüldüğü haliyle (ton eğrisi uygulanmış)
olmalıdır; doğrusal EXR ölçülmez.

Sonuçlar:
  GEÇTİ    değer, referans görsellerin yüzde 10 ile 90 dilimi içinde
  SINIRDA  referanslarda görülen ama uç bir değer; kapıyı kapatmaz, göz kontrolü ister
  KALDI    hiçbir referans görselde görülmeyen değer
  UYARI    renk sıcaklığı aralık dışında; tavsiye niteliğindedir, kapıyı kapatmaz

Çıkış kodu: 0 = geçti ya da sınırda, 1 = kaldı, 2 = kullanım hatası.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

LIMITS = Path(__file__).resolve().parent.parent / "profiles" / "sinirlar.json"
LABELS = {"sat": "Doygunluk", "cct": "Renk sıcaklığı (K)", "stops": "Kontrast (stop)",
          "clip_lo": "Siyaha düşen alan", "clip_hi": "Patlayan alan"}


def lin(c):
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def cct(rgb):
    m = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    x_, y_, z_ = m @ rgb
    s = x_ + y_ + z_
    if s <= 0:
        return None
    x, y = x_ / s, y_ / s
    n = (x - 0.3320) / (0.1858 - y)
    return float(449 * n ** 3 + 3525 * n ** 2 + 6823.3 * n + 5520.33)


def measure(path):
    im = Image.open(path).convert("RGB")
    t = im.copy()
    t.thumbnail((400, 400))
    a = lin(np.asarray(t, dtype=np.float32) / 255)
    lum = a @ np.array([0.2126, 0.7152, 0.0722])
    hsv = np.asarray(t.convert("HSV"), dtype=np.float32) / 255
    p5, p50, p95 = np.percentile(lum, [5, 50, 95])
    return {
        "dosya": str(path), "genislik": im.width, "yukseklik": im.height,
        "mean": round(float(lum.mean()), 4), "p5": round(float(p5), 4),
        "p50": round(float(p50), 4), "p95": round(float(p95), 4),
        "stops": round(float(np.log2(max(p95, 1e-4) / max(p5, 1e-4))), 2),
        "sat": round(float(hsv[..., 1].mean()), 3),
        "cct": round(cct(a.reshape(-1, 3).mean(0)) or 0),
        "clip_hi": round(float((lum > 0.95).mean()), 4),
        "clip_lo": round(float((lum < 0.005).mean()), 4),
    }


def judge(m, lim, advisory=()):
    """Her satır: (ölçü, değer, sınır metni, sonuç).
    sonuç: "gecti" iç bantta, "sinirda" dış bantta, "kaldi" dışında,
    "uyari" tavsiye niteliğindeki ölçü aralık dışında, "yok" sınır tanımlı değil."""
    rows = []
    for key in ("sat", "cct", "stops"):
        b = lim.get(key)
        if b is None:
            rows.append((key, m[key], "sınır yok", "yok"))
            continue
        text = f"{b['ic'][0]} ile {b['ic'][1]}; uç: {b['dis'][0]} ile {b['dis'][1]}"
        if b["ic"][0] <= m[key] <= b["ic"][1]:
            res = "gecti"
        elif key in advisory:
            res = "uyari"
        elif b["dis"][0] <= m[key] <= b["dis"][1]:
            res = "sinirda"
        else:
            res = "kaldi"
        rows.append((key, m[key], text, res))
    for key in ("clip_lo", "clip_hi"):
        b = lim.get(key)
        if b is None:
            rows.append((key, m[key], "sınır yok", "yok"))
            continue
        res = "gecti" if m[key] <= b["ic_max"] else ("sinirda" if m[key] <= b["dis_max"] else "kaldi")
        rows.append((key, m[key], f"en fazla {b['ic_max']}; uç: {b['dis_max']}", res))
    return rows


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("gorsel")
    ap.add_argument("--aile", help="gunduz, kapali, sis, blue-hour, altin-saat, gece")
    ap.add_argument("--ayar", default="gercekci", choices=["gercekci", "sunum"])
    ap.add_argument("--json", action="store_true", help="yalnızca JSON yaz")
    args = ap.parse_args()

    path = Path(args.gorsel)
    if not path.is_file():
        print(f"HATA: dosya bulunamadı: {path}")
        return 2
    if path.suffix.lower() in (".exr", ".hdr"):
        print("HATA: doğrusal EXR/HDR ölçülmez; ekranda görülen (ton eğrili) kopyayı verin.")
        return 2

    m = measure(path)
    result = {"olcum": m}
    failed = False
    if args.aile:
        limits = json.loads(LIMITS.read_text(encoding="utf-8"))
        families = limits["aileler"]
        if args.aile not in families:
            print(f"HATA: bilinmeyen aile '{args.aile}'. Seçenekler: {', '.join(families)}")
            return 2
        lim = families[args.aile][args.ayar]
        rows = judge(m, lim, limits.get("tavsiye", ()))
        failed = any(res == "kaldi" for *_, res in rows)
        borderline = [k for k, _, _, res in rows if res == "sinirda"]
        result.update(aile=args.aile, ayar=args.ayar, sinir_durumu=lim["durum"], ornek=lim["ornek"],
                      sonuc="kaldi" if failed else ("sinirda" if borderline else "gecti"),
                      kontroller=[{"olcu": k, "deger": v, "sinir": s, "sonuc": res} for k, v, s, res in rows])
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
        return 1 if failed else 0

    print(f"{path.name}  ({m['genislik']}x{m['yukseklik']})")
    print(f"  Parlaklık ortalaması: {m['mean']}   ortanca: {m['p50']}")
    if args.aile:
        print(f"  Aile: {args.aile}   Ayar: {args.ayar}   Sınır durumu: {result['sinir_durumu']} ({result['ornek']} görsel)")
        marks = {"gecti": "GEÇTİ", "sinirda": "SINIRDA", "kaldi": "KALDI", "uyari": "UYARI", "yok": "   -   "}
        for k, v, s, res in rows:
            print(f"  [{marks[res]:7s}] {LABELS[k]}: {v}   ({s})")
        print("  SONUÇ: " + {"gecti": "GEÇTİ", "sinirda": "SINIRDA (göz kontrolü önerilir)", "kaldi": "KALDI"}[result["sonuc"]])
    else:
        for k in ("sat", "cct", "stops", "clip_lo", "clip_hi"):
            print(f"  {LABELS[k]}: {m[k]}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
