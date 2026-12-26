"""İşlenmiş kareyi ana kareyle karşılaştırır, binayı ana kareden geri koyar; plan ile sahnenin köşelerini ölçer.

Kullanım:
  A) python overlay_check.py "<ana>" "<işlenmiş>" "<bindirme.png>" --maske "<bina maskesi>"
         --geri-bindir "<sonuç.png>" [--zemin-maske "<yol ve sert zemin maskesi>"] [--esik 0.85] [--json]
  B) python overlay_check.py "<ana>" "<işlenmiş>" "<bindirme.png>"
  C) python overlay_check.py "<plan ya da eski render>" "<sahne görüntüsü>" "<bindirme.png>" --yalniz-gorsel
  D) python overlay_check.py --koseler "<noktalar.csv>" [--tolerans-cm 5 | --tolerans-yuzde 0.5]
         [--eksen unreal|ayni] [--json]

A) Kapı 14, basamak 2 ve 3. Maske siyah-beyazdır: bina beyaz, gerisi siyah.
   Önce kadraj denetlenir: maske içindeki çizgilerin örtüşme puanı eşiğin altındaysa KALDI, geri koyma yapılmaz.
   Sonra maskenin içi ana kareden aynen geri konur; yumuşak geçiş yalnızca maskenin dışına doğrudur.
   Yazılan dosya yeniden açılır: maske içindeki en büyük piksel farkı 0 ise GEÇTİ.
   Maskenin dışında çizgisi tutmayan yerler kutuyla işaretlenir; kapıyı kapatmaz, gözle bakılır. Ana karede
   boş olan yerde binaya bitişik yeni çizgi (eklenmiş kat, çıkma) ayrıca uyarı olur. --zemin-maske verilirse
   yalnızca zemin ve binaya bitişik yerler listelenir, gerisinin sayısı yazılır.
B) Maske yoksa binanın değişmediği ölçülemez: kutular gözle bakılacak listedir, sonuç hiçbir zaman GEÇTİ olmaz.
C) Vaziyet planı ve eski render için: yalnızca bakılacak görsel, karar yok.
D) Kapı 1, 3 ve 6. CSV başlığı: nokta;plan_x;plan_y;sahne_x;sahne_y. Birim metre, ondalık nokta ya da virgül,
   en az 4 nokta. Sahne plana döndürülüp ötelenerek oturtulur (ölçeklenmez), her köşenin farkı yazılır.
   --eksen unreal: sahne koordinatı Unreal'de okunduğu gibi (sol elli eksen); ayni: planla aynı yönlü eksen.

Bindirme görselinde ilk görüntünün çizgileri kırmızı, ikincininki camgöbeğidir. Örtüşen çizgi beyaza yakın
görünür; kırmızı kalan çizgi kaybolmuş ya da kaymış, camgöbeği kalan çizgi yenidir. Sarı kutu: bakılacak yer.
Çıktılar .png olur. Var olan dosyanın üzerine yazılmaz, -2 ekli ada geçilir.

Çıkış kodu: 0 = geçti (C'de görsel üretildi), 1 = kaldı, 2 = ölçülemedi, 3 = yargılanmadı (kararı göz verir).
"""
import argparse
import csv
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # skill klasörü; proje çıktısı buraya yazılmaz
EXIT = {"gecti": 0, "bilgi": 0, "kaldi": 1, "olculemedi": 2, "yargilanmadi": 3}
COLUMNS = ["nokta", "plan_x", "plan_y", "sahne_x", "sahne_y"]
WORK = 1024    # karşılaştırma bu uzun kenarda yapılır
TILE = 32      # karo boyu; karolar yarı örtüşür
BIG = 256      # bundan uzun kutu ikiye bölünür, yoksa yer göstermez
MIN_EDGE = 12  # daha zayıf kenar çizgi değil, gren ya da düz renk geçişidir (gerçek fotoğraflarda ölçüldü)

# argparse'ın kullanıcıya görünen metinleri; burada olmayan metin İngilizce kalır.
ARGPARSE = {
    "usage: ": "kullanım: ", "positional arguments": "girdiler", "options": "seçenekler",
    "show this help message and exit": "bu açıklamayı gösterir",
    "unrecognized arguments: %s": "tanınmayan ya da fazla: %s",
    "argument %(argument_name)s: %(message)s": "%(argument_name)s: %(message)s",
    "expected one argument": "ardından bir değer yazılmalı",
    "invalid %(type)s value: %(value)r": "sayı değil: %(value)r",
    "invalid choice: %(value)r (choose from %(choices)s)": "geçersiz: %(value)r, seçenekler: %(choices)s",
    "not allowed with argument %s": "%s ile birlikte kullanılamaz",
    "ignored explicit argument %r": "değer almaz, yazılan: %r",
    "ambiguous option: %(option)s could match %(matches)s": "%(option)s birden çok seçeneğe uyuyor: %(matches)s",
}
argparse._ = lambda text: ARGPARSE.get(text, text)


class NotMeasured(Exception):
    """Dosya, komut, kurulum ya da bilgi eksik; ileti olduğu gibi yazılır."""


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise NotMeasured(f"komut anlaşılmadı ({message}). Kullanım: python overlay_check.py --help")


def show(data, lines):
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(data, ensure_ascii=False, indent=1) if "--json" in sys.argv else "\n".join(lines))
    return EXIT[data["sonuc"]]


def fail(reason):
    reason = " ".join(str(reason).split())
    return show({"sonuc": "olculemedi", "neden": reason}, [f"ÖLÇÜLEMEDİ: {reason}"])


try:
    import numpy as np
    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps
except ImportError as e:
    sys.exit(fail(f"Python kitaplığı açılamadı ({e}). Kur: python -m pip install numpy pillow"))
Image.MAX_IMAGE_PIXELS = None


def num(v, digits=2):
    return f"{v:.{digits}f}".replace(".", ",")


def warn(data, lines, text):
    data.setdefault("uyarilar", []).append(text)
    lines.append(f"UYARI: {text}")


# --- Dosyalar ---

def load(path, background="white"):
    """Görseli RGB ve dik açar (fotoğrafın dönüş bilgisi uygulanır); saydam alanı zemin rengine bindirir."""
    if not Path(path).is_file():
        raise NotMeasured(f"dosya bulunamadı: {path}. Yolu kontrol et")
    try:
        im = Image.open(path)
        im.load()
        profile = im.info.get("icc_profile")
        im = ImageOps.exif_transpose(im)
    except Exception:
        raise NotMeasured(f"görsel açılamadı: {path}. Dosya bozuk ya da biçimi desteklenmiyor; PNG olarak yeniden kaydet")
    if im.mode[0] in "IF":
        raise NotMeasured(f"16 bit gri ya da kayan noktalı görsel doğru okunamaz: {path}. 8 bit PNG olarak yeniden kaydet")
    if im.has_transparency_data:
        im = im.convert("RGBA")
        if im.getextrema()[3][1] == 0:
            raise NotMeasured(f"görsel tümüyle saydam: {path}. Saydamlık (alfa kanalı) olmadan yeniden kaydet")
        im = Image.alpha_composite(Image.new("RGBA", im.size, background), im)
    im = im.convert("RGB")
    im.info = {"icc_profile": profile}
    return im


def ratio_problem(src, im, name):
    """En-boy oranı ana kareden %1'den fazla ayrılıyorsa iki oranı yazan metin, yoksa boş."""
    a, b = src.width / src.height, im.width / im.height
    if max(a, b) / min(a, b) <= 1.01:
        return ""
    return f"en-boy oranı farklı: ana {num(a, 3)} ({src.width}x{src.height}), {name} {num(b, 3)} ({im.width}x{im.height})"


def load_mask(path, src, name):
    """Siyah-beyaz maskeyi denetler; ana karenin boyutunda, beyazı 255 olan L görüntü döndürür."""
    im = load(path, "black")
    if problem := ratio_problem(src, im, name):
        raise NotMeasured(f"{problem}. Maske ana kareyle aynı kadrajdan çıkmalı")
    a = np.asarray(im)
    if (a.max(2) - a.min(2) > 10).any():
        raise NotMeasured(f"{name} siyah-beyaz değil: renkli piksel var. Yalnızca istenen alanı beyaz, gerisini siyah yap")
    gray = float(((a[..., 0] > 12) & (a[..., 0] < 243)).mean())
    if gray > 0.05:
        raise NotMeasured(f"{name} siyah-beyaz değil: ara gri tonların payı %{num(gray * 100, 1)}, en çok %5 olabilir. Keskin kenarlı maske ver")
    mask = im.convert("L").resize(src.size, Image.BILINEAR).point(lambda v: 255 if v > 127 else 0)
    if not mask.getbbox():
        raise NotMeasured(f"{name} boş: beyaz alan yok. Maskeyi yeniden üret")
    return mask


def output_path(path, inputs):
    """Çıktı yolunu denetler: yalnızca .png; skill klasörüne ve girdi dosyasının üzerine yazılmaz."""
    p = Path(path).resolve()
    if p.suffix.lower() != ".png":
        raise NotMeasured(f"çıktı yalnızca .png olabilir (kayıplı biçim binayı değiştirir), verilen ad: {p.name}. Uzantıyı .png yap")
    if p.is_relative_to(ROOT):
        raise NotMeasured(f"çıktı skill klasörünün içinde: {p}. Proje klasörüne yaz")
    if p in [Path(i).resolve() for i in inputs]:
        raise NotMeasured(f"çıktı bir girdi dosyasının üzerine yazacaktı: {p}. Başka ad ver")
    return p


def save(im, path, **options):
    """Görseli yazar, yazdığı yolu döndürür. Var olan dosyanın yerine ek numaralı ada geçer."""
    free, n = path, 2
    while free.exists():
        free, n = path.with_name(f"{path.stem}-{n}{path.suffix}"), n + 1
    try:
        free.parent.mkdir(parents=True, exist_ok=True)
        im.save(free, **options)
    except (OSError, ValueError):
        raise NotMeasured(f"görsel yazılamadı: {free}. Dosya salt okunur ya da başka programda açık, ya da yol geçersiz; kapat ya da başka ad ver")
    return free


def written(title, path, wanted):
    return f"{title}: {path.as_posix()}" + ("" if path == wanted else " (var olan dosyanın üzerine yazılmadı)")


# --- Çizgi karşılaştırması ---

def edges(im, inside=None):
    """Güçlü çizgiler: kenar değeri en yüksek yüzde 10 (inside verilirse o alanın içinde)."""
    g = im.convert("L").filter(ImageFilter.GaussianBlur(1.0)).filter(ImageFilter.FIND_EDGES)
    a = np.pad(np.asarray(g, dtype=np.float32)[2:-2, 2:-2], 2)
    # Temiz çizimde piksellerin çoğu düzdür, yüzde 90'lık dilim 0 çıkar; alt sınır olmasa her piksel çizgi sayılır.
    return (a >= max(np.percentile(a if inside is None else a[inside], 90), MIN_EDGE)).astype(np.float32)


def soften(a, radius):
    im = Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius))
    return np.asarray(im, dtype=np.float32) / 255


def score(ea, eb, inside):
    """Çizgilerin örtüşme puanı: 1 tam örtüşme, 0 ilgisiz."""
    for e, name in ((ea, "ilk"), (eb, "ikinci")):
        if e[inside].sum() < 50:
            raise NotMeasured(f"{name} görüntünün bakılan alanında çizgi yok (boş ya da tek renk). Dosyayı ve maskeyi kontrol et")
    a, b = soften(ea, 2.0)[inside], soften(eb, 2.0)[inside]
    a, b = a - a.mean(), b - b.mean()
    return max(0.0, float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b))))


def shrink(area):
    """Alanı 4 piksel daraltır: bina ile gökyüzünün ortak sınır çizgisi iki yanda da sayılmasın."""
    im = Image.fromarray((area * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9))
    return np.asarray(im) > 0


def gradient(im):
    """Yumuşatılmış gradyan: çizginin yeri kalır, renk ve ışık farkının etkisi azalır."""
    gy, gx = np.gradient(np.asarray(im.convert("L").filter(ImageFilter.GaussianBlur(1.0)), dtype=np.float32))
    return soften(np.sqrt(np.hypot(gx, gy) / 181), 1.5)


def tile_sums(a):
    """Yarı örtüşmeli karoların toplamı."""
    s = TILE // 2
    a = np.pad(a.astype(np.float64), ((0, -a.shape[0] % s), (0, -a.shape[1] % s)))
    q = a.reshape(a.shape[0] // s, s, -1, s).sum((1, 3))
    return q[1:, 1:] + q[:-1, 1:] + q[1:, :-1] + q[:-1, :-1]


def changed_tiles(a, b, ea, eb, region):
    """Alanda tutmayan karolar: (ana karedeki çizgisi tutmayan, ana karede boşken yeni çizgi çıkan, bakılan karo sayısı)."""
    ga, gb, m = gradient(a), gradient(b), region.astype(np.float64)
    n = np.maximum(tile_sums(m), 1)
    ma, mb = tile_sums(m * ga) / n, tile_sums(m * gb) / n
    spread = (tile_sums(m * ga * ga) / n - ma ** 2) * (tile_sums(m * gb * gb) / n - mb ** 2)
    match = (tile_sums(m * ga * gb) / n - ma * mb) / np.sqrt(np.maximum(spread, 1e-12))
    # Alanın içinde en az çeyreği kalan ve %4'ü çizgi olan karolar; 0,5 altı tutmuyor (gerçek fotoğraflarda ölçüldü).
    lined, new = (tile_sums(m * e) / n >= 0.04 for e in (ea, eb))
    usable = n >= TILE ** 2 / 4
    differs = usable & (match < 0.5)
    return differs & lined, differs & new & ~lined, int((usable & lined).sum())


def split(tiles):
    """Karoların kutusu [sol, üst, sağ, alt]; BIG'den uzunsa ortasından ikiye bölünür."""
    ys, xs = zip(*tiles)
    box = [v * TILE // 2 for v in (min(xs), min(ys), max(xs) + 2, max(ys) + 2)]
    width, height = box[2] - box[0], box[3] - box[1]
    if max(width, height) <= BIG:
        return [box]
    axis = int(width >= height)
    middle = (box[1 - axis] + box[3 - axis]) / TILE - 1
    return split([t for t in tiles if t[axis] < middle]) + split([t for t in tiles if t[axis] >= middle])


def group(flags):
    """Bitişik karoları kutularda toplar, büyükten küçüğe."""
    left, boxes = {(int(y), int(x)) for y, x in zip(*np.nonzero(flags))}, []
    while left:
        stack, member = [left.pop()], []
        while stack:
            y, x = stack.pop()
            member.append((y, x))
            near = {(y + i, x + j) for i in (-1, 0, 1) for j in (-1, 0, 1)} & left
            left -= near
            stack += near
        boxes += split(member)
    return sorted(boxes, key=lambda b: (b[0] - b[2]) * (b[3] - b[1]))


def draw_overlay(path, a, ea, eb, boxes):
    base = np.asarray(a.convert("L"), dtype=np.float32) / 255 * 0.25
    red, cyan = np.clip(soften(ea, 2.0) * 1.5, 0, 1), np.clip(soften(eb, 2.0) * 1.5, 0, 1)
    out = np.clip(np.dstack([base + red, base + cyan, base + cyan]), 0, 1)
    im = Image.fromarray((out * 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    for i, (x0, y0, x1, y1) in enumerate(boxes, 1):
        d.rectangle((x0, y0, min(x1, im.width) - 1, min(y1, im.height) - 1), outline=(255, 210, 0), width=2)
        d.text((x0 + 5, y0 + 3), str(i), fill=(255, 210, 0))
    return save(im, path)


def restore(src, new, mask, path):
    """Maskenin içini ana kareden geri koyar; dosyayı yeniden açıp maske içindeki en büyük farkı ölçer."""
    # Bulanık maskenin iki katı, sınırda 1'den başlayıp dışarı doğru iki pikselde 0'a iner; maskenin içi tam 1 kalır.
    # Daha geniş geçişte ana karenin eski gökyüzü çatı kenarında hale bırakıyor.
    soft = mask.filter(ImageFilter.GaussianBlur(1)).point(lambda v: min(255, 2 * v))
    result = Image.composite(src, new.resize(src.size, Image.LANCZOS), ImageChops.lighter(mask, soft))
    free = save(result, path, icc_profile=src.info["icc_profile"])
    diff = np.asarray(ImageChops.difference(src, load(free)))
    return free, int(diff[np.asarray(mask) > 0].max())


def list_places(data, lines, kind, boxes, src):
    """Kutuları ana karenin piksellerine çevirip JSON alanına ve metne yazar; numaralar görseldekiyle aynıdır."""
    k, places = max(src.size) / WORK, data["kutular"]
    start = len(places) + 1
    for box in boxes:
        full = [min(round(v * k), end) for v, end in zip(box, src.size * 2)]
        places.append({"tur": kind, **dict(zip(("sol", "ust", "sag", "alt"), full))})
        if len(places) < start + 12:
            lines.append(f"  {len(places)}) {', '.join(map(str, full))}")
    if len(boxes) > 12:
        lines.append(f"  ve {len(boxes) - 12} küçük yer daha; hepsi görselde")


def check_outside(src, a, b, ea, eb, building, ground, data, lines):
    """Maskenin dışı: binaya eklenti, zemin ve geri kalan çevre. Kapıyı kapatmaz; kutuları döndürür."""
    where = "Sol, üst, sağ, alt; ana kare pikseli:"
    outside, on_ground = shrink(~building), []
    if ground:
        lines.append(f"Zemin maskesi payı: %{num(np.asarray(ground).mean() / 2.55, 1)}")
        area = np.asarray(ground.resize(a.size, Image.BOX)) > 127
        moved, new, seen = changed_tiles(a, b, ea, eb, outside & area)
        on_ground = group(moved | new)
        data["zemin"] = "uyari" if on_ground else "bilgi"
        if on_ground:
            warn(data, lines, f"yol, kaldırım ya da döşeme kaymış ya da üzerine bir şey eklenmiş olabilir, {len(on_ground)} yer. {where}")
            list_places(data, lines, "zemin", on_ground, src)
        else:
            lines.append("Zeminde çizgisi tutmayan yer yok" if seen else "Zeminde karşılaştırılacak çizgi yok; gözle bak")
        outside &= ~area

    moved, new, seen = changed_tiles(a, b, ea, eb, outside)
    near = soften(building, TILE / 4) > 0  # binaya bitişik şerit
    added, others = [], group(moved)
    for box in group(new):
        (added if near[box[1]:box[3], box[0]:box[2]].any() else others).append(box)
    if added:
        warn(data, lines, f"binaya bitişik {len(added)} yerde ana karede olmayan çizgi var; eklenmiş kat ya da çıkma olabilir "
                          f"(bulut ve ağaç da olabilir), gözle bak. {where}")
        list_places(data, lines, "eklenti", added, src)
    if ground:
        if others:
            lines.append(f"Zemin dışında {len(others)} yer daha tutmuyor; yenilenen gökyüzü ve bitkide olağandır. "
                         "Yerlerini görmek için --zemin-maske olmadan çalıştır")
        return on_ground + added
    if others:
        lines.append(f"Maske dışında çizgisi tutmayan {len(others)} yer var; yenilenen gökyüzü ve bitkide olağandır, "
                     f"yola ve kaldırıma gözle bak. {where}")
        list_places(data, lines, "cevre", others, src)
    elif not added:
        lines.append("Maske dışında çizgisi tutmayan yer yok" if seen else "Maske dışında karşılaştırılacak çizgi yok; gözle bak")
    return added + others


def check_frame(args, src, a, b, ea, eb, data, lines):
    """A kullanımı, geri koymadan önceki denetim: (bina maskesi, kadraj tutuyor mu, maske dışındaki kutular)."""
    mask = load_mask(args.maske, src, "bina maskesi")
    ground = load_mask(args.zemin_maske, src, "zemin maskesi") if args.zemin_maske else None  # hatası baştan çıksın
    white = np.asarray(mask) > 0
    data["maske_payi"] = round(float(white.mean()), 4)
    lines.append(f"Maske payı: %{num(data['maske_payi'] * 100, 1)} (beyaz alan bina sayılır)")
    if white[0].mean() > 0.5 or white.mean() > 0.95:
        warn(data, lines, "bina maskesi karenin üst kenarını ya da neredeyse tamamını kaplıyor; ters olabilir. "
                          "Beyaz alan bina değilse sonuç geçersizdir, maskeyi ters çevirip yinele")
    building = np.asarray(mask.resize(a.size, Image.BOX)) > 127
    if building.sum() < 100:
        raise NotMeasured("bina maskesi çok küçük: beyaz alan karenin binde birinden az. Maskeyi kontrol et")
    inside = shrink(building)
    if inside.sum() < 100:  # ince yapı
        inside = building

    ia, ib = edges(a, inside), edges(b, inside)
    points = score(ia, ib, inside)
    data.update(puan=round(points, 3), esik=args.esik)
    text = f"maske içi örtüşme puanı {num(points, 3)}, eşik {num(args.esik)}"
    if points < args.esik:
        lines.append(f"Kadraj tutmuyor: {text}. Yeniden üretmeden önce maskeye bak: beyaz alan bina olmalı")
        return mask, False, []
    lines.append(f"Kadraj tutuyor: {text} (binanın aynı kaldığını göstermez)")
    moved, new, _ = changed_tiles(a, b, ia, ib, inside)
    data["bina_degisen_yer"] = changed = len(group(moved | new))
    if changed:
        lines.append(f"İşlenmiş karede binanın {changed} yeri değişmiş{'ti; ana kareden geri kondu' if args.geri_bindir else ''}")

    return mask, True, check_outside(src, a, b, ea, eb, building, ground, data, lines)


def compare(args):
    """A, B ve C kullanımları: (JSON alanları, yazılacak satırlar)."""
    inputs = [p for p in (args.ana, args.islenmis, args.maske, args.zemin_maske) if p]
    overlay = output_path(args.bindirme, inputs)
    target = output_path(args.geri_bindir, inputs) if args.geri_bindir else None
    if target == overlay:
        raise NotMeasured("bindirme görseli ile sonuç aynı dosya olamaz. Ayrı ad ver")

    src, new = load(args.ana), load(args.islenmis)
    names = Path(args.ana).name, Path(args.islenmis).name
    data, boxes = {"ana": names[0], "islenmis": names[1], "kutular": []}, []
    lines = [f"İlk görüntü: {names[0]}, ikinci: {names[1]}" if args.yalniz_gorsel else f"Ana kare: {names[0]}, işlenmiş kare: {names[1]}"]
    problem = ratio_problem(src, new, "işlenmiş")
    if problem and not args.yalniz_gorsel:
        raise NotMeasured(f"{problem}. Kareyi germe ve elle kırpma; araçta ana karenin oranıyla yeniden üret")
    if problem:
        warn(data, lines, f"{problem}; ikinci görüntü birincinin boyutuna gerildi, bindirme yanıltır. Aynı oranda dışa aktar")
    elif new.size != src.size:
        lines.append(f"İkinci görüntü {new.width}x{new.height}; ana boyuta ({src.width}x{src.height}) getirildi")
    elif not args.yalniz_gorsel and src.tobytes() == new.tobytes():
        raise NotMeasured(f"ana kare ile işlenmiş kare piksel piksel aynı ({names[0]}, {names[1]}). Aynı görsel iki kez verilmiş; işlenmiş kareyi ver")

    k = WORK / max(src.size)
    size = (max(1, round(src.width * k)), max(1, round(src.height * k)))
    a, b = src.resize(size, Image.LANCZOS), new.resize(size, Image.LANCZOS)
    ea, eb = edges(a), edges(b)
    if args.maske:
        mask, ok, boxes = check_frame(args, src, a, b, ea, eb, data, lines)
        result, text = ("yargilanmadi", "SONUÇ: YARGILANMADI. Bina denetlenmedi; --geri-bindir ile geri koy") if ok else (
            "kaldi", "SONUÇ: KALDI. Kadraj kaymış, yeniden üret; geri koyma yapılmadı")
    else:
        everywhere = np.ones(ea.shape, bool)
        data["puan"] = round(score(ea, eb, everywhere), 3)
        lines.append(f"Örtüşme puanı: {num(data['puan'])} (yalnızca bilgi)")
        if args.yalniz_gorsel:
            result, text = "bilgi", "Karar verilmedi: bindirme görseline gözle bak. Çizim ile görüntü arasında puanın düşük çıkması olağandır"
        else:
            moved, new_lines, _ = changed_tiles(a, b, ea, eb, everywhere)
            boxes = group(moved) + group(new_lines)
            lines.append(f"Çizgisi tutmayan ya da yeni çizgi çıkan yer: {len(boxes)}" + (". Sol, üst, sağ, alt; ana kare pikseli:" if boxes else ""))
            list_places(data, lines, "cevre", boxes, src)
            result, text = "yargilanmadi", "SONUÇ: YARGILANMADI. GÖZLE KONTROL: binanın değişmediği ölçülemedi"

    path = draw_overlay(overlay, a, ea, eb, boxes)
    data["bindirme"] = path.as_posix()
    lines.append(written("Bindirme görseli", path, overlay))
    if target and result != "kaldi":
        path, difference = restore(src, new, mask, target)
        data.update(sonuc_karesi=path.as_posix(), en_buyuk_fark=difference)
        lines.append(written("Sonuç karesi", path, target))
        text = f"Maske içindeki en büyük piksel farkı {difference}"
        result, text = ("gecti", f"SONUÇ: GEÇTİ. {text}: maskedeki bina ana kareyle aynı") if difference == 0 else (
            "kaldi", f"SONUÇ: KALDI. {text}, 0 olmalı. Dosya bozuk yazılmış; yeniden çalıştır")
    if "uyarilar" in data:
        text += ". Yukarıdaki uyarıya bak"
    return {"sonuc": result, **data}, lines + [text]


# --- Köşe ölçümü ---

def read_points(path):
    """CSV'deki köşeler: (adlar, plan koordinatları, sahne koordinatları), metre."""
    if not Path(path).is_file():
        raise NotMeasured(f"dosya bulunamadı: {path}. Yolu kontrol et")
    raw = Path(path).read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:  # Türkçe Excel
        text = raw.decode("cp1254", "replace")
    rows = [[c.strip() for c in row[:5]] for row in csv.reader(text.splitlines(), delimiter=";")]
    rows = [row for row in rows if any(row)]
    if not rows or [c.lower() for c in rows[0]] != COLUMNS:
        raise NotMeasured(f"CSV başlığı '{';'.join(COLUMNS)}' olmalı. İlk satırı ve ayırıcıyı (noktalı virgül) düzelt")
    points = []
    for row in rows[1:]:
        try:
            point = [float(c.replace("−", "-").replace(",", ".")) for c in row[1:]]
        except ValueError:
            point = []
        if len(point) != 4 or not all(map(math.isfinite, point)):
            raise NotMeasured(f"CSV satırı anlaşılmadı: '{';'.join(row)}'. Bir ad ve metre cinsinden dört sayı yaz")
        points.append(point)
    points = np.array(points).reshape(-1, 4)
    plan, scene = points[:, :2], points[:, 2:]
    if min(len(np.unique(plan, axis=0)), len(np.unique(scene, axis=0))) < 4:
        raise NotMeasured(f"en az 4 ayrı nokta gerekir, dosyada {len(points)} satır var. Binanın dış köşelerinden nokta ekle")
    return [row[0] for row in rows[1:]], plan, scene


def fit(p, s):
    """Planı döndürerek sahneye oturtur: (dönüş matrisi, köşe farkları cm, ölçek oranı). İkisi de ortalaması 0."""
    u, stretch, vt = np.linalg.svd(p.T @ s)
    side = [1, round(float(np.linalg.det(u @ vt)))]  # aynalama değil, yalnızca döndürme
    turn = u @ np.diag(side) @ vt
    return turn, np.hypot(*(p @ turn - s).T) * 100, float(stretch @ side / (p ** 2).sum())


def measure_corners(args):
    """D kullanımı: her köşenin plan ile sahne arasındaki farkı."""
    names, plan, scene = read_points(args.koseler)
    longest, longest_scene = (max(float(np.hypot(*(points - q).T).max()) for q in points) for points in (plan, scene))
    limit = args.tolerans_cm if args.tolerans_yuzde is None else longest * args.tolerans_yuzde  # metrenin yüzdesi = cm
    if not limit > 0:
        raise NotMeasured("tolerans 0'dan büyük olmalı")
    p, s = plan - plan.mean(0), scene - scene.mean(0)
    if args.eksen == "unreal":  # Unreal'in y ekseni plana göre ters yöndedir
        s = s * [1, -1]
    straight, mirror = fit(p, s), fit(p, s * [1, -1])
    if max(straight[1].max(), mirror[1].max()) <= limit:
        raise NotMeasured("noktalar neredeyse tek doğru üzerinde, ayna ayırt edilemiyor. Binanın karşı kenarından da köşe ekle")
    mirrored = bool(straight[1].max() > limit and (mirror[1] ** 2).sum() < (straight[1] ** 2).sum())
    turn, gaps, scale = mirror if mirrored else straight  # aynaysa farklar ayna düzeltilmiş sayılarak yazılır
    gaps = gaps.round(1)
    angle = math.degrees(math.atan2(turn[0, 1], turn[0, 0]))
    worst = int(gaps.argmax())
    passed = bool(gaps[worst] <= limit)

    data = {"sonuc": "gecti" if passed and not mirrored else "kaldi",
            "noktalar": [{"nokta": n, "fark_cm": float(g), "sonuc": "gecti" if g <= limit else "kaldi"}
                         for n, g in zip(names, gaps)],
            "en_buyuk_fark_cm": float(gaps[worst]), "tolerans_cm": round(limit, 1),
            "donus_derece": round(angle, 2), "olcek_orani": round(scale, 4), "ayna": mirrored,
            "en_uzun_mesafe_m": round(longest, 2)}
    lines = [f"{'Nokta':<20} Fark (cm)" + ("   ayna düzeltilmiş sayılarak" if mirrored else "")]
    lines += [f"{n:<20} {num(g, 1):>9}{'' if g <= limit else '   tolerans dışı'}" for n, g in zip(names, gaps)]
    lines += [f"Dönüş: {num(abs(angle))}° (yukarıdan bakınca saat yönü{'nün tersine' if angle >= 0 else 'nde'})",
              f"Ölçek oranı: {num(scale, 4)} (1,0000 olmalı)",
              f"Köşeler arası en uzun mesafe: planda {num(longest, 1)} m, sahnede {num(longest_scene, 1)} m (yapıyla uyuşmuyorsa birim yanlış)"]
    text = f"En büyük fark {num(gaps[worst], 1)} cm ({names[worst]}), tolerans {num(limit, 1)} cm"
    if mirrored:
        lines += ["SONUÇ: KALDI. Sahne ayna görüntüsü: aktarımda bir eksen ters çevrilmiş ya da köşe adları karışmış", f"{text} (ayna düzeltilmiş sayılarak)"]
    else:
        lines.append(f"SONUÇ: {'GEÇTİ' if passed else 'KALDI'}. {text}")
        if passed and len(names) < 8:
            data["not"] = (f"{len(names)} köşeyle ölçüldü: tek bir köşe kaymışsa farkı olduğundan küçük görünür "
                           "(4 köşede yaklaşık yarısı). Varsa en az 8 köşe ver")
            lines.append(f"Not: {data['not']}")
    if not passed and scale > 0 and fit(p, (s * [1, -1] if mirrored else s) / scale)[1].max() <= limit:
        lines.append("Ölçek düzeltilse bütün köşeler tutuyor: sorun ölçekte ya da birimde (Unreal santimetre verir, CSV metre ister)")
    return data, lines


def run():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ana", nargs="?", help="ana kare (Unreal çıktısı); C'de plan ya da eski render")
    ap.add_argument("islenmis", nargs="?", help="işlenmiş kare; C'de sahne görüntüsü")
    ap.add_argument("bindirme", nargs="?", help="yazılacak bindirme görseli")
    ap.add_argument("--maske", help="bina maskesi")
    ap.add_argument("--geri-bindir", metavar="SONUÇ.PNG", help="binası geri konmuş kare buraya yazılır")
    ap.add_argument("--zemin-maske", help="yol, kaldırım ve sert zemin maskesi")
    ap.add_argument("--esik", type=float, default=0.85, help="kadraj için en düşük örtüşme puanı")
    ap.add_argument("--yalniz-gorsel", action="store_true")
    ap.add_argument("--koseler", metavar="NOKTALAR.CSV")
    tolerance = ap.add_mutually_exclusive_group()
    tolerance.add_argument("--tolerans-cm", type=float, default=5)
    tolerance.add_argument("--tolerans-yuzde", type=float, help="noktalar arası en uzun mesafenin yüzdesi")
    ap.add_argument("--eksen", choices=("unreal", "ayni"), default="unreal")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args([re.sub(r"^(\d+),(\d+)$", r"\1.\2", a) for a in sys.argv[1:]])  # ondalık virgül

    if args.koseler:
        if args.ana:
            ap.error("--koseler görüntü almaz")
        return measure_corners(args)
    if not args.bindirme:
        ap.error("üç dosya gerekir: ana kare, işlenmiş kare, bindirme.png")
    if args.yalniz_gorsel and (args.maske or args.zemin_maske or args.geri_bindir):
        ap.error("--yalniz-gorsel maskeyle birlikte kullanılmaz")
    if not args.maske and (args.zemin_maske or args.geri_bindir):
        ap.error("--geri-bindir ve --zemin-maske için --maske gerekir")
    if not 0 < args.esik < 1:
        ap.error("--esik 0 ile 1 arasında olmalı")
    return compare(args)


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # --help için
    try:
        return show(*run())
    except NotMeasured as e:
        return fail(e)
    except Exception as e:  # hata dökümü yerine tek satır
        return fail(f"beklenmeyen hata ({type(e).__name__}: {e}). Komutu ve dosyaları kontrol et")


if __name__ == "__main__":
    sys.exit(main())
