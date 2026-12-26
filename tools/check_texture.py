"""Bir doku setini doku kalitesi eşikleriyle denetler (Kapı 4'ün girişi).

Kullanım:
  python check_texture.py "<doku seti klasörü>" --genislik-m <gerçek genişlik, metre>
                          --plan yakin|orta|uzak [--gereken <px/m>]
                          [--harita renk="<dosya>" normal="<dosya>" ...] [--json]

Klasör tek bir malzemenin haritalarını içerir; birden çok malzeme varsa ölçülmez.
Haritanın türü dosya adının son parçasından okunur (Poliigon, Megascans ve benzeri
adlar); malzeme adındaki "metal", "rough", "color", "gloss" sözcükleri türü
belirlemez. Tanınmayan dosya --harita ile elle eşlenir. Türler: renk, normal,
puruzluluk, yukseklik, metal, ao, gloss; paketli haritalar: orm, arm, ord, rma.

Denetlenenler:
  harita seti    renk, normal, pürüzlülük zorunlu; yakın planda yükseklik de.
                 Tek renk (boş) normal haritası yok sayılır
  yoğunluk       metre başına piksel: yakın 2000, orta 1000, uzak 500. --gereken
                 (kameradan hesaplanan) daha büyükse o geçerlidir; tablo tabandır
  boyut uyumu    normal ve pürüzlülük, renk haritasının en az yarısı genişlikte
  fizik aralığı  renk haritasının en açık yüzde 1'i en çok 243; 231 üstü uyarı
                 (231 = doğrusal 0,8). Metalde üst sınır yalnızca uyarıdır
  yalnızca uyarı benzemeyen ya da boş harita, parlaklık haritası, çok koyu renk
                 (ortanca 20 altı), netlik, dikiş, kayıplı biçim (jpg, webp)

Bu betiğin ölçemediği: renk haritasına gömülü gölge ya da parlama ve büyütülmüş
doku. Bunlara nötr muayene ışığında ve gerçek boyutta bir parçada gözle bakın.

Çıkış kodu: 0 = geçti, 1 = kaldı, 2 = ölçülemedi (dosya, komut ya da bilgi eksik).
"""
import argparse
import json
import math
import re
import sys
import warnings
from collections import namedtuple
from functools import lru_cache
from pathlib import Path


def unmeasured(reason):
    """Ölçüm yapılamadı: deneme sayılmaz, dosya ya da komut düzeltilir. Çıkış 2."""
    sys.stdout.reconfigure(encoding="utf-8")
    if "--json" in sys.argv:
        print(json.dumps({"sonuc": "olculemedi", "neden": reason}, ensure_ascii=False))
    else:
        print(f"ÖLÇÜLEMEDİ: {reason}")
    return 2


try:
    import numpy as np
    from PIL import Image, ImageStat
except ImportError as e:
    sys.exit(unmeasured(f"Python kitaplığı eksik: {e.name}. Kur: python -m pip install numpy pillow"))

warnings.filterwarnings("ignore")  # Pillow'un İngilizce uyarıları çıktıya karışmasın
Image.MAX_IMAGE_PIXELS = None
LOSSY = {".jpg", ".jpeg", ".jpe", ".jfif", ".webp"}
EXTS = LOSSY | {".png", ".tif", ".tiff", ".tga", ".bmp", ".exr"}
UNREADABLE = {".psd", ".psb", ".dds", ".jp2", ".hdr", ".tx", ".avif", ".heic", ".gif"}
DENSITY = {"yakin": 2000, "orta": 1000, "uzak": 500}
LABELS = {"renk": "renk", "normal": "normal", "puruzluluk": "pürüzlülük",
          "yukseklik": "yükseklik", "metal": "metal", "ao": "çevre gölgesi"}
# Paketli haritaların kanalları, sırayla kırmızı, yeşil, mavi.
PACKED = {"orm": ("ao", "puruzluluk", "metal"), "arm": ("ao", "puruzluluk", "metal"),
          "ord": ("ao", "puruzluluk", "yukseklik"), "rma": ("puruzluluk", "metal", "ao")}
# Adın neresinde geçerse geçsin tür sayılan parçalar; sondan başa aranır.
WORDS = {word: kind for kind, words in {
    "renk": "basecolor albedo diffuse diff col", "normal": "normal norm nrm nor",
    "puruzluluk": "roughness rgh", "gloss": "glossiness", "yukseklik": "displacement height disp",
    "metal": "metalness metallic", "ao": "ambientocclusion occlusion ao",
}.items() for word in words.split()}
# Malzeme adında da geçebilen sözcükler: son parça olmalı, aynı malzemenin başka haritası da bulunmalı.
NAME_WORDS = {"color": "renk", "rough": "puruzluluk", "metal": "metal", "gloss": "gloss"}
# Yalnızca son parçaysa tür sayılanlar: kısa ekler, paketli haritalar ve yukarıdaki sözcükler.
LAST = {"d": "renk", "bc": "renk", "b": "renk", "c": "renk", "n": "normal", "r": "puruzluluk", "h": "yukseklik",
        "m": "metal", "orm": "orm", "arm": "arm", "ord": "ord", "ordp": "ord", "rma": "rma", **NAME_WORDS}
# Birkaç sözcükten oluşan tür adları tek parçaya iner.
LONG_NAMES = {r"(ambient[_\-. ]?)?occlusion[_\-. ]?roughness[_\-. ]?metal(lic|ness)?": "_orm",
              r"metallicroughness": "_orm",  # glTF: yeşil pürüzlülük, mavi metal
              r"(base|diffuse|albedo)[_\-. ]?color": "_basecolor", r"ambient[_\-. ]occlusion": "_ao"}
# Parça sınırı: ayraç, küçükten BüyükHarfe geçiş (BrickNormal), sözcüğe bitişik sayı (NRM16).
BORDER = re.compile(r"[_\-. ()]+|(?<=[a-zçğıöşü])(?=[A-ZÇĞİÖŞÜ])|(?<=[^\W\d_]{3})(?=\d)")
SIZE = re.compile(r"\d+k|\d+x\d+|512|1024|2048|4096|8192|16384|png|jpe?g|tiff?|exr")
# material: türden önceki parçalar (malzeme adı); whole: adın tamamı. İkisi de ayraçsız ve küçük harfli.
Reading = namedtuple("Reading", "kind word material whole")


class Unmeasured(Exception):
    pass


def num(value, spec=".0f"):
    return format(value, spec).replace(".", ",")


def read_name(name):
    """Dosya adından haritanın türü (tanınmazsa None) ve malzeme adı."""
    stem = Path(name).stem
    for pattern, short in LONG_NAMES.items():
        stem = re.sub(pattern, short, stem, flags=re.I)
    parts = [part.lower().removesuffix("map") for part in BORDER.split(stem)]
    parts = [part for part in parts if part and not SIZE.fullmatch(part)]
    whole = "".join(parts)
    while parts and parts[-1].isdigit():
        parts.pop()
    # Poliigon'un sondaki iş akışı eki (Name_COL_4K_METALNESS) tür değildir.
    if len(parts) > 1 and parts[-1] in ("metalness", "specular") and (
            any(p in WORDS or p in PACKED for p in parts[:-1]) or parts[-2] in set(LAST) - {"rough", "metal"}):
        parts.pop()
    # Tür adından sonraki tek harf değişkedir (Brick_Normal_B).
    if len(parts) > 1 and len(parts[-1]) == 1 and parts[-2] in WORDS:
        parts.pop()
    if parts and parts[-1] in LAST:
        return Reading(LAST[parts[-1]], parts[-1], "".join(parts[:-1]), whole)
    for i in reversed(range(len(parts))):
        if parts[i] in WORDS:
            return Reading(WORDS[parts[i]], parts[i], "".join(parts[:i]), whole)
    return Reading(None, None, "", whole)


def recognize(files):
    """{dosya: Reading}. Türü yalnızca malzeme adından gelen dosya (önizleme gibi) tanınmamış sayılır."""
    readings = {f: read_name(f.name) for f in files}
    result = {}
    for f, r in readings.items():
        others = [o for g, o in readings.items() if g != f and o.kind]
        # Stucco_Rough.jpg önizlemesi: "rough", öteki dosyalardaki malzeme adının (Stucco_Rough_COL) parçası.
        in_material = any(len(o.material) > len(r.material) and r.whole.startswith(o.material) for o in others)
        alone = r.word in NAME_WORDS and (others or r.kind != "renk") and all(o.material != r.material for o in others)
        bump = r.word == "b" and any(o.kind == "renk" and o.word != "b" for o in others)  # _d varken _b kabartmadır
        result[f] = Reading(None, None, "", r.whole) if in_material or alone or bump else r
    return result


def is_exr(path):
    return path.suffix.lower() == ".exr"


def broken(path):
    return Unmeasured(f"{path.name} açılamadı: bozuk ya da desteklenmeyen biçim. "
                      "Yeniden indir ya da PNG olarak dışa aktar")


@lru_cache(maxsize=1)
def load(path):
    """Görseli 8 bit RGB açar. 16 bit gri ve kayan noktalı görseli Pillow kırptığı için elle indirir."""
    try:
        im = Image.open(path)
        if im.mode[0] in "IF":
            a = np.asarray(im, dtype=np.float32)
            if not np.isfinite(a).all():
                raise ValueError
            a = a * (255 / max(1, a.max()) if im.mode == "F" else 1 / 257)
            im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        return im.convert("RGB")
    except Exception:
        raise broken(path) from None


def named_width(path):
    """Addaki 4K gibi ekin söylediği genişlik; yoksa 0."""
    size = re.search(r"(\d+)k(?![a-z])", path.stem, re.I)
    return int(size[1]) * 1024 if size else 0


def width(path):
    if is_exr(path):
        return named_width(path)
    try:
        with Image.open(path) as im:
            return im.width
    except Exception:
        raise broken(path) from None


def inspect(path, channel):
    """(boyut, en küçük ve en büyük değerler, ortalamalar); paketli haritada yalnızca ilgili kanal. EXR'de None."""
    if is_exr(path):
        with path.open("rb") as f:
            if f.read(4) != b"\x76\x2f\x31\x01":  # EXR imzası
                raise broken(path)
        return None
    im = load(path)
    stat = ImageStat.Stat(im if channel is None else im.getchannel(channel))
    return im.size, stat.extrema, stat.mean


def sharpness(im):
    """İnce ayrıntı enerjisi: görüntü ile yarı çözünürlükten geri büyütülmüş hali arasındaki fark."""
    w, h = min(im.width, 1024), min(im.height, 1024)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    crop = im.convert("L").crop((x, y, x + w, y + h))
    small = crop.resize((max(1, w // 2), max(1, h // 2)), Image.BILINEAR).resize(crop.size, Image.BILINEAR)
    a = np.asarray(crop, dtype=np.float32) / 255
    b = np.asarray(small, dtype=np.float32) / 255
    return float(np.abs(a - b).mean())


def seam(im):
    """Karşı kenarlar arasındaki fark / komşu sütunlar arasındaki olağan fark."""
    a = np.asarray(im.resize((512, 512), Image.BILINEAR).convert("L"), dtype=np.float32) / 255
    inner_x = np.abs(np.diff(a, axis=1)).mean()
    inner_y = np.abs(np.diff(a, axis=0)).mean()
    edge_x = np.abs(a[:, 0] - a[:, -1]).mean()
    edge_y = np.abs(a[0, :] - a[-1, :]).mean()
    return float(edge_x / max(inner_x, 1e-4)), float(edge_y / max(inner_y, 1e-4))


def read_files(folder, pairs, add):
    """Tür başına tek dosya {tür: dosya} ve kullanılamayanlar: tanınmayan, okunamayan, alt klasörde duran."""
    kinds, manual = [*LABELS, "gloss", *PACKED], {}
    for pair in pairs:  # --harita: tür ve dosya elle eşlenir, adına bakılmaz
        kind, _, name = pair.partition("=")
        if kind not in kinds or not name:
            raise Unmeasured(f'--harita anlaşılmadı: {pair}. tür="dosya" yaz; türler: {", ".join(kinds)}')
        if not (folder / name).is_file():
            raise Unmeasured(f"--harita dosyası bulunamadı: {name}. Dosya adını kontrol et")
        manual[kind] = (folder / name).resolve()

    def images(pattern, extensions):  # noktayla başlayanlar Mac'in yan dosyalarıdır
        return sorted(f for f in folder.glob(pattern)
                      if f.is_file() and f.suffix.lower() in extensions and not f.name.startswith("."))

    found, materials = {}, {}
    rest = {"unknown": [], "unreadable": [f.name for f in images("*", UNREADABLE)],
            "nested": sorted({f.parent.name for f in images("*/*", EXTS)})}
    for f, r in recognize(images("*", EXTS)).items():
        if f.resolve() in manual.values() or r.kind in manual:
            continue
        if r.kind:
            found.setdefault(r.kind, []).append(f)
            if r.material and not r.material.isdigit() and r.kind != "ao":  # 01_COL, 02_NRM yalnızca sıradır
                materials.setdefault(r.material, f.name)
        else:
            rest["unknown"].append(f.name)
    if len(materials) > 1:
        names = list(materials.values())
        raise Unmeasured(f"klasörde birden çok malzeme var: {', '.join(names[:3])}"
                         f"{f' ve {len(names) - 3} malzeme daha' if len(names) > 3 else ''}. "
                         "Her malzemeyi ayrı klasöre koy; hepsi aynı malzemeninse --harita ile elle eşle")
    if not (found or manual or rest["unknown"] or rest["unreadable"]):
        hint = f"Görseller alt klasörde: {', '.join(rest['nested'])}; onu ver" if rest["nested"] else (
            "Haritaların doğrudan bulunduğu klasörü ver")
        raise Unmeasured(f"klasörde görsel dosya yok: {folder}. {hint}")

    chosen = dict(manual)
    for kind, group in found.items():
        # EXR, okunabilen dosyaların hepsinden büyükse seçilir; renkte hiç seçilmez, çünkü ölçüm ondan yapılır.
        largest = max((max(width(f), named_width(f)) for f in group if not is_exr(f)), default=0)
        group = [f for f in group if not is_exr(f) or (kind != "renk" and named_width(f) > largest)] or group
        # En büyüğü; eşitse Unreal'in yönündeki (DX) normal, sonra dosya boyu büyük olan.
        best = chosen[kind] = max(group, key=lambda f: (
            width(f), bool(re.search("dx|directx", f.stem, re.I)), f.stat().st_size))
        if len(found[kind]) > 1:
            others = ", ".join(f.name for f in found[kind] if f != best)
            size = "en büyüğü" if len(group) == len(found[kind]) else "okunabilen en büyüğü"
            add("dosya seçimi", "bilgi", f"{LABELS.get(kind, kind)}: {size} {best.name} (öteki: {others})")
    return chosen, rest


def assign_maps(chosen, add):
    """{harita: (dosya, kanal)}. Ayrı dosya paketliden, pürüzlülük parlaklık haritasından önce gelir."""
    maps = {kind: (chosen[kind], None) for kind in LABELS if kind in chosen}
    for pack in PACKED:
        for channel, kind in enumerate(PACKED[pack] if pack in chosen else ()):
            maps.setdefault(kind, (chosen[pack], channel))
    if "gloss" in chosen and "puruzluluk" not in maps:
        maps["puruzluluk"] = (chosen["gloss"], None)
        add("içerik", "uyari", f"{chosen['gloss'].name}: parlaklık haritası; Unreal'de ters çevrilecek")
    return maps


def check_set(maps, info, rest, plan, add):
    """Zorunlu haritalar var mı, içleri dolu mu."""
    def single_color(kind):
        return kind in info and all(hi - lo <= 2 for lo, hi in info[kind][1])

    empty = ""
    if single_color("normal"):
        empty = f" ({maps.pop('normal')[0].name} tek renk, boş)"
        info.pop("normal")
    need = ["renk", "normal", "puruzluluk"] + (["yukseklik"] if plan == "yakin" else [])
    missing = [kind for kind in need if kind not in maps]
    names = "eksik harita: " + ", ".join(LABELS[kind] for kind in missing) + empty
    unused = rest["unknown"] + rest["unreadable"]
    if missing and (unused or rest["nested"]):
        steps = []
        if rest["nested"]:
            steps.append(f"alt klasörde görsel var: {', '.join(rest['nested'])}. Haritalar oradaysa o klasörü ver")
        if rest["unknown"]:
            steps.append(f"tanınmayan dosya: {', '.join(rest['unknown'])}. Tanınmadı, elle eşle: --harita "
                         + " ".join(f'{kind}="<dosya>"' for kind in missing)
                         + (" (parlaklık haritasıysa gloss=, paketliyse orm=, arm=, ord= ya da rma=)"
                            if "puruzluluk" in missing else ""))
        if rest["unreadable"]:
            steps.append(f"okunamayan biçim: {', '.join(rest['unreadable'])}. PNG ya da TIF olarak dışa aktar")
        raise Unmeasured(f"{names}; {'; '.join(steps)}. Hiçbiri o harita değilse set eksiktir, başka set ara")
    add("harita seti", "kaldi" if missing else "gecti", names if missing else
        ", ".join(f"{LABELS[kind]} ({path.name})" for kind, (path, _) in maps.items()))
    if unused:
        add("harita seti", "bilgi", "tanınmayan dosya, denetlenmedi: " + ", ".join(unused))

    if "normal" in info:
        r, g, b = info["normal"][2]
        if b < max(r, g) + 30:  # denemede normal haritada fark en az 34, 117 fotoğrafın 115'inde 30'un altında
            add("içerik", "uyari", f"{maps['normal'][0].name} normal haritasına benzemiyor (mavi kanal baskın değil)")
    for kind in ("renk", "puruzluluk", "yukseklik"):
        if single_color(kind):
            add("içerik", "uyari", f"{LABELS[kind]}: boş harita, tek renk ({maps[kind][0].name})")
    unread = [LABELS[kind] for kind in maps if kind not in info]
    if unread:
        add("içerik", "bilgi", f"{', '.join(unread)}: EXR, içerik okunmadı")
    lossy = [LABELS[kind] for kind in ("normal", "puruzluluk", "yukseklik")
             if kind in maps and maps[kind][0].suffix.lower() in LOSSY]
    add("biçim", "uyari" if lossy else "gecti",
        "kayıplı biçim (jpg, webp): " + ", ".join(lossy) if lossy else "veri haritaları kayıpsız")


def check_color(im, maps, info, args, add):
    """Renk haritasına dayanan denetimler: yoğunluk, boyut uyumu, fizik aralığı, netlik, dikiş."""
    limit, source = DENSITY[args.plan], f"plan: {args.plan}"
    if args.gereken:
        source += f" {limit}, --gereken {num(args.gereken)}; büyüğü geçerli"
        limit = max(limit, args.gereken)
    density = im.width / args.genislik_m
    add("yoğunluk", "gecti" if density >= limit else "kaldi",
        f"{im.width} px / {num(args.genislik_m, 'g')} m = {num(density)} px/m (eşik {num(limit)}; {source})")

    sizes = {kind: size for kind, (size, *_) in info.items()}
    small = [LABELS[kind] for kind in ("normal", "puruzluluk") if kind in sizes and sizes[kind][0] < im.width / 2]
    listing = ", ".join(f"{LABELS[kind]} {w}x{h}" for kind, (w, h) in sizes.items())
    if small:
        listing = f"renk haritasının yarısından küçük: {', '.join(small)} ({listing})"
    add("boyut uyumu", "kaldi" if small else "gecti" if len(set(sizes.values())) == 1 else "uyari", listing)

    # Tam boyda: küçültmek en açık pikselleri ortalar, fazla beyaz yüzey sınırın altında görünür.
    counts = np.cumsum(im.convert("L", (0.2126, 0.7152, 0.0722, 0)).histogram())
    middle, top = (int(np.searchsorted(counts, counts[-1] * share)) for share in (0.5, 0.99))
    # Metal olmayan setin metal haritası siyahtır (JPEG paketlide ortalaması 16'ya çıkabilir); o muaf tutulmaz.
    metal = "metal" in maps and ("metal" not in info or max(info["metal"][2]) > 25)
    result, note = "gecti", ""
    if top > 231:
        result = "kaldi" if top > 243 and not metal else "uyari"
        note = ("; metal, üst sınır yalnızca uyarı" if metal and "metal" in info else
                "; metal haritası okunamadı, malzeme metal değilse fazla beyaz" if metal and top > 243 else
                "; fazla beyaz" if top > 243 else "; malzemede kısılarak düzelir")
    if middle < 20:
        result = "kaldi" if result == "kaldi" else "uyari"
        note += "; çok koyu, malzeme gerçekten bu kadar koyu mu bak"
    add("fizik aralığı", result, f"ortanca {middle}, en açık yüzde 1: {top} (231 üstü uyarı, 243 üstü kalır){note}")

    detail = sharpness(im)
    blurry = detail < 0.004
    add("netlik", "uyari" if blurry else "gecti", f"ince ayrıntı enerjisi {num(detail, '.4f')} (eşik 0,004)" + (
        "; bulanık, büyütülmüş ya da doğal olarak düz olabilir; gerçek boyutta bir parçaya bak" if blurry else ""))

    sx, sy = seam(im)
    add("dikiş", "uyari" if max(sx, sy) > 3 else "gecti",
        f"kenar farkı / olağan fark: yatay {num(sx, '.1f')}, düşey {num(sy, '.1f')} (3 üstü: ek yeri görünebilir)")


def positive(text, reason):
    """Metni artı sayıya çevirir; ondalık nokta da virgül de olur."""
    try:
        value = float((text or "").replace(",", "."))
    except ValueError:
        value = 0
    if not (value > 0 and math.isfinite(value)):
        raise Unmeasured(reason)
    return value


def check(args, extra):
    # PowerShell'de "C:\Doku\" diye yazılan yolun kapanış tırnağı yolun içinde kalır, komutun kalanını da yutar.
    given = args.klasor.strip(" \"'")
    folder = Path(given)
    if '"' in given:
        raise Unmeasured("yolun sonundaki ters bölü komutu bozdu. Klasör yolunu sondaki ters bölü olmadan yaz")
    if extra:
        raise Unmeasured(f"komutun şu bölümü anlaşılmadı: {' '.join(extra)}. Boşluklu yolu tırnak içine al")
    if not (given and folder.is_dir()):
        raise Unmeasured(f"klasör bulunamadı: {given or 'yol boş'}. Yolu kontrol et")
    if args.plan not in DENSITY:
        raise Unmeasured(f"--plan anlaşılmadı: {args.plan}. Şunlardan biri olmalı: {', '.join(DENSITY)}")
    args.genislik_m = positive(args.genislik_m, "--genislik-m yok ya da geçersiz (metre, örnek 2.5). Gerçek genişliği "
                               "ürün sayfasından oku; ölçüsü bilinmeyen doku sahneye girmez")
    if args.gereken is not None:
        args.gereken = positive(args.gereken, "--gereken geçersiz. Piksel/metre olarak bir sayı yaz, örnek 3500")
    checks = []

    def add(name, result, detail):
        checks.append({"kontrol": name, "sonuc": result, "ayrinti": detail})

    chosen, rest = read_files(folder, args.harita, add)
    maps = assign_maps(chosen, add)
    info = {kind: data for kind, entry in maps.items() if (data := inspect(*entry))}
    if "renk" in maps and "renk" not in info:
        raise Unmeasured(f"renk haritası EXR, okunamıyor: {maps['renk'][0].name}. PNG ya da TIF olarak dışa aktar")
    check_set(maps, info, rest, args.plan, add)
    if "renk" in maps:
        check_color(load(maps["renk"][0]), maps, info, args, add)
    return {"klasor": str(folder), "plan": args.plan,
            "sonuc": "kaldi" if any(c["sonuc"] == "kaldi" for c in checks) else "gecti",
            "haritalar": {kind: path.name for kind, (path, _) in maps.items()}, "kontroller": checks}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.error = lambda message: sys.exit(unmeasured(
        "komut eksik: klasör yolu ya da bir seçeneğin değeri yok. Klasörü en başa yaz; örnek için --help"))
    ap.add_argument("klasor")
    ap.add_argument("--genislik-m", help="dokunun kapladığı gerçek genişlik (metre)")
    ap.add_argument("--plan", default="yakin", help="yakin, orta ya da uzak")
    ap.add_argument("--gereken", help="kameradan hesaplanan yoğunluk (px/m); tablodan büyükse geçerlidir")
    ap.add_argument("--harita", nargs="+", action="extend", default=[], metavar="TÜR=DOSYA", help="elle eşleme")
    ap.add_argument("--json", action="store_true")
    args, extra = ap.parse_known_args()
    try:
        result = check(args, extra)
    except Unmeasured as e:
        return unmeasured(str(e))
    except Exception as e:
        return unmeasured(f"beklenmeyen hata: {type(e).__name__}: {e}. Dosyaları ve komutu kontrol et")

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
    else:
        marks = {"gecti": "GEÇTİ", "kaldi": "KALDI", "uyari": "UYARI", "bilgi": "BİLGİ"}
        print(f"{Path(result['klasor']).resolve().name}  (plan: {args.plan})")
        for c in result["kontroller"]:
            print(f"  [{marks[c['sonuc']]}] {c['kontrol']}: {c['ayrinti']}")
        print(f"  SONUÇ: {marks[result['sonuc']]}")
    return 1 if result["sonuc"] == "kaldi" else 0


if __name__ == "__main__":
    sys.exit(main())
