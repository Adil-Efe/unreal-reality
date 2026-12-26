"""Referans kütüphanesindeki her görseli ölçer; stats.json ve önizleme levhalarını (sheets/) üretir.

Kullanım:
  python analyze_references.py [kök] [çıktı]

İkisinin de varsayılanı skill'in references/ klasörüdür. Kökte <grup>/<pano>/<görsel>
düzeni aranır, yalnızca görsel dosyaları okunur. Pano adı bütün gruplarda tek olmalıdır.
Ardından calibrate_limits.py çalıştırılır; sınırlar oradan gelir.

Çıkış kodu: 0 = yazıldı. 2 = pano yok, pano sayısı öncekinden az ya da görsel
açılamıyor; hiçbir şey yazılmaz.
"""
import argparse
import glob
import json
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # skill klasöründe __pycache__ bırakmasın
sys.path.insert(0, str(Path(__file__).resolve().parent))
from measure_frame import INSTALL, READY, Parser, cct, lin, num, stop

if not READY:
    sys.exit(stop(INSTALL))
import numpy as np
from PIL import Image, ImageDraw

HOME = Path(__file__).resolve().parent.parent / "references"
IMAGES = (".jpg", ".jpeg", ".png", ".webp", ".avif", ".bmp", ".tif", ".tiff")
MEDIAN = ("mean", "p5", "p50", "p95", "stops", "sat", "cct_all", "cct_hi", "cct_lo", "clip_hi", "clip_lo", "aspect")
PER_SHEET, COLUMNS = 18, 6


def measure(im):
    """Hesap measure_frame.py içindeki measure() ile aynıdır: biri değişirse öteki de değişir.
    Değişirse references/stats.json ve sınırlar da yeniden üretilir."""
    t = im.copy()
    t.thumbnail((400, 400))
    a = lin(np.asarray(t, dtype=np.float32) / 255)
    lum = a @ np.array([0.2126, 0.7152, 0.0722])
    hsv = np.asarray(t.convert("HSV"), dtype=np.float32) / 255
    p5, p50, p95 = np.percentile(lum, [5, 50, 95])
    return {
        "mean": float(lum.mean()), "p5": float(p5), "p50": float(p50), "p95": float(p95),
        "stops": float(np.log2(max(p95, 1e-4) / max(p5, 1e-4))),
        "sat": float(hsv[..., 1].mean()),
        "cct_all": cct(a.reshape(-1, 3).mean(0)),
        "cct_hi": cct(a[lum >= np.percentile(lum, 85)].mean(0)),  # aydınlık alanların tonu
        "cct_lo": cct(a[lum <= np.percentile(lum, 25)].mean(0)),  # gölgelerin tonu
        "clip_hi": float((lum > 0.95).mean()), "clip_lo": float((lum < 0.005).mean()),
        "aspect": round(im.width / im.height, 2),
    }


def sheet(thumbs):
    """Adlı küçük görsellerden bir önizleme sayfası."""
    rows = (len(thumbs) + COLUMNS - 1) // COLUMNS
    page = Image.new("RGB", (COLUMNS * 310, rows * 450), (30, 30, 30))
    draw = ImageDraw.Draw(page)
    for i, (name, thumb) in enumerate(thumbs):
        x, y = i % COLUMNS * 310 + 5, i // COLUMNS * 450 + 5
        page.paste(thumb, (x, y))
        draw.text((x, y + 425), name, fill=(255, 255, 255))
    return page


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kok", nargs="?", type=Path, default=HOME)
    ap.add_argument("cikti", nargs="?", type=Path, default=HOME)
    args = ap.parse_args()

    result, thumbs = {}, {}
    for folder in sorted(glob.glob(glob.escape(str(args.kok)) + "/*/*/")):
        board = os.path.basename(os.path.dirname(folder))
        files = [f for f in sorted(glob.glob(glob.escape(folder) + "*")) if f.lower().endswith(IMAGES)]
        if not files:
            continue
        if board in result:
            return stop(f"iki grupta aynı adlı pano var: {board}. Birinin adını değiştir. Hiçbir şey yazılmadı.")
        images, thumbs[board] = [], []
        for f in files:
            name = os.path.basename(f)
            try:
                im = Image.open(f).convert("RGB")
            except Exception as e:
                return stop(f"görsel açılamadı: {f} ({type(e).__name__}). Yeniden indir ya da panodan çıkar. Hiçbir şey yazılmadı.")
            images.append({"file": name, **measure(im)})
            im.thumbnail((300, 420))
            thumbs[board].append((name, im))
        mid = lambda k: float(np.median([i[k] for i in images if i[k] is not None]))
        result[board] = {"n": len(images), "median": {k: round(mid(k), 3) for k in MEDIAN}, "images": images}

    stats = args.cikti / "stats.json"
    if not result:
        return stop(f"pano bulunamadı: {args.kok}. Klasör düzeni <kök>/<grup>/<pano>/<görsel> olmalı. Hiçbir şey yazılmadı.")
    try:
        old = json.loads(stats.read_text(encoding="utf-8")) if stats.exists() else {}
        if len(result) < len(old):
            return stop(f"pano sayısı azaldı: {len(old)} idi, {len(result)} bulundu; eksik: {', '.join(set(old) - set(result))}. "
                        "Kök klasörü denetle. Hiçbir şey yazılmadı.")
        (args.cikti / "sheets").mkdir(parents=True, exist_ok=True)
        for board, items in thumbs.items():
            for i in range(0, len(items), PER_SHEET):
                sheet(items[i:i + PER_SHEET]).save(args.cikti / "sheets" / f"{board}-{i // PER_SHEET + 1}.jpg", quality=80)
        stats.write_text(json.dumps(result, indent=1), encoding="utf-8")
    except (OSError, ValueError) as e:
        return stop(f"çıktı okunamadı ya da yazılamadı: {args.cikti} ({type(e).__name__}). Klasörü ve var olan stats.json dosyasını denetle.")
    for board, v in result.items():
        m = v["median"]
        print(f"{board:20s} {v['n']:3d} görsel   ortanca: doygunluk {num(m['sat'])}, kontrast {num(m['stops'])} stop, parlaklık {num(m['mean'])}")
    print(f"Yazıldı: {stats.as_posix()} ({len(result)} pano). Sıradaki: python calibrate_limits.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
