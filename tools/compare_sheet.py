"""Kıyas görseli (önce, sonra, gerçek fotoğraf) ya da numaralı önizleme levhası üretir.

Kullanım:
  python compare_sheet.py --cikti <veri>/kiyas/07-K01-P01.png --once <önce.png> --sonra <sonra.png>
                          [--gercek <references/real/... .jpg>] [--baslik "Kapı 7 · K01 · P01"]
                          [--aile gunduz] [--ayar gercekci] [--olcu hepsi|ust]
  python compare_sheet.py --levha --cikti <levha.png> <görsel1> <görsel2> ... [--etiket "ad 1" "ad 2" ...]

Kıyas: kareler yan yana, aynı yükseklikte, kırpılmadan. --aile verilirse altına iki
karenin ölçümü yazılır (measure_frame.py ile). Gerçek fotoğrafın altına fotoğrafçı ve
lisans references/real/CREDITS.tsv dosyasından yazılır. Pinterest ve stüdyo kareleri
gerçek fotoğraf yerine konamaz.
Levha: kamera adayları, doku adayları ve dörtten fazla kıyas için; etiket verilmezse
dosya adı yazılır.

Var olan dosyanın üzerine yazmaz (-2, -3 ekler), skill klasörüne yazmaz.
Çıkış kodu: 0 = yazıldı, 2 = yazılmadı. Ölçümün sonucu çıkış kodunu değiştirmez.
"""
import argparse
import csv
import math
import sys
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True  # skill klasöründe __pycache__ bırakmasın
sys.path.insert(0, str(Path(__file__).resolve().parent))
import measure_frame as mf

if not mf.READY:
    sys.exit(mf.stop(mf.INSTALL))
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
FONTS = {False: Path("C:/Windows/Fonts/segoeui.ttf"), True: Path("C:/Windows/Fonts/segoeuib.ttf")}
SEGOE = all(p.is_file() for p in FONTS.values())
MAX_W, MARGIN, GAP = 3840, 40, 30
BG, FG, DIM = (30, 30, 30), (240, 240, 240), (185, 185, 185)
COLORS = {"gecti": (120, 210, 130), "sinirda": (245, 195, 85), "uyari": (245, 195, 85), "kaldi": (255, 125, 110)}
LIGHT = {"gunduz": "gündüz", "kapali": "kapalı hava", "altin-saat": "golden hour", "blue-hour": "blue hour"}


def in_skill(path):
    """Klasörün kendisine bakar, adına değil: ağ yolu, \\\\?\\ öneki ve bağlantıyla da skill'e yazılmaz."""
    return any(p.exists() and p.samefile(ROOT) for p in path.parents)


def load(path):
    return ImageOps.exif_transpose(mf.open_frame(path, flatten=True))


def font(size, bold=False):
    return ImageFont.truetype(str(FONTS[bold]), size) if SEGOE else ImageFont.load_default(size)


def plain(text):
    """Pillow'un yedek yazı tipinde Türkçe harf yok; kutu çıkmasın diye ğ yerine g, ı yerine i yazılır."""
    return "".join(c for c in unicodedata.normalize("NFKD", text.replace("ı", "i")) if not unicodedata.combining(c))


def label(text, size, width, bold=False, fill=FG):
    """Yazıyı satırlara bölerek ayrı bir parça olarak çizer; hiçbir yazı kesilmez."""
    f, lines = font(size, bold), [""]
    for word in (text if SEGOE else plain(text)).split():
        longer = f"{lines[-1]} {word}".strip()
        if f.getlength(longer) <= width:
            lines[-1] = longer
            continue
        if lines[-1]:
            lines.append("")
        for ch in word:  # tek başına sığmayan sözcük harften bölünür
            if lines[-1] and f.getlength(lines[-1] + ch) > width:
                lines.append("")
            lines[-1] += ch
    step = round(size * 1.4)
    im = Image.new("RGB", (width, step * len(lines)), BG)
    draw = ImageDraw.Draw(im)
    for i, line in enumerate(lines):
        draw.text((0, i * step), line, font=f, fill=fill)
    return im


def blank(width, height=1, fill=BG):
    return Image.new("RGB", (width, height), fill)


def join(parts, gap=0, across=False):
    """Parçaları alt alta, across ile yan yana dizer."""
    gaps = gap * (len(parts) - 1)
    w, h = [p.width for p in parts], [p.height for p in parts]
    out, at = blank(*((sum(w) + gaps, max(h)) if across else (max(w), sum(h) + gaps))), 0
    for p in parts:
        out.paste(p, (at, 0) if across else (0, at))
        at += (p.width if across else p.height) + gap
    return out


def box(im, width, height):
    """Kareyi kırpmadan kutuya sığdırır."""
    out = blank(width, height)
    out.paste(ImageOps.contain(im, (width, height), Image.LANCZOS))
    return out


def text_size(width):
    """Levha küçültülerek bakıldığında da okunacak yazı boyu."""
    return max(18, min(36, width // 105))


def credit(path):
    """Gerçek fotoğrafın künyesi. Referans kütüphanesinin real/ dışındaki görselini geri çevirir.
    Kütüphanede olmayan görsele, adı aynı olsa da başkasının künyesi yazılmaz."""
    path = Path(path).resolve()
    library = next((p for p in path.parents if (p / "real" / "CREDITS.tsv").is_file()), None)
    if library and not path.is_relative_to(library / "real"):
        raise mf.Unmeasurable(f"references/real/ dışından gerçek fotoğraf olmaz: {path.relative_to(library).as_posix()}. "
                              "Pinterest ve stüdyo kareleri kıyas görseline girmez; sohbette ayrıca göster.")
    if not library:
        return "kaynak kaydı bulunamadı"
    try:
        with open(library / "real" / "CREDITS.tsv", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
                if Path(row["file"] or "").name.lower() == path.name.lower():
                    return f"Fotoğraf: {row['creator'] or 'adı yazılmamış'}, {row['license'] or 'lisansı yazılmamış'}"
    except (OSError, KeyError):
        pass
    return "kaynak kaydı bulunamadı"


def table(results, args, size):
    """İki karenin ölçüm özeti: ölçü, önce, sonra, sınır."""
    word = lambda res: (mf.NAMES[res], COLORS.get(res, DIM))
    value = lambda k: (mf.show(k["olcu"], k["deger"]), FG)
    before, after = results
    rows = [[(t, DIM) for t in ("Ölçü", "Önce", "", "Sonra", "", "Sınır (uç: kabul edilen son değer)")]]
    for a, b in zip(before["kontroller"], after["kontroller"]):
        limit = max(a["sinir"], b["sinir"], key=len)  # kanal patlamasında uyarı metni uzun olandadır
        rows.append([(mf.LABELS[a["olcu"]], FG), value(a), word(a["sonuc"]), value(b), word(b["sonuc"]), (limit, DIM)])
    rows.append([("Sonuç", FG), ("", FG), word(before["sonuc"]), ("", FG), word(after["sonuc"]), ("", DIM)])

    f = font(size, bold=True)
    widths = [min(math.ceil(max(f.getlength(row[c][0]) for row in rows)) + 2, 26 * size) for c in range(6)]
    lines = []
    for row in rows:
        cells = [label(text, size, widths[c], bold=c in (2, 4), fill=fill) for c, (text, fill) in enumerate(row)]
        lines.append(join(cells, size, across=True))

    n, durum = before["ornek"], before["sinir_durumu"]
    look = "sunum görünümü" if args.ayar == "sunum" else "gerçekçi görünüm"
    head = f"Ölçüm: {LIGHT.get(args.aile, args.aile)}, {look}. "
    head += {"kalibre": f"Sınırlar {n} gerçek fotoğraftan çıkarıldı.",
             "gecici": f"Sınırlar yalnızca {n} gerçek fotoğraftan çıkarıldı; kesin değil."
             }.get(durum, "Bu ışığın kendi fotoğrafı yok; karar gözle verilir.")
    if args.olcu == "ust":
        head += " Malzeme karesi: yalnızca doygunluğun üst sınırı ve patlama yargılanır."
    key = ("GEÇTİ: sınırın içinde. SINIRDA: gerçek fotoğrafta da görülen uç değer, geçmiş sayılır. "
           "KALDI: sınırın dışında. YARGILANMADI: sınır yok ya da bu karede bakılmaz, karar gözle verilir.")
    width = lines[0].width
    rule = blank(width, 2, (80, 80, 80))
    return join([label(head, size, width, bold=True), lines[0], rule, *lines[1:-1], rule, lines[-1],
                 label(key, round(size * .85), width, fill=DIM)], size // 3)


def pair(args):
    """Önce, sonra ve gerçek fotoğraf yan yana."""
    names, paths = ["Önce", "Sonra"], [args.once, args.sonra]
    note = credit(args.gercek) if args.gercek else ""
    if args.gercek:
        names, paths = names + ["Gerçek fotoğraf"], paths + [args.gercek]
    images = [load(p) for p in paths]
    results = [mf.evaluate(p, args.aile, args.ayar, args.olcu) for p in paths[:2]] if args.aile else []
    for r in results:
        if r["sonuc"] == "olculemedi":
            raise mf.Unmeasurable(r["neden"])

    columns = lambda h: [max(round(im.width * h / im.height), 480) for im in images]
    height = min(1440, max(480, *(im.height for im in images)))
    while sum(columns(height)) + GAP * (len(images) - 1) > MAX_W - 2 * MARGIN:
        height -= 1
    widths = columns(height)
    row = join([box(im, w, height) for im, w in zip(images, widths)], GAP, across=True)
    size = text_size(row.width)
    parts = [join([label(n, round(size * 1.3), w, bold=True) for n, w in zip(names, widths)], GAP, across=True), row]
    if note:
        note = label(note, round(size * .85), widths[2], fill=DIM)
        parts.append(join([blank(widths[0]), blank(widths[1]), note], GAP, across=True))
    if results:
        parts += [blank(1, size // 2), table(results, args, size)]
    return parts


def grid(args):
    """Numaralı önizleme levhası. Sütun sayısı kareleri en büyük gösterecek biçimde seçilir;
    çok görselde kare 400 pikselden dar olmaz, levha uzar."""
    images = [load(p) for p in args.gorseller]
    names, n = args.etiket or [Path(p).stem for p in args.gorseller], len(images)
    if len(names) != n:
        raise mf.Unmeasurable(f"{n} görsel, {len(names)} etiket var. Her görsele bir etiket yaz; --etiket en sona gelir.")
    ratio = sorted(im.width / im.height for im in images)[n // 2]
    cell = lambda c: min((MAX_W - 2 * MARGIN - GAP * (c - 1)) / c, max(400, (2160 / math.ceil(n / c) - 130) * ratio))
    cols = max(range(1, n + 1), key=lambda c: (cell(c), c))
    width = int(min(cell(cols), max(480, *(im.width for im in images))))
    size = text_size(cols * width + GAP * (cols - 1))
    big = round(size * 2.2)
    number_w = math.ceil(font(big, bold=True).getlength(str(n))) + size
    rows = []
    for at in range(0, n, cols):
        titles, frames = [], []
        for i in range(at, min(at + cols, n)):
            number = label(str(i + 1), big, number_w, bold=True)
            name = label(names[i], size, width - number_w)
            name = join([blank(1, round(size * 1.29)), name])  # numarayla aynı satır çizgisine iner
            titles.append(join([number, name], across=True))
            frames.append(box(images[i], width, round(width / ratio)))
        rows.append(join([join(titles, GAP, across=True), join(frames, GAP, across=True)], size // 3))
    return [join(rows, GAP)]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = mf.Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("gorseller", nargs="*", help="yalnızca --levha ile")
    ap.add_argument("--cikti", required=True, help="yazılacak .png ya da .jpg")
    ap.add_argument("--once")
    ap.add_argument("--sonra")
    ap.add_argument("--gercek", help="references/real/ içinden bir fotoğraf")
    ap.add_argument("--baslik", default="")
    ap.add_argument("--aile", help="verilirse iki kare ölçülür")
    ap.add_argument("--ayar", default="gercekci", help="gercekci ya da sunum")
    ap.add_argument("--olcu", default="hepsi", help="hepsi ya da ust")
    ap.add_argument("--levha", action="store_true", help="numaralı önizleme levhası")
    ap.add_argument("--etiket", nargs="+", help="yalnızca --levha ile, en sonda")
    args = ap.parse_args()
    try:
        out = first = Path(args.cikti).resolve()
        if ":" in str(out)[len(out.anchor):]:  # Windows görseli gizli bir dosya akışına yazar, açılamaz
            raise mf.Unmeasurable(f"dosya adında iki nokta (:) olmaz: {args.cikti}. Saati 1730 gibi yaz.")
        if in_skill(out):
            raise mf.Unmeasurable(f"çıktı yolu skill klasörünün içinde: {out}. Projenin veri klasöründeki kiyas/ altına yaz.")
        if out.suffix.lower() not in (".png", ".jpg", ".jpeg"):
            raise mf.Unmeasurable(f"çıktı bir görsel dosyası olmalı: {out.name}. Adı .png ile bitir.")
        if args.levha and (args.once or args.sonra or args.gercek or args.aile or not args.gorseller):
            raise mf.Unmeasurable("--levha yalnızca görsel listesi alır. "
                                  "Örnek: --levha --cikti levha.png a.png b.png --etiket \"ad 1\" \"ad 2\"")
        if not args.levha and (args.gorseller or args.etiket or not (args.once and args.sonra)):
            raise mf.Unmeasurable("kıyas için --once ve --sonra gerekir. "
                                  "Görsel listesi ve --etiket yalnızca --levha ile verilir.")
        parts = grid(args) if args.levha else pair(args)
        if args.baslik.strip():
            width = max(p.width for p in parts)
            parts.insert(0, label(args.baslik, round(text_size(width) * 1.6), width, bold=True))
        page = ImageOps.expand(join(parts, GAP // 2), MARGIN, BG)
        out.parent.mkdir(parents=True, exist_ok=True)
        n = 2
        while out.exists():
            out, n = first.with_name(f"{first.stem}-{n}{first.suffix}"), n + 1
        page.save(out, quality=92)
    except mf.Unmeasurable as e:
        return mf.stop(str(e))
    except Exception as e:
        return mf.stop(f"görsel üretilemedi ({type(e).__name__}: {e}). Yolları ve dosyaları denetle.")
    print(f"Yazıldı: {out.as_posix()} ({page.width}x{page.height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
