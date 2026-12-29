"""Sahnedeki kameraları önizler, birbirine benzeyenleri eler, numaralı levhalar üretir.

Kullanım: python pick_cameras.py --proje "<proje>" --seviye /Game/... --klasor "<veri>/kiyas/kameralar"
                                 [--haric "MENUCAM,TMP"] [--kume 60]

1. Aynı yerden aynı yöne bakan kameralardan birini tutar (1,5 m, 8°, 6° görüş açısı).
2. Kalanların 640 piksellik Lumen önizlemesini kümeler halinde alır; bitmiş küme yeniden alınmaz.
3. Boş, karanlık ya da duvara bakan kareleri ayırır; görüntüsü birbirine çok benzeyenlerden birini tutar.
4. levha-01.jpg ..., elenen-01.jpg ... (nedeniyle) ve adaylar.json yazar.

Seçimi bu araç yapmaz: levhalara bakıp recipes/kamera.md ölçütleriyle Claude seçer.
Işık önceden kurulmuş, seviye kaydedilmiş olmalı. Çıkış kodu: 0 = tamam, 2 = yapılamadı.
"""
import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ue

WIDE, HIGH, COLUMNS, ROWS = 640, 360, 5, 5


def angle(a, b):
    return abs((a - b + 180) % 360 - 180)


def same_pose(a, b):
    return (math.dist(a["yer"], b["yer"]) < 150 and angle(a["yon"][1], b["yon"][1]) < 8
            and angle(a["yon"][0], b["yon"][0]) < 8 and abs(a["gorus"] - b["gorus"]) < 6)


def look(path):
    """(kusur ya da None, benzerlik için küçük kare)"""
    grey = np.asarray(Image.open(path).convert("L"), np.float32)
    edges = np.abs(np.diff(grey, axis=1)).mean() + np.abs(np.diff(grey, axis=0)).mean()
    tiles = grey[:HIGH // 40 * 40].reshape(HIGH // 40, 40, WIDE // 40, 40).std((1, 3))
    fault = ("karanlık" if grey.mean() < 12 else "boş" if grey.std() < 9 or edges < 1.2
             else "yarısı düz yüzey" if np.median(tiles) < 1.5 else None)
    rgb = np.asarray(Image.open(path).convert("RGB").resize((32, 18), Image.BOX), np.float32)
    tint = (rgb / (rgb.sum(2, keepdims=True) + 1)).std((0, 1)).mean()
    if not fault and tint < .012 and rgb.mean(2).std() < 15:
        fault = "tek yüzeye bakıyor"
    small = np.asarray(Image.open(path).convert("L").resize((32, 18), Image.BILINEAR), np.float32)
    return fault, (small - small.mean()) / (small.std() + 1e-3)


def sheet(cells, path):
    font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 15)
    board = Image.new("RGB", (COLUMNS * 390, ROWS * 246), (30, 30, 30))
    draw = ImageDraw.Draw(board)
    for i, cell in enumerate(cells):
        x, y = i % COLUMNS * 390 + 3, i // COLUMNS * 246 + 2
        board.paste(Image.open(cell["dosya"]).convert("RGB").resize((384, 216), Image.LANCZOS), (x, y))
        draw.text((x + 2, y + 219), f"{cell['no']}  {cell['kamera'][:40]}", fill=(240, 240, 240), font=font)
    board.save(path, quality=88)


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("--proje", "--seviye", "--klasor"):
        ap.add_argument(name, required=True)
    ap.add_argument("--haric", default="")
    ap.add_argument("--kume", type=int, default=60)
    a = ap.parse_args()
    a.seviye = ue.game_path(a.seviye)
    folder = Path(a.klasor).resolve()
    folder.mkdir(parents=True, exist_ok=True)

    def inside(script, **arg):
        return ue.run(a.proje, [ue.INSIDE / "common.py", ue.INSIDE / script], {"seviye": a.seviye, **arg}, wait=60)
    try:
        inside("list_cameras.py", cikti=(folder / "kameralar.json").as_posix())
        found = json.loads((folder / "kameralar.json").read_text(encoding="utf-8"))["kameralar"]
        skip = [x.strip().lower() for x in a.haric.split(",") if x.strip()]
        kept, labels = [], set()
        for c in found:
            if c["kamera"] in labels or any(x in c["kamera"].lower() for x in skip) or any(same_pose(c, k) for k in kept):
                continue
            labels.add(c["kamera"])
            kept.append(c)
        print(f"{len(found)} kamera, ayrı bakış {len(kept)}", flush=True)
        project = ue.project_file(a.proje)
        for start in range(0, len(kept), a.kume):
            part, name = kept[start:start + a.kume], f"onizleme{start // a.kume + 1:02d}"
            done = folder / f"{name}.json"
            names = [c["kamera"] for c in part]
            if not (done.exists() and json.loads(done.read_text(encoding="utf-8"))["kameralar"] == names):
                done.unlink(missing_ok=True)
                inside("previews.py", kameralar=names, klasor=folder.as_posix(), ad=name, en=WIDE, boy=HIGH)
                begin = time.time()
                while not done.exists():
                    time.sleep(2)
                    if time.time() - begin > 1500 or not ue.alive(project):
                        raise ue.UnrealError(3, f"{name} bitmedi; aynı komut kaldığı kümeden sürer")
                print(f"{name}: {json.loads(done.read_text(encoding='utf-8'))['sure']} sn", flush=True)
            for i, c in enumerate(part):
                c["dosya"] = (folder / f"{name}.{i:04d}.jpeg").as_posix()
        good, looks = [], []
        for c in kept:
            c["kusur"], view = look(c["dosya"]) if Path(c["dosya"]).exists() else ("önizleme yok", None)
            twin = next((g["kamera"] for g, v in zip(good, looks) if view is not None and (v * view).mean() > .93), None)
            if not c["kusur"] and twin:
                c["kusur"] = f"{twin} ile aynı görüntü"
            if not c["kusur"]:
                c["no"] = len(good) + 1
                good.append(c)
                looks.append(view)
        out = [{**c, "no": c["kusur"]} for c in kept if c["kusur"] and Path(c["dosya"]).exists()]
        for title, cells in (("levha", good), ("elenen", out)):
            for old in folder.glob(title + "-*.jpg"):
                old.unlink()
            for i in range(0, len(cells), COLUMNS * ROWS):
                sheet(cells[i:i + COLUMNS * ROWS], folder / f"{title}-{i // (COLUMNS * ROWS) + 1:02d}.jpg")
        (folder / "adaylar.json").write_text(json.dumps({"aday": good, "elenen": [c for c in kept if c["kusur"]]},
                                                        ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"aday {len(good)}, elenen {len(kept) - len(good)}; {folder.as_posix()}")
    except (ue.UnrealError, OSError, ValueError) as e:
        print(f"YAPILAMADI: {e}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
