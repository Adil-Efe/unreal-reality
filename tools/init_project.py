"""Bir Unreal projesinin yanına unreal-reality proje klasörünü kurar.

Kullanım: python init_project.py "<Unreal proje klasörü>"

Oluşturur: <proje>/unreal-reality/ altında proje kartı, varsayım defteri,
iş günlüğü ve referanslar/, raporlar/, kiyas/ klasörleri.
Var olan hiçbir dosyanın üzerine yazmaz.
"""
import sys
from datetime import date
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "templates"
FILES = ["proje-karti.md", "varsayim-defteri.md", "is-gunlugu.md"]
FOLDERS = ["referanslar", "raporlar", "kiyas"]


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    project = Path(sys.argv[1]).expanduser().resolve()
    if not project.is_dir():
        print(f"HATA: klasör bulunamadı: {project}")
        return 1
    if not list(project.glob("*.uproject")):
        print(f"UYARI: {project} içinde .uproject dosyası yok; yine de kuruluyor.")

    root = project / "unreal-reality"
    root.mkdir(exist_ok=True)
    for name in FOLDERS:
        (root / name).mkdir(exist_ok=True)

    created, kept = [], []
    for name in FILES:
        target = root / name
        if target.exists():
            kept.append(name)
            continue
        text = (TEMPLATES / name).read_text(encoding="utf-8")
        text = text.replace("{{TARIH}}", date.today().isoformat())
        text = text.replace("{{PROJE_YOLU}}", project.as_posix())
        target.write_text(text, encoding="utf-8")
        created.append(name)

    print(f"Proje klasörü: {root.as_posix()}")
    print("Oluşturuldu: " + (", ".join(created) if created else "yok"))
    if kept:
        print("Zaten vardı, dokunulmadı: " + ", ".join(kept))
    return 0


if __name__ == "__main__":
    sys.exit(main())
