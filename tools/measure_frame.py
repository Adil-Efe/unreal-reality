"""Bir kareyi ölçer ve o ışığın gerçek fotoğraflardan çıkarılmış sınırlarıyla karşılaştırır.

Kullanım:
  python measure_frame.py <kare> [--aile gunduz|kapali|sis|blue-hour|altin-saat|gece|kar]
                          [--ayar gercekci|sunum] [--olcu hepsi|ust] [--json]

Kare ekranda görüldüğü haliyle (ton eğrisi uygulanmış, 8 ya da 16 bit renkli)
olmalıdır. EXR, HDR, 16 bit gri, kayan noktalı ve saydam alanı olan görsel ölçülmez.
Boş kare (neredeyse tümü siyah ya da tek renk) hiçbir seçenekle geçmez: bir sınırı
aştıysa KALDI, aşmadıysa ÖLÇÜLEMEDİ.

Yargılanan ölçüler: doygunluk, kontrast, ortalama parlaklık, siyaha düşen alan,
patlayan alan. Renk sıcaklığı yalnızca tavsiyedir: aralık dışındaysa UYARI yazar.
Kanal patlaması yalnızca bilgidir: tam boy görüntüde en az bir renk kanalı 254 ve
üstünde olan piksellerin payı.

--olcu ust: yalnızca iki üst sınır yargılanır, doygunluk ve patlama. Kapı 4 ve 5'te
biraz geriden alınan malzeme karesi içindir; düz sıva ve beton doğal olarak soluk
ve düşük kontrastlıdır, bunun yüzünden kalmaz. Tuğla, ahşap ve çim gibi rengi canlı
malzeme doğru olduğu halde doygunluktan kalabilir; önce gerçek fotoğrafıyla kıyaslanır.

Sonuçlar ve çıkış kodları:
  GEÇTİ         0  değer iç bantta (gerçek fotoğrafların yüzde 10 ile 90 dilimi)
  SINIRDA       0  gerçek fotoğrafta görülen ama uç değer; geçmiş sayılır, işaretlenir
  KALDI         1  dış sınırın dışında (görülen en uç değer ve küçük bir pay)
  ÖLÇÜLEMEDİ    2  dosya, komut ya da kurulum eksik; sahne değil dosya düzeltilir
  YARGILANMADI  3  aile verilmedi ya da o ışığın doygunluk sınırı yok; gözle kıyaslanır

Başka betikler evaluate() işlevini çağırır.
"""
import argparse
import json
import sys
from pathlib import Path

try:
    import numpy as np
    from PIL import Image, ImageChops
    Image.MAX_IMAGE_PIXELS = None
    READY = hasattr(Image.Image, "has_transparency_data")  # Pillow 10.1 ve sonrası
except ImportError:
    READY = False

LIMITS = Path(__file__).resolve().parent.parent / "profiles" / "sinirlar.json"
LABELS = {"sat": "Doygunluk", "stops": "Kontrast", "mean": "Ortalama parlaklık",
          "clip_lo": "Siyaha düşen alan", "clip_hi": "Patlayan alan",
          "cct": "Renk sıcaklığı", "kanal_patlamasi": "Kanal patlaması"}
INSTALL = "numpy ya da Pillow yok ya da eski. Kur: python -m pip install --upgrade numpy pillow"
AREAS = ("clip_lo", "clip_hi", "kanal_patlamasi")  # karenin payı; kullanıcıya yüzde gösterilir
UNITS = {"stops": " stop", "cct": " K"}
NAMES = {"gecti": "GEÇTİ", "sinirda": "SINIRDA", "kaldi": "KALDI", "olculemedi": "ÖLÇÜLEMEDİ",
         "yargilanmadi": "YARGILANMADI", "uyari": "UYARI", "bilgi": "BİLGİ"}
EXIT = {"gecti": 0, "sinirda": 0, "kaldi": 1, "olculemedi": 2, "yargilanmadi": 3}

# argparse'ın kullanıcıya görünen metinleri; burada olmayan metin İngilizce kalır.
ARGPARSE = {
    "usage: ": "kullanım: ", "positional arguments": "girdiler", "options": "seçenekler",
    "show this help message and exit": "bu açıklamayı gösterir",
    "the following arguments are required: %s": "eksik: %s",
    "unrecognized arguments: %s": "tanınmayan ya da fazla: %s",
    "argument %(argument_name)s: %(message)s": "%(argument_name)s: %(message)s",
    "expected one argument": "ardından bir değer yazılmalı",
    "expected at least one argument": "ardından en az bir değer yazılmalı",
    "ignored explicit argument %r": "değer almaz, yazılan: %r",
    "ambiguous option: %(option)s could match %(matches)s": "%(option)s birden çok seçeneğe uyuyor: %(matches)s",
}
argparse._ = lambda text: ARGPARSE.get(text, text)


class Unmeasurable(Exception):
    """Ölçüm yapılamadı; iletisi "<neden>. <ne yapılmalı>" biçimindedir."""


class Parser(argparse.ArgumentParser):
    def error(self, message):
        sys.exit(stop(f"komut anlaşılmadı ({message}). Kullanım için --help yaz.", "--json" in sys.argv))


def stop(neden, as_json=False):
    """Bütün ölçüm betiklerinin ortak hata biçimi: tek satır ve çıkış 2."""
    sys.stdout.reconfigure(encoding="utf-8")
    neden = " ".join(neden.split())
    print(json.dumps({"sonuc": "olculemedi", "neden": neden}, ensure_ascii=False) if as_json else f"ÖLÇÜLEMEDİ: {neden}")
    return 2


def num(v):
    """Kullanıcıya görünen sayı: ondalık virgül."""
    return f"{v:.0f}" if abs(v) >= 1000 else f"{v:.4g}".replace(".", ",")


def show(key, v, unit=True):
    return "%" + num(100 * v) if key in AREAS else num(v) + (UNITS.get(key, "") if unit else "")


def limit_text(key, b, ust=False):
    """Sınırın okunur hali: önce iç bant, sonra uç (dış) sınır."""
    f = lambda v: show(key, v, unit=False)
    if "ic_max" in b:
        return f"en çok {f(b['ic_max'])}; uç: {f(b['dis_max'])}"
    if ust:
        return f"en çok {f(b['ic'][1])}; uç: {f(b['dis'][1])}; alt sınır yargılanmadı"
    return f"{f(b['ic'][0])} ile {f(b['ic'][1])}; uç: {f(b['dis'][0])} ile {f(b['dis'][1])}"


def lin(c):
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def cct(rgb):
    m = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    x_, y_, z_ = m @ rgb
    s = x_ + y_ + z_
    if s <= 0:
        return None
    x, y = x_ / s, y_ / s
    n = (x - 0.3320) / (0.1858 - y)
    return float(449 * n ** 3 + 3525 * n ** 2 + 6823.3 * n + 5520.33)


def open_frame(path, flatten=False):
    """Kareyi RGB açar. flatten: saydam görsel geri çevrilmez, beyaz zemine bindirilir."""
    path = Path(path)
    if not path.is_file():
        raise Unmeasurable(f"dosya bulunamadı: {path}. Yolu denetle.")
    if path.suffix.lower() in (".exr", ".hdr"):
        raise Unmeasurable(f"doğrusal EXR ya da HDR ölçülmez: {path.name}. Ekranda görülen, ton eğrisi uygulanmış kopyayı ver.")
    try:
        with Image.open(path) as im:
            im.load()
            if im.mode == "F" or im.mode.startswith("I"):
                raise Unmeasurable(f"16 bit gri ya da kayan noktalı görsel ölçülmez: {path.name}. Ekranda görülen renkli kopyayı ver.")
            if im.has_transparency_data:
                full = im.convert("RGBA")
                if flatten:
                    return Image.alpha_composite(Image.new("RGBA", im.size, "white"), full).convert("RGB")
                if sum(full.getchannel("A").histogram()[:250]) > 0.001 * im.width * im.height:  # göze görünmeyen saydamlık sayılmaz
                    raise Unmeasurable(f"görselde saydam alan var: {path.name}. Gökyüzü ve zemin dolu, saydamsız kopyayı ver.")
            return im.convert("RGB")
    except Unmeasurable:
        raise
    except PermissionError:
        raise Unmeasurable(f"dosya okunamıyor: {path.name}. Başka bir program kullanıyor olabilir; kapatıp yeniden dene.")
    except Exception:
        raise Unmeasurable(f"görsel açılamadı: {path.name}. Dosya bozuk ya da yarım yazılmış olabilir; yeniden kaydet.")


def one_color(im):
    """Karenin neredeyse tümü (binde 995) her kanalda en çok beş ton içinde mi? Düz sıva bile bundan çok oynar."""
    h = np.array(im.histogram()).reshape(3, 256)
    return bool(min(np.convolve(c, np.ones(5)).max() for c in h) >= 0.995 * im.width * im.height)


def measure(path):
    """Hesap analyze_references.py içindekiyle aynıdır: biri değişirse öteki de değişir."""
    im = open_frame(path)
    width, height = im.size
    r, g, b = im.split()
    top = ImageChops.lighter(ImageChops.lighter(r, g), b).histogram()
    flat = one_color(im)
    im.thumbnail((400, 400))
    a = lin(np.asarray(im, dtype=np.float32) / 255)
    lum = a @ np.array([0.2126, 0.7152, 0.0722])
    hsv = np.asarray(im.convert("HSV"), dtype=np.float32) / 255
    p5, p50, p95 = np.percentile(lum, [5, 50, 95])
    black = float((lum < 0.005).mean())
    return {
        "dosya": str(path), "genislik": width, "yukseklik": height,
        "mean": round(float(lum.mean()), 4), "p5": round(float(p5), 4),
        "p50": round(float(p50), 4), "p95": round(float(p95), 4),
        "stops": round(float(np.log2(max(p95, 1e-4) / max(p5, 1e-4))), 2),
        "sat": round(float(hsv[..., 1].mean()), 3),
        "cct": round(cct(a.reshape(-1, 3).mean(0)) or 0),
        "clip_hi": round(float((lum > 0.95).mean()), 4),
        "clip_lo": round(black, 4),
        "kanal_patlamasi": round(sum(top[254:]) / (width * height), 4),
        "bos_kare": flat or black > 0.99,
    }


def judge(m, lim, advisory=(), olcu="hepsi"):
    """Her satır: (ölçü, değer, sınır metni, sonuç)."""
    rows, ust = [], olcu == "ust"
    for key in ("sat", "stops", "mean", "clip_lo", "clip_hi", "cct"):
        v, b = m[key], lim.get(key)
        if ust and key not in ("sat", "clip_hi"):
            rows.append((key, v, "bu ölçümde bakılmaz", "yargilanmadi"))
            continue
        if b is None:
            rows.append((key, v, "sınır yok", "yargilanmadi"))
            continue
        ic, dis = ([0, b["ic_max"]], [0, b["dis_max"]]) if "ic_max" in b else (b["ic"], b["dis"])
        if (ust or ic[0] <= v) and v <= ic[1]:
            res = "gecti"
        elif key in advisory:
            res = "uyari"
        else:
            res = "sinirda" if (ust or dis[0] <= v) and v <= dis[1] else "kaldi"
        rows.append((key, v, limit_text(key, b, ust) + ("; ödünç sınır" if key in lim.get("odunc", ()) else ""), res))
    return rows


def channel_row(m, aile):
    """Bilgi satırı: patlayan alan ölçüsünün görmediği renkli yanma ve küçük beyaz lambalar."""
    v, limit = m["kanal_patlamasi"], 0.03 if aile == "gunduz" else 0.07
    text = f"uyarı eşiği {show('kanal_patlamasi', limit)}"
    if v <= limit:
        return ("kanal_patlamasi", v, text, "bilgi")
    return ("kanal_patlamasi", v, text + "; turuncuya yanmış cephe ya da çok sayıda küçük beyaz lamba olabilir; gözle bak", "uyari")


def pick_limits(aile, ayar, olcu):
    for ad, deger, izin in (("ayar", ayar, ("gercekci", "sunum")), ("ölçü", olcu, ("hepsi", "ust"))):
        if deger not in izin:
            raise Unmeasurable(f"bilinmeyen {ad}: {deger}. Seçenekler: {', '.join(izin)}.")
    if not aile:
        return {}, ()
    try:
        data = json.loads(LIMITS.read_text(encoding="utf-8"))
        families = data["aileler"]
    except (OSError, ValueError, KeyError, TypeError):
        raise Unmeasurable(f"sınır dosyası okunamadı: {LIMITS}. Dosyayı git'ten geri al.")
    if aile not in families:
        raise Unmeasurable(f"bilinmeyen aile: {aile}. Seçenekler: {', '.join(families)}.")
    return families[aile][ayar], data.get("tavsiye", ())


def evaluate(path, aile=None, ayar="gercekci", olcu="hepsi"):
    """Kareyi ölçer ve yargılar. Hiç istisna fırlatmaz: hata, "neden" taşıyan "olculemedi" sonucudur."""
    r = {"olcum": None, "sonuc": "olculemedi", "kontroller": [], "sinir_durumu": None, "ornek": None}
    try:
        if not READY:
            raise Unmeasurable(INSTALL)
        lim, advisory = pick_limits(aile, ayar, olcu)
        m = measure(path)
        rows = judge(m, lim, advisory, olcu)
        found = [res for *_, res in rows]
        if "kaldi" in found:
            sonuc = "kaldi"
        elif m["bos_kare"]:
            raise Unmeasurable(f"kare boş görünüyor (neredeyse tümü siyah ya da tek renk): {Path(path).name}. Kareyi yeniden al.")
        elif found[0] == "yargilanmadi":  # doygunluk yargılanmadıysa kare geçmiş sayılmaz
            sonuc = "yargilanmadi"
        else:
            sonuc = "sinirda" if "sinirda" in found else "gecti"
        rows.append(channel_row(m, aile))
        r.update(olcum=m, sonuc=sonuc, sinir_durumu=lim.get("durum"), ornek=lim.get("ornek"),
                 kontroller=[dict(zip(("olcu", "deger", "sinir", "sonuc"), row)) for row in rows])
    except Unmeasurable as e:
        r["neden"] = str(e)
    except Exception as e:
        r["neden"] = f"beklenmeyen hata ({type(e).__name__}: {e}). Komutu ve dosyayı denetle."
    r["cikis"] = EXIT[r["sonuc"]]
    return r


def next_step(r, olcu):
    if r["sonuc"] == "kaldi":
        exact = r["sinir_durumu"] == "kalibre"
        step = "en çok üç farklı düzeltme dene" if exact else "bir düzeltme dene, sonra uyarısıyla göster"
        if olcu == "ust" and [k["olcu"] for k in r["kontroller"] if k["sonuc"] == "kaldi"] == ["sat"]:
            return f"aynı malzemenin gerçek fotoğrafıyla kıyasla; renk doğruysa değiştirme, uyarısıyla göster; değilse {step}"
        return step if exact else f"sınır kesin değil: {step}"
    return {"gecti": "göster", "sinirda": "geçmiş sayılır, kıyasta işaretle",
            "yargilanmadi": "gerçek fotoğrafla gözle kıyasla, ilerle"}[r["sonuc"]]


def report(r, aile, ayar, olcu):
    m, rows = r["olcum"], r["kontroller"]
    names = lambda *res: ", ".join(LABELS[k["olcu"]].lower() for k in rows if k["sonuc"] in res)
    print(f"{Path(m['dosya']).name}  ({m['genislik']}x{m['yukseklik']})")
    if aile:
        print(f"  Aile: {aile}   Ayar: {ayar}   Sınır: " + {
            "kalibre": f"kesin (kalibre), {r['ornek']} gerçek fotoğraf",
            "gecici": f"az örnekli (gecici), {r['ornek']} gerçek fotoğraf"}.get(r["sinir_durumu"], "bu ışığın kendi fotoğrafı yok"))
    for k in rows:
        print(f"  [{NAMES[k['sonuc']]:12s}] {LABELS[k['olcu']]}: {show(k['olcu'], k['deger'])}   ({k['sinir']})")
    note = {"gecti": "yalnızca doygunluğun üst sınırı ve patlama yargılandı" if olcu == "ust" else "",
            "sinirda": names("sinirda"), "kaldi": names("kaldi"),
            "yargilanmadi": "bu ışığın doygunluk sınırı yok" if aile else "aile verilmedi; --aile ile yeniden ölçülebilir"}[r["sonuc"]]
    if names("yargilanmadi"):
        print(f"  Yargılanmayan ölçüler: {names('yargilanmadi')}")
    print(f"  SONUÇ: {NAMES[r['sonuc']]}" + (f" ({note})" if note else ""))
    print(f"  Sonraki adım: {next_step(r, olcu)}; ayrıntı: policies/olcum-ve-onay.md")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kare", help="ölçülecek görselin yolu")
    ap.add_argument("--aile", help="gunduz, kapali, sis, blue-hour, altin-saat, gece, kar")
    ap.add_argument("--ayar", default="gercekci", help="gercekci ya da sunum")
    ap.add_argument("--olcu", default="hepsi", help="hepsi ya da ust (yalnızca doygunluk üst sınırı ve patlama)")
    ap.add_argument("--json", action="store_true", help="yalnızca JSON yaz")
    args = ap.parse_args()
    r = evaluate(args.kare, args.aile, args.ayar, args.olcu)
    if r["sonuc"] == "olculemedi":
        return stop(r["neden"], args.json)
    if args.json:
        print(json.dumps({"aile": args.aile, "ayar": args.ayar, "olcu": args.olcu, **r}, ensure_ascii=False, indent=1))
    else:
        report(r, args.aile, args.ayar, args.olcu)
    return r["cikis"]


if __name__ == "__main__":
    sys.exit(main())
