"""OBJ modellerini Unreal'e çökmeye yol açmadan alır (hata kaydı C02).

Kullanım: python import_models.py --proje "<proje>" --seviye /Game/... --klasor <obj klasörü> [--grup 6]

Yalnızca içeriği değişen dosya alınır. Yeniden alınan modeli kullanan UR_ etiketli aktörler önce
kaldırılır ve seviye kaydedilir; başka aktör kullanıyorsa durur. En çok 6 dosyalık gruplar, her
gruptan sonra kayıt. Çökerse aynı komut kaldığı gruptan sürer. Var olan modeller toplu yeniden alınmaz.
Çıkış kodu: 0 = tamam, 2 = durdu.
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ue


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("--proje", "--seviye", "--klasor"):
        ap.add_argument(name, required=True)
    ap.add_argument("--grup", type=int, default=6)
    ap.add_argument("--kit", default="/Game/UR_Kit")
    a = ap.parse_args()
    a.seviye = ue.game_path(a.seviye)
    a.kit = ue.game_path(a.kit)
    folder = Path(a.klasor).resolve()
    record = folder / "alinan.json"
    done = json.loads(record.read_text(encoding="utf-8")) if record.exists() else {}
    files = {f.stem: f for f in sorted(folder.glob("*.obj"))}
    marks = {n: hashlib.md5(f.read_bytes()).hexdigest() for n, f in files.items()}
    todo = [n for n in files if done.get(n) != marks[n]]
    print(f"değişen {len(todo)} / {len(files)}", flush=True)
    size = max(1, min(a.grup, 6))
    try:
        for start in range(0, len(todo), size):
            group = todo[start:start + size]
            print(ue.run(a.proje, [ue.INSIDE / "common.py", ue.INSIDE / "import_models.py"],
                         {"seviye": a.seviye, "kit": a.kit, "dosyalar": {n: files[n].as_posix() for n in group}}, wait=60, timeout=120), flush=True)
            done.update({n: marks[n] for n in group})
            record.write_text(json.dumps(done, indent=1), encoding="utf-8")
            time.sleep(1.5)
    except ue.UnrealError as e:
        print(f"DURDU: {e}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
