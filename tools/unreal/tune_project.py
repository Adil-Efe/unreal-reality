"""Hazır projeyi doku ve model değiştirmeden, yalnızca ayarlarla gerçeğe yaklaştırır (E yolu, flow/ayar-yolu.md).

Kullanım:
  python tune_project.py <ayar.json> --tara      malzemeleri ve lambaları okur, renkleri ölçer, sınıflar, planı yazar
  python tune_project.py <ayar.json> --uygula    türev malzemeleri kurup atar, rengi yeniden ölçüp düzeltir, lambaları ayarlar
  python tune_project.py <ayar.json> --geri      seviyedeki bütün değişiklikleri eski haline döndürür

Ayar dosyası:
{"proje": "<proje klasörü>", "seviye": "/Game/.../Calisma", "klasor": "<veri>/ayar", "kapsam": ["malzeme", "bitki_rengi", "lamba"],
 "sinif": {"MI_Adi": "tas"}, "atla": ["MI_Adi"], "ek": {"MI_Adi": {"UA_Kabartma": 1.8}}}
"kit": türevlerin yazılacağı /Game klasörü (varsayılan /Game/UR_Kit). "sinif", "atla" ve "ek" elle düzeltmedir ve her zaman önce gelir. Işık ve render render_frames.py'nin işidir.

--tara, <klasor>/plan.md yazar: her malzemenin sınıfı, ölçülen rengi, verilecek ayar, "emin değil" işareti. Uygulamadan önce okunur;
emin olunmayan malzemeye "sinif" ile sınıfı verilene kadar dokunulmaz.
Unreal açık ve çalışma seviyesi yüklü olmalı. Dokular, modeller ve asıl malzemeler değişmez (inside/tune_apply.py).

Çıkış kodu: 0 = tamam, 1 = tamamlandı ama bakılması gereken malzeme var, 2 = çalışamadı.
"""
import argparse
import json
import math
import re
import sys
import time
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ue

RULES = json.loads((Path(__file__).parent / "tuning.json").read_text(encoding="utf-8"))
CLASSES, PHYSICS = RULES["siniflar"], RULES["fizik"]
LUMA = (.2126, .7152, .0722)
PLANTS = ("yaprak", "cali", "cim")


def short(path):
    return path.rsplit("/", 1)[-1]


def words(text):
    text = unicodedata.normalize("NFKD", text.replace("ı", "i")).encode("ascii", "ignore").decode()
    return {w.lower() for w in re.findall(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+", text)}


def luma(rgb):
    return sum(a * b for a, b in zip(LUMA, rgb))


def pending(measure):
    """Derlenmesi bitmemiş malzeme motorun gri kareli yedeğiyle okunur; bu değer malzemenin değildir."""
    if not measure:
        return False  # kadrajda görünmeyecek kadar küçük parça; beklemek değiştirmez
    r, g, _ = measure["renk"]
    return abs(r - g) < .0006 and .09 < r < .145


def classify(path, item):
    """(sınıf, emin mi). Ad en ağır basar; model, aktör ve klasör adı yardımcıdır; gölgeleme türü daraltır."""
    shading, blend = item["oz"]["shading_model"], item["oz"]["blend_mode"]
    score = {}
    sources = [(3, words(short(path))), (1, words(short(item["ana"]))), (1, words(" ".join(item["modeller"]))),
               (1, words(" ".join(item["aktorler"]))), (1, words(path.rsplit("/", 1)[0]))]
    for name, rule in CLASSES.items():
        score[name] = sum(w for w, found in sources if found & set(rule["kelimeler"]))
    if "FOLIAGE" in shading:
        allowed = [c for c in ("cim", "cali", "yaprak", "kabuk", "kumas") if score[c]] or ["yaprak"]
    elif "TRANSLUCENT" in blend or "THIN" in shading:
        allowed = [c for c in ("su", "isiyan") if score[c] >= 3] or ["cam"]
    else:
        allowed = [c for c in score if c != "cam" or score[c] >= 3]
    best = max(allowed, key=lambda c: score[c])
    if best in PLANTS and "FOLIAGE" not in shading and score[best] < 3 and item["oz"]["blend_mode"] == "BLEND_OPAQUE":
        best = "kabuk" if score["kabuk"] else "diger"  # ağaç modelinin opak parçası yaprak sayılmaz
    if best == "yaprak" and score["cali"]:
        best = "cali"
    if not score[best] and best not in ("cam", "yaprak"):
        return "diger", False
    named = words(short(path))
    if best in PLANTS and named & set(CLASSES["kabuk"]["kelimeler"]) and not named & {"leaf", "leaves", "yaprak", "grass", "cim"}:
        return "kabuk", True  # "TreeOakBark": ağaç adı değil, parça adı belirler
    ties = [c for c in allowed if c != best and score[c] == score[best]]
    return best, score[best] >= 3 and not ties


def settings(kind, measure, green_allowed):
    """Sınıfın ayarları ve ölçüme göre hesaplanan renk; (ayar, hedef renk, not)."""
    rule, notes = CLASSES[kind], []
    out = dict(rule.get("ayar", {}))
    out["UA_RenkUst"] = 1 if rule.get("metal") else PHYSICS["en_acik"]
    if not measure:
        return out, None, ["rengi ölçülemedi: yalnızca pürüz, parlama ve kabartma"]
    rgb = [max(v, 1e-4) for v in measure["renk"]]
    out["UA_Orta"], goal = [round(v, 4) for v in rgb], list(rgb)
    if "oran" in rule:
        ratio = measure["p90"] / max(measure["p10"], 5e-4)
        out["UA_Kontrast"] = round(min(rule["kontrast_ust"], max(1, math.log(rule["oran"]) / math.log(max(ratio, 1.02)))), 3)
    if "yesil" in rule and green_allowed:
        y, (r, g, b) = rule["yesil"], rgb
        if r > g * 1.05:
            notes.append("yeşil değil, rengine dokunulmadı")
        else:
            gain = min(y["kat_ust"], y["hedef"] / g) if g < y["bant"][0] else 1
            goal = [r * gain, g * gain, max(b * gain, min(y["mavi"] * g * gain, b * gain * 3.7))]
            if gain > 1:
                notes.append(f"yeşil {gain:.1f} kat açılır")
    elif not rule.get("metal") and luma(rgb) < PHYSICS["en_koyu"]:
        gain = PHYSICS["en_koyu"] / max(luma(rgb), .004)
        goal = [v * gain for v in rgb]
        notes.append("saf siyaha yakın, en koyu sınıra çekilir")
    top = max(goal)
    if top > out["UA_RenkUst"]:
        goal = [v * out["UA_RenkUst"] / top for v in goal]
        notes.append("fiziksel üst sınıra çekilir (T06)")
    out["UA_Ton"] = [round(g / v, 4) for g, v in zip(goal, rgb)]
    if kind in PLANTS and out["UA_Ton"] != [1, 1, 1]:
        out["UA_GecirTon"] = [round(min(v, 2.5), 3) for v in out["UA_Ton"]]
    return out, [round(v, 4) for v in goal], notes


class Tune:
    def __init__(self, data):
        self.data, self.folder = data, Path(data["klasor"])
        self.folder.mkdir(parents=True, exist_ok=True)
        self.record = self.folder / "geri-alma.json"
        self.scope = set(data.get("kapsam", ["malzeme", "bitki_rengi", "lamba"]))

    def inside(self, script, **arg):
        return ue.run(self.data["proje"], [ue.INSIDE / "common.py", ue.INSIDE / script], {"seviye": self.data["seviye"], **({"kit": self.data["kit"]} if "kit" in self.data else {}), **arg}, wait=120)

    def measure(self, only=None, patience=60):
        """Tarama; derlenmesi süren malzemeler bitene kadar ya da patience saniye dolana kadar yeniden ölçülür."""
        temp, begin = self.folder / "_tarama.json", time.time()
        print(self.inside("tune_scan.py", cikti=temp.as_posix(), **({"yalniz": only} if only else {})).splitlines()[-1], flush=True)
        scan = json.loads(temp.read_text(encoding="utf-8"))
        items, left = scan["malzemeler"], None
        while True:
            wait = [y for y, m in items.items() if (not only or y in only) and "olcum" in m and pending(m["olcum"])]
            if not wait or time.time() - begin > patience or len(wait) == left and time.time() - begin > patience / 2:
                break
            left = len(wait)
            time.sleep(6)
            self.inside("tune_scan.py", cikti=temp.as_posix(), yalniz=wait)
            again = json.loads(temp.read_text(encoding="utf-8"))["malzemeler"]
            for y in wait:
                items[y]["olcum"] = again.get(y, {}).get("olcum")
        for y in wait:
            items[y]["olcum"] = None
        temp.unlink()
        return scan

    def plan(self):
        if self.record.exists() and json.loads(self.record.read_text(encoding="utf-8")).get("malzeme"):
            raise ValueError("bu seviyede ayar zaten uygulanmış; yeniden taramak için önce --geri")
        scan = self.measure()
        rows, manual = {}, self.data.get("sinif", {})
        for path, item in scan["malzemeler"].items():
            name = short(path)
            if item["oz"]["material_domain"] != "MD_SURFACE" or not path.startswith("/Game/") or name == "M_UA_Siyah":
                continue
            if item["tip"] == "MaterialInstanceDynamic" or "UNLIT" in item["oz"]["shading_model"]:
                continue  # çalışırken üretilen (gökyüzü, yol eklentisi) ya da ışıksız malzeme
            kind, sure = (manual[name], True) if name in manual else classify(path, item)
            stop = "elle atlandı" if name in self.data.get("atla", []) else CLASSES[kind].get("dokunma")
            if not sure and not stop:
                stop = "sınıfı belirsiz, dokunulmaz; gerekiyorsa ayar dosyasında `sinif` ile ver"
            row = rows[path] = {"sinif": kind, "emin": sure, "adet": item["adet"], "olcum": item.get("olcum"), "not": [stop] if stop else []}
            if not stop:
                row["ayar"], row["hedef"], row["not"] = settings(kind, item.get("olcum"), "bitki_rengi" in self.scope)
                row["ayar"].update(self.data.get("ek", {}).get(name, {}))
        self.borrow(rows, scan["malzemeler"])
        out = {"seviye": scan["seviye"], "uds": scan["uds"], "gokyuzu": scan["gokyuzu"], "malzemeler": rows, "lambalar": scan["lambalar"]}
        (self.folder / "plan.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
        self.table(out)
        doubtful = sum(not r["emin"] for r in rows.values())
        print(f"plan: {len(rows)} malzeme, {doubtful} tanesinde sınıf belirsiz, lamba {len(scan['lambalar'])}; {(self.folder / 'plan.md').as_posix()}")
        return 1 if doubtful else 0

    @staticmethod
    def borrow(rows, items):
        """Ölçülemeyecek kadar küçük yaprak parçası, aynı paketteki ölçülmüş kardeşinin renk katını alır; yoksa ağaç iki tonlu kalır."""
        for y, r in rows.items():
            if r["sinif"] not in PLANTS or r["olcum"] or not r.get("ayar"):
                continue
            kin = [k for k, v in rows.items() if v["sinif"] == r["sinif"] and v["olcum"] and items[k]["ana"] == items[y]["ana"]]
            kin = [k for k in kin if short(k) == short(y)]  # başka adlı kardeş mor ya da kırmızı yapraklı olabilir
            if kin:
                gains = sorted((rows[k]["ayar"]["UA_Ton"] for k in kin), key=lambda t: t[1])
                r["ayar"]["UA_Ton"] = gains[len(gains) // 2]
                r["not"] = [f"ölçülemedi, renk katı {short(kin[0])} kardeşinden"]

    def table(self, out):
        text = ["# Ayar planı", "", f"Seviye: `{out['seviye']}`. Uygulamadan önce oku; yanlış sınıfı ayar dosyasındaki `sinif` ile düzelt, yeniden tara.", "",
                "| Malzeme | Yüzey | Sınıf | Ölçülen renk | Açık/koyu | Kontrast | Not |", "|---|---|---|---|---|---|---|"]
        for path, r in sorted(out["malzemeler"].items(), key=lambda x: (x[1]["emin"], x[1]["sinif"], -x[1]["adet"])):
            m = r["olcum"]
            text.append("| " + " | ".join([
                short(path), str(r["adet"]), r["sinif"] + ("" if r["emin"] else " (emin değil)"),
                " / ".join(f"{v:.3f}" for v in m["renk"]) if m else "-", f"{m['p90'] / max(m['p10'], 5e-4):.1f}" if m else "-",
                str(r.get("ayar", {}).get("UA_Kontrast", "-")), "; ".join(r["not"])]) + " |")
        (self.folder / "plan.md").write_text("\n".join(text) + "\n", encoding="utf-8")

    def apply(self):
        plan = json.loads((self.folder / "plan.json").read_text(encoding="utf-8"))
        if plan["seviye"] != self.data["seviye"]:
            raise ValueError("plan başka seviyenin; önce --tara")
        rows = {y: r for y, r in plan["malzemeler"].items() if r.get("ayar")}
        report, drift = {"atlanan": {}}, {}
        if self.scope & {"malzeme", "bitki_rengi"}:
            values = {y: dict(r["ayar"]) for y, r in rows.items() if "malzeme" in self.scope or r["sinif"] in PLANTS}
            names = list(values)
            for i in range(0, len(names), 40):  # her çağrı kısa kalsın, yarıda kesilirse kayıt elde olsun
                text = self.inside("tune_apply.py", plan={y: values[y] for y in names[i:i + 40]}, kayit=self.record.as_posix()).splitlines()[-1]
                report["atlanan"].update(json.loads(text.split("atlanan ", 1)[1]))
                print(text[:text.index(" atlanan")], flush=True)
            new = json.loads(self.record.read_text(encoding="utf-8"))["malzeme"]
            for step in range(2):  # kontrast ve ton farkı ortalamayı kaydırır; ölçüp geri getir
                scan = self.measure([new[y] for y in names if y in new and rows[y]["olcum"]], 120)["malzemeler"]
                fix = {}
                for y in names:
                    m = scan.get(new.get(y), {}).get("olcum")
                    if not m or not rows[y].get("hedef"):
                        continue
                    floor = max(.3 * luma(rows[y]["hedef"]), .004)  # neredeyse sıfır kanalın oranı bir şey söylemez
                    drift[y] = max(abs(a - b) / max(b, floor) for a, b in zip(m["renk"], rows[y]["hedef"]))
                    if drift[y] > .04:
                        values[y]["UA_Ton"] = [round(t * min(2, max(.5, max(g, .002) / max(a, .002))), 4) for t, g, a in zip(values[y]["UA_Ton"], rows[y]["hedef"], m["renk"])]
                        fix[y] = values[y]
                    rows[y]["sonra"] = m
                if not fix or step:
                    break
                self.inside("tune_apply.py", plan=fix, kayit=self.record.as_posix())
                print("renk düzeltilen", len(fix), flush=True)
        if "lamba" in self.scope:
            print(self.inside("tune_lamps.py", kayit=self.record.as_posix()).splitlines()[-1])
        far = {short(y): round(d, 2) for y, d in drift.items() if d > .1}
        report.update({"malzemeler": rows, "renk_sapmasi": far, "olculmeyen": [short(y) for y in rows if not rows[y].get("sonra")]})
        (self.folder / "sonuc.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"uygulandı: {len(rows) - len(report['atlanan'])} malzeme; atlanan {len(report['atlanan'])}; hedef renkten %10'dan çok sapan {far}")
        for y, why in report["atlanan"].items():
            print("  atlandı", short(y), "-", why)
        return 1 if far or report["atlanan"] else 0

    def undo(self):
        if not self.record.exists():
            raise ValueError("geri alınacak kayıt yok")
        print(self.inside("tune_undo.py", kayit=self.record.as_posix()).splitlines()[-1])
        self.record.rename(self.record.with_name(f"geri-alindi-{int(time.time())}.json"))
        return 0


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ayar")
    what = ap.add_mutually_exclusive_group(required=True)
    for name in ("tara", "uygula", "geri"):
        what.add_argument("--" + name, action="store_true")
    a = ap.parse_args()
    try:
        data = json.loads(Path(a.ayar).read_text(encoding="utf-8"))
        unknown = set(data.get("sinif", {}).values()) - set(CLASSES)
        if unknown:
            raise ValueError(f"bilinmeyen sınıf: {unknown}")
        job = Tune(data)
        return job.plan() if a.tara else job.apply() if a.uygula else job.undo()
    except ue.UnrealError as e:
        print(f"ÇALIŞMADI: {e}")
        return 2
    except (OSError, ValueError, KeyError) as e:
        print(f"ÇALIŞMADI: {type(e).__name__}: {e}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
