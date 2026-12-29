"""Skill deposunun kendi içinde tutarlı olup olmadığını denetler; yalnızca okur.

Kullanım: python self_check.py        (skill deposuna her kayıttan önce)

Bulduğu her sorunu "dosya:satır: sorun" olarak yazar:
  1. belgelerde geçen skill içi dosya ve klasör yolları var mı
  2. soru tablolarında 2 ile 4 şık, en çok 12 karakterlik başlık, en çok 4 soru
  3. ters tırnak içindeki alt çizgili adlar proje kartında alan olarak var mı
  4. kalkan adlar ters tırnak içinde hâlâ geçiyor mu
  5. CREDITS.tsv ve manifest.tsv satırlarının sütun sayısı başlıkla aynı mı
  6. SKILL.md açıklaması en çok 1024 karakter mi; belgelerde uzun tire var mı

Çıkış kodu: 0 = temiz, 1 = sorun var, 2 = çalışamadı (dosya eksik ya da okunamıyor).
"""
import re
import sys
from itertools import takewhile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLES = ["references/real/CREDITS.tsv", "references/manifest.tsv"]
REMOVED = {"otomatik-karar", "senaryo", "butce", "kontrol_noktasi_yontemi"}
ALLOWED = {"fineproject_tr", "icc_profile", "audio_codec",
           "lamba_kati", "lamba_klasoru", "ham_ornek", "temiz_ornek", "asiliyi_kapat", "kare_siniri", "tasan_gb", "gok_koru"}  # sistem adları; araç adları tools/ klasöründen okunur

FOLDERS = "gates|flow|policies|templates|tools|recipes|profiles|depot|catalog|references|docs"
# Başında yalnızca <skill>/, ${CLAUDE_SKILL_DIR}/ ya da ../ olabilir; <veri>/... ve başka yolların içi sayılmaz.
PATH = re.compile(r"(?<![\w./>}-])(?:<skill>/|\$\{CLAUDE_SKILL_DIR\}/|(?:\.\.?/)+)?"
                  rf"((?:{FOLDERS})/[^\s`\"'’“”|()\[\],;:#]*)")
# <pano>, *.jpg, NN-ad.md kalıptır; flow/gates/policies sıralamadır: ikisi de yol değildir.
PATTERN = re.compile(rf"[<>*{{}}…]|\bNN\b|^({FOLDERS})(/({FOLDERS}))+$")
# Alt çizgili küçük harfli ad; dosya adının (film_birlestir.py) ya da yolun parçası olan sayılmaz.
FIELD = re.compile(r"(?<![\w/\\<-])[a-zçğıöşü0-9]+(?:_[a-zçğıöşü0-9]+)+(?![\w/(-]|\.\w)")
QUESTIONS = re.compile(r"\|\s*Soru\s*\|\s*Başlık\s*\|\s*Şıklar\s*\|\s*Çoklu\s*\|")


def read(name):
    try:
        return (ROOT / name).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        reason = "UTF-8 değil" if isinstance(e, UnicodeDecodeError) else "yok ya da açılamıyor"
        print(f"ÖLÇÜLEMEDİ: {name} okunamadı: {reason}. Dosyayı düzelt ya da geri getir")
        sys.exit(2)


def check_document(text, known, names):
    lines = text.split("\n")
    for number, line in enumerate(lines, 1):
        plain = re.sub(r"(?<!\w)_|_(?!\w)", " ", line.replace("\\", "/"))  # ters bölü ve _eğik yazı_
        for path in PATH.findall(plain):
            path = path.rstrip(".*?!")  # cümle sonu, kalın yazı
            if not PATTERN.search(path) and path not in known and path + "/" not in known:
                yield number, f"yol bulunamadı: {path}"
        for code in re.findall(r"`([^`]+)`", line):
            for name in REMOVED.intersection(re.split(r"[\s:=,/]+", code)):
                yield number, f"kalkan ad: {name}"
            for name in set(FIELD.findall(code)) - names:
                yield number, f"proje kartında böyle bir alan yok: {name} (alan değilse ALLOWED listesine ekle)"
        if "\u2014" in line:
            yield number, "uzun tire var"
        if QUESTIONS.match(line.strip()):
            yield from check_questions(lines, number)


def check_questions(lines, header):
    """header: tablonun başlık satırının numarası; ayırıcı satır onun altındadır."""
    rows = list(takewhile(lambda row: row.strip().startswith("|"), lines[header + 1:]))
    if len(rows) > 4:
        yield header, f"tabloda {len(rows)} soru var (en çok 4)"
    for number, row in enumerate(rows, header + 2):
        cells = [cell.strip(" *`") for cell in row.strip()[1:].split("|")]
        title, options = (cells + ["", ""])[1:3]
        count = len(options.split(" · "))
        if len(title) > 12:
            yield number, f"başlık {len(title)} karakter (en çok 12): {title}"
        if not 2 <= count <= 4:
            yield number, f"{count} şık var (2 ile 4 arası olmalı)"


def check_columns(text):
    counts = [line.count("\t") + 1 for line in text.removesuffix("\n").split("\n")]
    for number, count in enumerate(counts, 1):
        if count != counts[0]:
            yield number, f"{count} sütun var, başlıkta {counts[0]}"


def check_description(text):
    found = re.search(r"^description:(.*?)^(?=[\w-]+:|---)", text, re.M | re.S)
    size = len(" ".join(found[1].split()).strip("\"'>|- ")) if found else 0
    if not 0 < size <= 1024:
        yield text[:found.start()].count("\n") + 1 if found else 1, f"açıklama {size} karakter (en çok 1024)"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    entries = [p for p in ROOT.rglob("*") if ".git" not in p.relative_to(ROOT).parts]
    known = {p.relative_to(ROOT).as_posix() + ("/" if p.is_dir() else "") for p in entries}
    fields = re.findall(r"^\s*- ([a-z0-9_]+):", read("templates/proje-karti.md"), re.M)
    names = {*fields, *ALLOWED, *REMOVED, *(p.stem for p in (ROOT / "tools").glob("*.py"))}

    problems = [("SKILL.md", *problem) for problem in check_description(read("SKILL.md"))]
    for name in known:
        if name.endswith(".md"):
            problems += [(name, *problem) for problem in check_document(read(name), known, names)]
    for name in TABLES:
        problems += [(name, *problem) for problem in check_columns(read(name))]

    problems = sorted(set(problems))
    for name, line, problem in problems:
        print(f"{name}:{line}: {problem}")
    print(f"{len(problems)} sorun" if problems else "Temiz")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
