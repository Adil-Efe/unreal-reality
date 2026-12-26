"""Güneşin yönünü ve yüksekliğini hesaplar; bir hava profilinin o gün hangi saatlerde kurulabileceğini bulur.

Kullanım:
  python sun_position.py --enlem 37.87 --boylam 32.49 (--tarih 2026-07-15 | --mevsim yaz) --saat 17:30
                         [--cephe 200] [--utc 3] [--json]
  python sun_position.py ... --profil P01          o günün uygun saatleri
  python sun_position.py ... --yukseklik 25 40     aynı, aralık elle

Yön kuzeyden saat yönünde derecedir (doğu 90, güney 180, batı 270). Yükseklik ufuktan derecedir, hava
kırılması eklenmiştir. Hesap NOAA güneş denklemleridir.

Konum verilmezse Konya merkezi alınır. Saat dilimi verilmezse UTC+3 (Türkiye, yaz saati yok); yurt dışında
--utc gerekir, konuma uymayan saat dilimi uyarı verir.
Mevsim tarihleri: ilkbahar 1 Mayıs, yaz 15 Temmuz, sonbahar 20 Ekim, kış 15 Ocak. Yıl yazılmazsa
içinde bulunulan yıl alınır.

--cephe    ana cephenin baktığı yön. Açı, güneş yönü ile cephe yönü arasındaki yatay farktır: 90 dereceye
           kadar cephe güneş alır, 45 ile 80 arası yandan ışıktır (istenen), 90 üstü gölgedir.
--profil   güneş yüksekliği aralığını profiles/hava-profilleri.md tablosundan okur. Önerilen saat aralığın
           ortasıdır; güneş ortaya kadar çıkmıyorsa o gün ulaştığı kısmın ortası, "55° üstü" gibi ucu açık
           aralıkta güneşin en yüksek anıdır. Sabah mı akşam mı olduğu profilin adından okunur; ad
           söylemiyorsa cepheye en uygun olan, cephe de ayırmıyorsa akşam seçilir.

Çıkış kodu: 0 = hesaplandı, 1 = aralık o tarihte tutmuyor, 2 = ölçülemedi (eksik ya da anlaşılmayan girdi).
"""
import argparse
import json
import re
import sys
from datetime import date, datetime
from itertools import groupby
from math import asin, atan2, cos, degrees, radians, sin, tan
from pathlib import Path

PROFILES = Path(__file__).resolve().parent.parent / "profiles" / "hava-profilleri.md"
KONYA = (37.8746, 32.4932)
TURKEY = 3  # UTC farkı
SEASONS = {"ilkbahar": (5, 1, "ilkbahar", "1 Mayıs"), "yaz": (7, 15, "yaz", "15 Temmuz"),
           "sonbahar": (10, 20, "sonbahar", "20 Ekim"), "kis": (1, 15, "kış", "15 Ocak")}
HALVES = {"sabah": ("sabah", "kuşluk"), "akşam": ("akşam", "ikindi", "gün batımı")}  # profil adındaki sözcükler

# argparse'ın kullanıcıya görünen metinleri; burada olmayan metin İngilizce kalır.
ARGPARSE = {
    "usage: ": "kullanım: ", "options": "seçenekler",
    "show this help message and exit": "bu açıklamayı gösterir",
    "unrecognized arguments: %s": "tanınmayan ya da fazla: %s",
    "argument %(argument_name)s: %(message)s": "%(argument_name)s: %(message)s",
    "expected one argument": "ardından bir değer yazılmalı",
    "expected %s argument": "ardından %s değer yazılmalı",
    "invalid %(type)s value: %(value)r": "sayı değil: %(value)r",
    "not allowed with argument %s": "%s ile birlikte kullanılamaz",
    "ignored explicit argument %r": "değer almaz, yazılan: %r",
    "ambiguous option: %(option)s could match %(matches)s": "%(option)s birden çok seçeneğe uyuyor: %(matches)s",
}
argparse._ = lambda text: ARGPARSE.get(text, text)
argparse.ngettext = lambda one, many, n: ARGPARSE.get(one, one)


class NotMeasured(Exception):
    """Girdi eksik ya da anlaşılmıyor; ileti olduğu gibi yazılır."""


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise NotMeasured(f"komut anlaşılmadı ({message}). Kullanım: python sun_position.py --help")


def num(v, digits=1):
    return f"{v:.{digits}f}".replace(".", ",").replace("-", "−")


def clock(minute):
    return f"{minute // 60:02d}:{minute % 60:02d}"


def refraction(h):
    """Hava kırılması (derece): ufka yakın güneş olduğundan yüksek görünür."""
    if h > 85:
        return 0.0
    if h > 5:
        t = tan(radians(h))
        return (58.1 / t - 0.07 / t ** 3 + 0.000086 / t ** 5) / 3600
    if h > -0.575:
        return (1735 + h * (-518.2 + h * (103.4 + h * (-12.79 + h * 0.711)))) / 3600
    return -20.774 / tan(radians(h)) / 3600


def sun(lat, lon, day, minute, utc):
    """NOAA güneş denklemleri: yerel saatte (gün başından dakika) güneşin yönü ve yüksekliği."""
    t = (day.toordinal() + 1721424.5 + (minute / 60 - utc) / 24 - 2451545) / 36525  # 2000'den beri yüzyıl
    mean = radians(280.46646 + t * (36000.76983 + t * 0.0003032))
    anomaly = radians(357.52911 + t * (35999.05029 - t * 0.0001537))
    ecc = 0.016708634 - t * (0.000042037 + t * 0.0000001267)
    center = (sin(anomaly) * (1.914602 - t * (0.004817 + t * 0.000014))
              + sin(2 * anomaly) * (0.019993 - t * 0.000101) + sin(3 * anomaly) * 0.000289)
    node = radians(125.04 - 1934.136 * t)
    longitude = mean + radians(center - 0.00569 - 0.00478 * sin(node))
    tilt = radians(23 + (26 + (21.448 - t * (46.815 + t * (0.00059 - t * 0.001813))) / 60) / 60 + 0.00256 * cos(node))
    decl = asin(sin(tilt) * sin(longitude))
    y = tan(tilt / 2) ** 2
    equation = 4 * degrees(y * sin(2 * mean) - 2 * ecc * sin(anomaly) + 4 * ecc * y * sin(anomaly) * cos(2 * mean)
                           - y * y / 2 * sin(4 * mean) - 1.25 * ecc * ecc * sin(2 * anomaly))  # zaman denklemi, dakika
    hour = radians((minute + equation + 4 * lon - 60 * utc) / 4 - 180)
    phi = radians(lat)
    height = degrees(asin(max(-1, min(1, sin(phi) * sin(decl) + cos(phi) * cos(decl) * cos(hour)))))
    azimuth = (degrees(atan2(sin(hour), cos(hour) * sin(phi) - tan(decl) * cos(phi))) + 180) % 360
    return azimuth, height + refraction(height)


def facade(azimuth, height, front):
    """Cephenin o andaki durumu ve güneşle yatay açısı (güneş yoksa açı None)."""
    if round(height, 1) <= 0:
        return "güneş yok", None
    angle = round(abs((azimuth - front + 180) % 360 - 180))
    if angle > 90:
        return f"gölgede (açı {angle}°)", angle
    side = "tam karşıdan" if angle < 20 else "karşıdan" if angle < 45 else "yandan" if angle <= 80 else "sıyırarak"
    return f"güneş alıyor, {side} (açı {angle}°)", angle


def moment(path, minute, front):
    """Bir andaki güneş ve cephe: (JSON alanları, yazılacak metin)."""
    azimuth, height = path[minute]
    data = {"saat": clock(minute), "yon": round(azimuth, 1), "yukseklik": round(height, 1)}
    text = f"{clock(minute)}: yön {num(azimuth)}°, yükseklik {num(height)}°"
    if front is not None:
        data["cephe"], data["aci"] = facade(azimuth, height, front)
        text += f"; cephe {data['cephe']}"
    return data, text


def read_profile(code):
    """Profilin adı ve güneş yüksekliği aralığı; tek kaynak hava-profilleri.md tablolarıdır."""
    if not PROFILES.is_file():
        raise NotMeasured(f"profil tablosu bulunamadı: {PROFILES}. Skill klasörünü kontrol et")
    rows, head = {}, []
    for line in PROFILES.read_text(encoding="utf-8").splitlines():
        cells = [c.strip(" *`") for c in line.strip().strip("|").split("|")]
        if "Kod" in cells and "Güneş yüksekliği" in cells:
            head = cells
        elif not line.startswith("|"):
            head = []
        elif head and re.fullmatch(r"P\d+", cells[0]):
            rows[cells[0]] = dict(zip(head, cells))
    row = rows.get(code.upper())
    if row is None:
        raise NotMeasured(f"'{code}' profil tablosunda yok. Tablodakiler: {', '.join(rows) or 'okunamadı'}")
    text = row["Güneş yüksekliği"].replace("−", "-").replace(",", ".")
    between = re.match(r"(-?[\d.]+)°? ile (-?[\d.]+)°", text)
    beyond = re.match(r"(-?[\d.]+)° (üstü|altı)", text)
    if between:
        low, high = sorted(map(float, between.groups()))
    elif beyond:
        edge = float(beyond.group(1))
        low, high = (edge, 90.0) if beyond.group(2) == "üstü" else (-90.0, edge)
    else:
        raise NotMeasured(f"{row['Kod']} satırındaki güneş yüksekliği anlaşılmadı: '{text}'. Aralığı --yukseklik ile ver")
    return f"{row['Kod']} {row.get('Profil', '')}".strip(), low, high


def windows(path, low, high):
    """Güneşin aralıkta olduğu dilimler: (sabah ya da akşam, dakikalar, önerilen dakika). Öğle ikisini ayırır."""
    heights = [h for _, h in path]
    top, bottom = max(heights), min(heights)
    noon = heights.index(top)
    middle = top if high == 90 else (low + high) / 2
    if not bottom <= middle <= top:
        middle = (max(low, bottom) + min(high, top)) / 2
    # Bir dakika içinde aralıktan geçip giden güneş de sayılsın diye ardışık iki değere birlikte bakılır.
    inside = [min(pair) <= high and max(pair) >= low for pair in zip(heights, heights[1:])]
    found = []
    for half, minutes in (("sabah", range(noon + 1)), ("akşam", range(noon, 1440))):
        for hit, run in groupby(minutes, inside.__getitem__):
            if hit:
                run = list(run)
                found.append((half, run, min(run, key=lambda m: abs(heights[m] - middle))))
    return found


def best_minute(path, minutes, middle, front):
    """Cephe için en uygun dakika: önce yandan ışık (45 ile 80°), sonra aralığın ortasına yakınlık."""
    options = []
    for m in minutes:
        angle = facade(*path[m], front)[1]
        if angle is not None and angle <= 90:
            options.append((max(45 - angle, angle - 80, 0), abs(m - middle), m))
    return min(options, default=None)


def day_path(place, day, utc):
    return [sun(*place, day, m, utc) for m in range(1441)]


def hours_report(name, low, high, path, place, day, args):
    """Aralığın o gün tuttuğu saatler: (JSON alanları, satırlar)."""
    span = (f"{num(low, 0)}° üstünde" if high == 90 else f"{num(high, 0)}° altında" if low == -90
            else f"{num(low, 0)} ile {num(high, 0)}° arasında")
    top = max(range(1440), key=lambda m: path[m][1])
    bottom = min(range(1440), key=lambda m: path[m][1])
    data = {"profil": name, "aralik": [low, high], "en_yuksek": round(path[top][1], 1), "en_yuksek_saat": clock(top)}
    lines = [f"{name}: güneş {span} olmalı"]

    found = windows(path, low, high)
    if not found:
        if low > path[top][1]:
            reason = f"Bu tarihte güneş en çok {num(path[top][1])}° yükseliyor (saat {clock(top)})"
        else:
            reason = f"Bu tarihte güneş {num(path[bottom][1])}° altına inmiyor (en alçak {clock(bottom)})"
        reason += f"; {name.split()[0] if args.profil else 'bu aralık'} kurulamaz."
        # Güney yarımkürede mevsim adı ters düşer; yalnızca tarih yazılır.
        fits = [f"{season} ({label})" if place[0] >= 0 else label for month, d, season, label in SEASONS.values()
                if windows(day_path(place, date(day.year, month, d), args.utc), low, high)]
        lines += [reason, f"Tutan {'mevsimler' if place[0] >= 0 else 'tarihler'}: "
                          + (", ".join(fits) or "yok, bu konumda dört mevsimde de kurulamaz")]
        return {**data, "sonuc": "kaldi", "neden": reason, "tutan_mevsimler": fits}, lines

    wanted = next((half for half, words in HALVES.items() if any(w in name.lower() for w in words)), None)
    data["dilimler"], pool = [], []
    for half, minutes, middle in found:
        item, text = moment(path, middle, args.cephe)
        data["dilimler"].append({"dilim": half, "baslangic": clock(minutes[0]), "bitis": clock(minutes[-1]), "onerilen": item})
        lines.append(f"  {half}  {clock(minutes[0])} ile {clock(minutes[-1])}   önerilen {text}")
        best = None if args.cephe is None else best_minute(path, minutes, middle, args.cephe)
        if best:
            item, text = moment(path, best[2], args.cephe)
            data["dilimler"][-1]["uygun"] = item
            if best[2] != middle:
                lines.append(f"         cepheye en uygun {text}")
        # Önce profilin adındaki dilim, sonra cepheye uygunluk, eşitse akşam.
        pool.append((half != wanted, best[:2] if best else (999, 0), half == "sabah", middle, best))
    *_, middle, best = min(pool, key=lambda p: p[:3])
    data["onerilen_saat"] = clock(middle)
    lines.append(f"Önerilen saat: {clock(middle)}")
    if args.cephe is not None:
        data["uygun_saat"] = clock(best[2]) if best else None
        lines[-1] += f"; cepheye en uygun saat: {data['uygun_saat']}" if best else (
            "; güneş ufkun altında, cephe yönü saati etkilemez" if path[middle][1] <= 0
            else f"; cephe {wanted + ' diliminde' if wanted else 'bu saatlerde'} güneş almıyor")
    return {**data, "sonuc": "gecti"}, lines


def read_day(args):
    if args.mevsim:
        key = args.mevsim.replace("İ", "i").lower().replace("ı", "i").replace("ş", "s")
        if key not in SEASONS:
            raise NotMeasured(f"mevsim anlaşılmadı: '{args.mevsim}'. Seçenekler: ilkbahar, yaz, sonbahar, kış")
        return date(date.today().year, *SEASONS[key][:2])
    if not args.tarih:
        raise NotMeasured("tarih yok. --tarih 2026-07-15 ya da --mevsim yaz ver")
    try:
        return date.fromisoformat(args.tarih if len(args.tarih) > 5 else f"{date.today().year}-{args.tarih}")
    except ValueError:
        raise NotMeasured(f"tarih anlaşılmadı: '{args.tarih}'. Yıl-ay-gün yaz, örnek 2026-07-15")


def run():
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--enlem", type=float, help="derece; güney yarımküre eksi")
    ap.add_argument("--boylam", type=float, help="derece; batı eksi")
    when = ap.add_mutually_exclusive_group()
    when.add_argument("--tarih", help="yıl-ay-gün")
    when.add_argument("--mevsim", help="ilkbahar, yaz, sonbahar, kış")
    ap.add_argument("--saat", help="SS:DD, yerel saat")
    ap.add_argument("--cephe", type=float, help="ana cephenin baktığı yön (kuzeyden derece)")
    ap.add_argument("--utc", type=float, help="saat dilimi; varsayılan 3 (Türkiye)")
    span = ap.add_mutually_exclusive_group()
    span.add_argument("--profil", help="P01 ile P14")
    span.add_argument("--yukseklik", type=float, nargs=2, metavar=("ALT", "ÜST"), help="derece")
    ap.add_argument("--json", action="store_true")
    # Ondalık virgül ve belgelerdeki eksi işareti de anlaşılsın: "37,87", "−6".
    args = ap.parse_args([re.sub(r"^(-?\d+),(\d+)$", r"\1.\2", a.replace("−", "-")) for a in sys.argv[1:]])

    if (args.enlem is None) != (args.boylam is None):
        raise NotMeasured("enlem ve boylam birlikte verilir. İkisini de yaz ya da ikisini de çıkar (Konya merkezi alınır)")
    place = KONYA if args.enlem is None else (args.enlem, args.boylam)
    # Saat dilimi boylamdan en çok 3 saat ayrılır; verilmediyse Türkiye'nin batı ucundaki farktan (1,3) çoğu yurt dışıdır.
    allowed = 1.3 if args.utc is None else 3
    args.utc = TURKEY if args.utc is None else args.utc
    for name, value, limit in (("enlem", place[0], 90), ("boylam", place[1], 180), ("utc", args.utc, 14)):
        if not abs(value) <= limit:
            raise NotMeasured(f"--{name} {value:g} olamaz. −{limit} ile {limit} arasında ver")
    if args.cephe is not None and not 0 <= args.cephe <= 360:
        raise NotMeasured(f"--cephe {args.cephe:g} olamaz. Kuzeyden saat yönünde 0 ile 360 arasında ver")
    if args.yukseklik and not -90 <= min(args.yukseklik) <= max(args.yukseklik) <= 90:
        raise NotMeasured("--yukseklik anlaşılmadı. −90 ile 90 derece arasında iki sayı ver")
    if not (args.saat or args.profil or args.yukseklik):
        raise NotMeasured("saat yok. --saat 17:30 ver ya da uygun saatleri bulmak için --profil P01 kullan")
    day = read_day(args)
    path = day_path(place, day, args.utc)

    data = {"sonuc": "bilgi", "enlem": place[0], "boylam": place[1], "konum_varsayildi": args.enlem is None,
            "tarih": day.isoformat(), "utc": args.utc}
    lines = [f"Konum: {num(abs(place[0]), 4)} {'K' if place[0] >= 0 else 'G'}, {num(abs(place[1]), 4)} {'D' if place[1] >= 0 else 'B'}"
             f"{' (konum varsayıldı: Konya merkezi)' if args.enlem is None else ''}   Tarih: {day:%d.%m.%Y}   Saat dilimi: UTC{args.utc:+g}"]
    warnings = []
    if abs(place[1] / 15 - args.utc) > allowed:
        warnings.append(f"saat dilimi konuma uymuyor: hesap UTC{args.utc:+g} ile yapıldı, bu boylamda UTC{round(place[1] / 15):+d} "
                        "dolayı beklenir. Saatler yanlış olabilir; yerel saat dilimini --utc ile ver (yaz saati varsa ekle)")
    if args.mevsim and place[0] < 0:
        warnings.append("güney yarımkürede mevsimler terstir; --mevsim yerine --tarih ver")
    if warnings:
        data["uyarilar"] = warnings
        lines += [f"UYARI: {text}" for text in warnings]
    if args.saat:
        try:
            t = datetime.strptime(args.saat, "%H:%M")
        except ValueError:
            raise NotMeasured(f"saat anlaşılmadı: '{args.saat}'. SS:DD yaz, örnek 17:30")
        item, text = moment(path, t.hour * 60 + t.minute, args.cephe)
        data.update(item)
        lines.append(f"Saat {text}")
    if args.profil or args.yukseklik:
        name, low, high = read_profile(args.profil) if args.profil else ("Verilen aralık", *sorted(args.yukseklik))
        found, more = hours_report(name, low, high, path, place, day, args)
        data.update(found)
        lines += more
    return data, lines


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        data, lines = run()
    except Exception as e:  # hata dökümü yerine tek satır
        reason = str(e) if isinstance(e, NotMeasured) else f"beklenmeyen hata ({type(e).__name__}: {e}). Komutu kontrol et"
        data = {"sonuc": "olculemedi", "neden": reason}
        lines = [f"ÖLÇÜLEMEDİ: {reason}"]
    print(json.dumps(data, ensure_ascii=False, indent=1) if "--json" in sys.argv else "\n".join(lines))
    return {"kaldi": 1, "olculemedi": 2}.get(data["sonuc"], 0)


if __name__ == "__main__":
    sys.exit(main())
