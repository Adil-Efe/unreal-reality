"""Bir Unreal projesinin yanına unreal-reality proje klasörünü kurar.

Kullanım: python init_project.py "<Unreal proje klasörü ya da .uproject dosyası>"

Oluşturur: <proje>/unreal-reality/ altında proje kartı, varsayım defteri, iş
günlüğü, .gitignore ve referanslar/, referanslar/hedef/, raporlar/, kiyas/,
render/, teslim/, son-islem/ozgun/, dokular/ klasörleri.
Var olan hiçbir dosyanın üzerine yazmaz; yeniden çalıştırınca yalnızca eksikleri
tamamlar. Skill klasörünün içine kurmaz.

Çıkış kodu: 0 = kuruldu, 2 = kurulmadı (yol yanlış ya da dosya eksik).
"""
import os
import subprocess
import sys
from datetime import date
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
FILES = ["proje-karti.md", "varsayim-defteri.md", "is-gunlugu.md"]
FOLDERS = ["referanslar/hedef", "raporlar", "kiyas", "render", "teslim", "son-islem/ozgun", "dokular"]
IGNORED = "render/\nkiyas/\nteslim/\nson-islem/\ndokular/\n"


def fail(reason: str) -> int:
    print(f"ÖLÇÜLEMEDİ: {reason}")
    return 2


def skill_version() -> str:
    """Skill deposunun sürümü; git yoksa ya da skill klasörü depo değilse "bilinmiyor"."""
    if (SKILL / ".git").exists():  # yoksa git, üst klasördeki başka bir deponun sürümünü verir
        try:
            run = subprocess.run(["git", "-C", str(SKILL), "describe", "--tags", "--always"],
                                 capture_output=True, text=True, encoding="utf-8")
            return run.stdout.strip() or "bilinmiyor"
        except OSError:
            pass
    return "bilinmiyor"


def has_uproject(folder: Path) -> bool:
    return any(folder.glob("*.uproject"))


def install(project: Path) -> int:
    root = project / "unreal-reality"
    if root.resolve() == SKILL or SKILL in root.resolve().parents:
        return fail(f"{root.as_posix()} skill klasörünün içinde kalıyor. Unreal projesinin kendi klasörünü ver")
    if not has_uproject(project):
        above = next((p for p in project.parents if has_uproject(p)), None)
        if above:
            return fail(f"{project.as_posix()} proje klasörü değil, .uproject bir üst klasörde. "
                        f'Bu yolla çalıştır: "{above.as_posix()}"')
        if project.name.lower() == "unreal-reality" or (project / FILES[0]).exists():
            return fail(f"{project.as_posix()} zaten proje verisinin klasörü. Bir üst klasörü ver")
        print(f"UYARI: {project.as_posix()} içinde .uproject dosyası yok; yine de kuruluyor.")

    values = {"{{TARIH}}": date.today().isoformat(), "{{PROJE_YOLU}}": project.as_posix() if has_uproject(project) else "-",
              "{{SKILL_SURUMU}}": skill_version()}
    texts = {".gitignore": IGNORED}
    for name in FILES:
        try:
            text = (SKILL / "templates" / name).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return fail(f"skill dosyası eksik ya da bozuk: templates/{name}. Skill'i yeniden indir")
        for key, value in values.items():
            text = text.replace(key, value)
        texts[name] = text
    for name in FOLDERS:
        (root / name).mkdir(parents=True, exist_ok=True)

    created, kept = [], []
    for name, text in texts.items():
        if (root / name).exists():
            kept.append(name)
        else:
            (root / name).write_text(text, encoding="utf-8")
            created.append(name)

    print(f"Proje klasörü: {root.as_posix()}")
    print("Oluşturuldu: " + (", ".join(created) if created else "yok"))
    if kept:
        print("Zaten vardı, dokunulmadı: " + ", ".join(kept))
    return 0


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    # Windows'ta "C:\Proje\" diye yazılan yolun kapanış tırnağı yolun içinde kalır.
    given = sys.argv[1].strip(" \"'") if len(sys.argv) == 2 else ""
    if given in ("-h", "--help"):
        print(__doc__)
        return 0
    if not given:
        return fail("proje yolu verilmedi ya da tırnak içinde değil. "
                    'Kullanım: python init_project.py "<Unreal proje klasörü ya da .uproject dosyası>"')
    try:
        project = Path(os.path.expanduser(given)).resolve()
        if project.suffix.lower() == ".uproject" and project.is_file():
            project = project.parent
        if not project.is_dir():
            return fail(f"klasör bulunamadı: {project.as_posix()}. Yolu kontrol et")
        return install(project)
    except OSError as e:
        return fail(f"kurulum tamamlanamadı, yazılamayan yer: {e.filename or given}. Yazma iznini ve orada aynı "
                    "adda bir dosya olup olmadığını kontrol edip yeniden çalıştır")


if __name__ == "__main__":
    sys.exit(main())
