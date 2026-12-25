"""profiles/sinirlar.json dosyasını references/stats.json içindeki ölçümlerden üretir.

Kullanım: python calibrate_limits.py

Referans kütüphanesi büyüdüğünde (önce analyze_references.py ile stats.json
güncellenir) bu betik yeniden çalıştırılır; sınırlar elle yazılmaz.

Her ölçü için iki bant üretilir:
  ic   görsellerin tek tek ölçümlerinin yüzde 10 ile yüzde 90 dilimi. İçindeyse: geçti.
  dis  aynı görsellerin en küçük ve en büyük değeri. İç bandın dışında ama
       bunun içindeyse: sınırda (gerçek fotoğrafta görülen ama uç bir değer).
       Bunun da dışındaysa: kaldı (hiçbir gerçek fotoğrafta görülmeyen değer).
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
STATS = ROOT / "references" / "stats.json"
OUT = ROOT / "profiles" / "sinirlar.json"
MIN_N = 20  # bu sayının altındaki örnekle üretilen sınır "gecici" sayılır

FAMILIES = {
    "gunduz": {
        "profiller": ["berrak-ikindi", "parcali-bulutlu-gunduz", "kusluk", "ogle"],
        "gercekci": ["daytime-clear", "partly-cloudy", "architecture-real"],
        "sunum": ["render-exterior"],
    },
    "kapali": {"profiller": ["kapali-yumusak", "firtina-oncesi"], "gercekci": ["overcast"], "sunum": None},
    "sis": {"profiller": ["sis", "kar"], "gercekci": ["fog-city"], "sunum": None},
    "blue-hour": {"profiller": ["aksam-blue-hour", "blue-hour-islak-zemin"], "gercekci": ["blue-hour-building"], "sunum": None},
    "altin-saat": {"profiller": ["aksam-golden-hour", "sabah-golden-hour-pus", "gun-batimi"], "gercekci": [], "sunum": None},
    "gece": {"profiller": ["gece"], "gercekci": [], "sunum": None},
}
SUNUM_SAT_PAYI = 0.05  # sunum için ayrı örnek yoksa: gerçekçi doygunluk üst sınırı + bu pay


def band(values, digits):
    lo, p10, p90, hi = np.percentile(values, [0, 10, 90, 100])
    q = 10.0 ** digits
    r = lambda x: round(float(x), digits)
    down = lambda x: round(float(np.floor(x * q) / q), digits)  # dış bant dışa doğru yuvarlanır ki
    up = lambda x: round(float(np.ceil(x * q) / q), digits)     # kaynak görsellerin hiçbiri dışarıda kalmasın
    return {"ic": [r(p10), r(p90)], "dis": [down(lo), up(hi)]}


def limits(stats, boards):
    imgs = [i for b in boards for i in stats.get(b, {}).get("images", [])]
    if not imgs:
        return {"sat": None, "stops": None, "cct": None, "clip_lo": None, "clip_hi": None,
                "ornek": 0, "kaynak": [], "durum": "gecici"}
    col = lambda k: [i[k] for i in imgs if i[k] is not None]
    out = {"sat": band(col("sat"), 2), "stops": band(col("stops"), 1), "cct": band(col("cct_all"), -2)}
    for k in ("clip_lo", "clip_hi"):
        v = col(k)
        out[k] = {"ic_max": round(float(np.percentile(v, 90)), 3), "dis_max": round(float(np.ceil(max(v) * 1000) / 1000), 3)}
    out.update(ornek=len(imgs), kaynak=boards, durum="kalibre" if len(imgs) >= MIN_N else "gecici")
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    stats = json.loads(STATS.read_text(encoding="utf-8"))
    result = {
        "_aciklama": "Bu dosya tools/calibrate_limits.py ile references/stats.json içinden üretilir; elle düzenlenmez. "
                     "ic = görsellerin yüzde 10 ile 90 dilimi (geçti). dis = görülen en küçük ve en büyük değer "
                     "(iç bandın dışında ama bunun içinde: sınırda; bunun da dışında: kaldı). "
                     "durum: kalibre = en az %d görsele dayanır; gecici = daha azına dayanır ya da ölçüm yok. "
                     "null = sınır yok, ölçülür ama yargılanmaz." % MIN_N,
        "tavsiye": ["cct"],
        "_tavsiye_aciklama": "Renk sıcaklığı tüm karenin ortalamasından hesaplanır ve gökyüzü ya da bitki oranına "
                             "göre çok değişir. Kapıyı kapatmaz; aralık dışı değer yalnızca uyarı olarak bildirilir.",
        "aileler": {},
    }
    for name, fam in FAMILIES.items():
        real = limits(stats, fam["gercekci"])
        if fam["sunum"]:
            show = limits(stats, fam["sunum"])
        else:
            show = json.loads(json.dumps(real))
            show["durum"] = "gecici"
            show["kaynak"] = ["gercekci sınırından türetildi"]
            if show["sat"]:
                for key in ("ic", "dis"):
                    show["sat"][key][1] = round(show["sat"][key][1] + SUNUM_SAT_PAYI, 2)
        result["aileler"][name] = {"profiller": fam["profiller"], "gercekci": real, "sunum": show}
        for setting, lim in (("gercekci", real), ("sunum", show)):
            sat = lim["sat"]["ic"] if lim["sat"] else "-"
            print(f"{name:11s} {setting:9s} örnek {lim['ornek']:3d}  {lim['durum']:8s}  doygunluk iç bant {sat}")
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Yazıldı: {OUT.as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
