"""profiles/sinirlar.json dosyasını references/stats.json içindeki ölçümlerden üretir.

Kullanım:
  python calibrate_limits.py          eski ve yeni sınırı yan yana gösterir, yazmaz
  python calibrate_limits.py --yaz    aynısını gösterir ve yazar

Referans kütüphanesi büyüdüğünde sıra: görselleri ekle, yeni panoyu aşağıdaki
FAMILIES listesine yaz, analyze_references.py çalıştır, bu betiği çalıştır, farkı
göster, onaydan sonra --yaz ile kaydet. Sınırlar elle yazılmaz.

Her ölçü için iki bant üretilir:
  ic   gerçek fotoğrafların tek tek ölçümlerinin yüzde 10 ile 90 dilimi. İçindeyse: geçti.
  dis  görülen en küçük ve en büyük değer ile küçük bir pay. İç bandın dışında ama
       bunun içindeyse: sınırda. Bunun da dışındaysa: kaldı.
Pay olmasa az sayıda fotoğraftan çıkan sınır, yeni bir gerçek fotoğrafı bile sık
sık reddediyordu (biri dışarıda bırakılarak: 73 fotoğraftan 18'i; payla 7'si).

Çıkış kodu: 0 = tamam, 2 = ölçüm eksik ya da dolu bir sınır boşalacak; yazılmaz.
"""
import argparse
import copy
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # skill klasöründe __pycache__ bırakmasın
sys.path.insert(0, str(Path(__file__).resolve().parent))
from measure_frame import INSTALL, LABELS, READY, Parser, limit_text, stop

if not READY:
    sys.exit(stop(INSTALL))
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
STATS = ROOT / "references" / "stats.json"
OUT = ROOT / "profiles" / "sinirlar.json"
MIN_N = 20  # bu sayının altındaki örnekle üretilen sınır "gecici" sayılır
BANDS = {"sat": 2, "stops": 1, "mean": 2, "cct": -2}  # iki yanlı ölçüler ve yuvarlama basamağı
KEYS = ("sat", "stops", "mean", "clip_lo", "clip_hi", "cct")

# Kendi gerçek fotoğrafı olmayan ışıkta doygunluk, kontrast ve parlaklık yargılanmaz. "odunc":
# yalnızca bu sınırlar, LENDERS ailelerinin bütün fotoğraflarından alınır (gecede siyah olağandır).
# Aileye kendi panosu eklenince ödünç kendiliğinden biter.
FAMILIES = {
    "gunduz": {"profiller": ["berrak-ikindi", "parcali-bulutlu-gunduz", "kusluk", "ogle"],
               "gercekci": ["daytime-clear", "partly-cloudy", "architecture-real"]},
    "kapali": {"profiller": ["kapali-yumusak", "firtina-oncesi"], "gercekci": ["overcast"]},
    "sis": {"profiller": ["sis"], "gercekci": ["fog-city"]},
    "blue-hour": {"profiller": ["aksam-blue-hour", "blue-hour-islak-zemin"], "gercekci": ["blue-hour-building"]},
    "altin-saat": {"profiller": ["aksam-golden-hour", "sabah-golden-hour-pus", "gun-batimi"], "gercekci": [],
                   "odunc": ["clip_lo", "clip_hi"]},
    "gece": {"profiller": ["gece"], "gercekci": [], "odunc": ["clip_hi"]},
    "kar": {"profiller": ["kar"], "gercekci": []},
}
LENDERS = ("gunduz", "kapali", "sis", "blue-hour")
LENT = [b for name in LENDERS for b in FAMILIES[name]["gercekci"]]

# Sunum görünümü gerçekçi sınırın kopyasıdır; yalnızca doygunluğun iç üst sınırı biraz yüksektir.
SUNUM_SAT_PAYI = 0.05
SUNUM_GUNDUZ_TAVAN = 0.40  # gündüz sunumunun iç üst sınırı; kullanıcı kararı, 25 Aralık 2026'da onaylandı
SUNUM_GUNDUZ_CCT = ["render-exterior"]  # gündüz sunumunun renk sıcaklığı bandı stüdyo karelerinden gelir


def band(values, digits, margin):
    lo, p10, p90, hi = np.percentile(values, [0, 10, 90, 100])
    pay, q = (hi - lo) * margin, 10.0 ** digits
    r = lambda x: round(float(x), digits)
    # Dış bant dışa doğru yuvarlanır; sıfırın altına inen alt sınır 0 olur.
    return {"ic": [r(p10), r(p90)], "dis": [r(max(np.floor((lo - pay) * q) / q, 0)), r(np.ceil((hi + pay) * q) / q)]}


def limits(stats, boards):
    imgs = [i for b in boards for i in stats[b]["images"]]
    out = dict.fromkeys(KEYS)
    if imgs:
        col = lambda k: [i[k] for i in imgs if i[k] is not None]
        for k, digits in BANDS.items():
            out[k] = band(col("cct_all" if k == "cct" else k), digits, 0 if k == "cct" else 0.15)
        for k in ("clip_lo", "clip_hi"):
            v = col(k)
            out[k] = {"ic_max": round(float(np.percentile(v, 90)), 3),
                      "dis_max": round(float(np.ceil((max(v) * 1.15 + 0.003) * 1000) / 1000), 3)}
    out.update(ornek=len(imgs), kaynak=list(boards),
               durum="yok" if not imgs else "kalibre" if len(imgs) >= MIN_N else "gecici")
    return out


def build(stats):
    """Bütün ailelerin gerçekçi ve sunum sınırları."""
    result = {}
    for name, fam in FAMILIES.items():
        real = limits(stats, fam["gercekci"])
        if fam.get("odunc") and not fam["gercekci"]:
            pool = limits(stats, LENT)
            real.update({k: pool[k] for k in fam["odunc"]}, odunc=fam["odunc"], kaynak=LENT)
        show = copy.deepcopy(real)
        if show["sat"]:
            sat = show["sat"]
            sat["ic"][1] = min(round(sat["ic"][1] + SUNUM_SAT_PAYI, 2), sat["dis"][1])
            show["kaynak"] = ["gercekci sınırından türetildi"]
        if name == "gunduz":
            show["sat"]["ic"][1] = SUNUM_GUNDUZ_TAVAN
            show["cct"] = limits(stats, SUNUM_GUNDUZ_CCT)["cct"]
            show["kaynak"] += ["doygunluğun iç üst sınırı: kullanıcı kararı, 25 Aralık 2026", "renk sıcaklığı: render-exterior"]
        result[name] = {"profiller": fam["profiller"], "gercekci": real, "sunum": show}
    return result


def compare(old, new):
    """Eski ve yeni sınırı yan yana yazar; bugün dolu olup boşalacak sınırların listesini döndürür."""
    text = lambda key, b: limit_text(key, b) if b else "yok"
    lost, changed = [], 0
    for name in {**new, **old}:
        for setting in ("gercekci", "sunum"):
            a, b = old.get(name, {}).get(setting, {}), new.get(name, {}).get(setting, {})
            info = lambda s: f"{s['ornek']} görsel, {s['durum']}" if s else "yok"
            print(f"\n{name}, {setting}\n  {'':20s} {'ESKİ: ' + info(a):46s} YENİ: {info(b)}")
            for key in KEYS:
                x, y = text(key, a.get(key)), text(key, b.get(key))
                changed += x != y
                lost += [f"{name} {setting} {LABELS[key].lower()}"] if a.get(key) and not b.get(key) else []
                print(f"  {LABELS[key]:20s} {x:46s} {y if x != y else 'aynı'}")
    print(f"\nDeğişen sınır: {changed}")
    return lost


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--yaz", action="store_true", help="sınırları profiles/sinirlar.json dosyasına yazar")
    args = ap.parse_args()
    try:
        stats = json.loads(STATS.read_text(encoding="utf-8"))
        boards = [b for fam in FAMILIES.values() for b in fam["gercekci"]] + SUNUM_GUNDUZ_CCT
        missing = [b for b in boards if not stats.get(b, {}).get("images")]
        if missing:
            return stop(f"stats.json içinde ölçümü olmayan pano: {', '.join(missing)}. Klasör adını FAMILIES listesiyle "
                        "karşılaştır, analyze_references.py çalıştır. Hiçbir şey yazılmadı.")
        new = build(stats)
    except Exception as e:  # eksik alan, boş ölçü, bozuk dosya
        return stop(f"{STATS} okunamadı ya da eksik ({type(e).__name__}: {e}). analyze_references.py çalıştır. Hiçbir şey yazılmadı.")
    try:
        old = json.loads(OUT.read_text(encoding="utf-8"))["aileler"] if OUT.exists() else {}
        lost = compare(old, new)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        return stop(f"var olan {OUT} okunamadı ({type(e).__name__}: {e}). Dosyayı git'ten geri al. Hiçbir şey yazılmadı.")
    if lost:
        return stop(f"bugün dolu olan sınır boşalacak: {', '.join(lost)}. Ölçümü ya da FAMILIES listesini düzelt. Hiçbir şey yazılmadı.")
    if not args.yaz:
        print("Yazılmadı. Kaydetmek için: python calibrate_limits.py --yaz")
        return 0
    result = {
        "_aciklama": "Bu dosya tools/calibrate_limits.py --yaz ile references/stats.json içinden üretilir; elle düzenlenmez. "
                     "ic = gerçek fotoğrafların yüzde 10 ile 90 dilimi (geçti). dis = sınırda ile kaldı arasındaki çizgi: "
                     "sat, stops ve mean için en küçük ve en büyük değer, aradaki farkın %15'i iki yana eklenerek (sıfırın altına "
                     "inen alt sınır 0); clip_lo ve clip_hi için en büyük değer x 1,15 + 0,003; hepsi dışa doğru yuvarlanır. cct pay almaz. "
                     "sunum = gercekci sınırının kopyası; yalnızca doygunluğun iç üst sınırı 0,05 yüksektir, gündüzde 0,40'tır "
                     "(25 Aralık 2026'da onaylandı) ve gündüz sunumunun cct bandı stüdyo karelerinden gelir. "
                     f"durum: kalibre = en az {MIN_N} görsele dayanır; gecici = daha azına; yok = o ışığın kendi fotoğrafı yok. "
                     "odunc = kendi fotoğrafı olmadığı için gunduz, kapali, sis ve blue-hour ailelerinin bütün fotoğraflarından alınan sınırlar. "
                     "null = sınır yok, ölçülür ama yargılanmaz.",
        "tavsiye": ["cct"],
        "_tavsiye_aciklama": "Renk sıcaklığı tüm karenin ortalamasından hesaplanır ve gökyüzü ya da bitki oranına "
                             "göre çok değişir. Kapıyı kapatmaz; aralık dışı değer yalnızca uyarı olarak bildirilir.",
        "aileler": new,
    }
    try:
        OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    except OSError as e:
        return stop(f"{OUT} yazılamadı ({type(e).__name__}). Dosya salt okunur ya da başka programda açık olabilir.")
    print(f"Yazıldı: {OUT.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
