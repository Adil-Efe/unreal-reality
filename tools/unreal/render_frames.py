"""Çekim listesindeki kareleri sırayla alır; çökerse Unreal'i açıp kaldığı kareden sürer.

Kullanım:
  python render_frames.py <çekim.json> [--poz | --deneme] [--bitis 09:00]

Çekim dosyası:
{
 "proje": "<proje klasörü>", "seviye": "/Game/.../Calisma", "klasor": "<veri>/render/2026-12-30-1",
 "en": 3840, "boy": 2160, "ham_ornek": 2048, "temiz_ornek": 768, "ayrinti": true,
 "gruplar": [{"durum": "UR_Isik_P01", "aile": "gunduz", "isik": {"enlem": 41.1, "boylam": 29.0, "tarih": [2026, 7, 15],
              "kuzey": 0}, "kareler": [{"kamera": "CAM_07", "ad": "K01_P01"}]}]
}
"kuzey": kuzeyin Unreal'deki yaw açısı. "saat" yazılmazsa durumun güneş yüksekliğinden hesaplanır.
"yontem": "PT" (varsayılan) ya da "LUMEN"; Lumen'de tek geçiş alınır.
"yeniden_ac": false ise çöken Unreal açılmaz, iş durur. "asiliyi_kapat": true ise cevap vermeyen
Unreal kapatılıp yeniden açılır; yalnızca bu betiğin kendi açtığı süreç kapatılır.

Sıra: --poz her karenin pozunu küçük karelerle ayarlayıp çekim dosyasına yazar, --deneme bakılacak
kareleri alır, seçeneksiz çalıştırma final alır.

Kare başına: ince ayrıntı istenir, ham ve temiz kare alınır, birleştirilir (RK12), ölçülür.
Bitmiş kare yeniden alınmaz; aynı komut yarım işi sürdürür. --deneme: uzun kenar 1280, tek
temiz geçiş, dosya adına _deneme eklenir. --bitis: o saatten sonra yeni kareye başlanmaz.
Çöken kare ikinci kez hafif alınır (yarı örnek, uzak küçük bitkiler elenir), yeniden çökerse atlanır; toplam beşinci çökmede iş durur
(policies/cokme-korumasi.md). Durum: <klasor>/durum.jsonl

Çıkış kodu: 0 = hepsi alındı, 1 = eksik kare var, 2 = başlayamadı.
"""
import argparse
import json
import math
import subprocess
import sys
import time
from datetime import date, datetime, timedelta
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(1, str(Path(__file__).resolve().parent.parent))
import combine_frames
import sun_position
import ue

STATES = json.loads((Path(__file__).parent / "light_states.json").read_text(encoding="utf-8"))
MEASURE = Path(__file__).resolve().parent.parent / "measure_frame.py"
FRAME_LIMIT, TOTAL_LIMIT = 2, 5
POZ_RANGE, POZ_SAMPLES = 1.5, 96  # karenin pozu grubunkinden en çok bu kadar ayrılır (EV)
LIMITS = json.loads((MEASURE.parent.parent / "profiles/sinirlar.json").read_text(encoding="utf-8"))["aileler"]
LIGHTER = {"r.RayTracing.Culling": 1, "r.RayTracing.Geometry.InstancedStaticMeshes.Culling": 1,
           "r.RayTracing.Geometry.InstancedStaticMeshes.CullAngle": 0.5}  # ekran kartı belleğini azaltır


def hour_for(light, state):
    """Durumun güneş yüksekliğini o konum ve günde veren yerel saat (ondalık)."""
    day = date(*light["tarih"])
    height = lambda m: sun_position.sun(light["enlem"], light["boylam"], day, m, light.get("saat_dilimi", 3))[1]
    noon = max(range(600, 900), key=height)
    half = range(noon, 1440) if state["dilim"] == "aksam" else range(0, noon + 1)
    best = min(half, key=lambda m: abs(height(m) - state["gunes_yukseklik"]))
    if abs(height(best) - state["gunes_yukseklik"]) > 1:
        raise ValueError(f"{day} günü güneş {state['gunes_yukseklik']}° yüksekliğe gelmiyor; tarihi ya da durumu değiştir")
    return round(best / 60, 3)


class Job:
    def __init__(self, path, data, trial, exposing, end):
        self.path, self.data, self.trial, self.exposing, self.end = Path(path), data, trial or exposing, exposing, end
        self.folder = Path(data["klasor"])
        self.folder.mkdir(parents=True, exist_ok=True)
        self.crashes, self.light, self.lighter, self.own = 0, None, False, None
        self.longest = {}  # (örnek, giderici): en uzun geçiş, sn
        self.long = 1280 if self.trial else max(data["en"], data["boy"])
        scale = self.long / max(data["en"], data["boy"])
        self.size = {"en": round(data["en"] * scale / 2) * 2, "boy": round(data["boy"] * scale / 2) * 2}

    def note(self, **row):
        row = {"zaman": datetime.now().isoformat(timespec="seconds"), **row}
        with open(self.folder / "durum.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(" ".join(f"{k}={v}" for k, v in row.items()), flush=True)

    def inside(self, script, **arg):
        return ue.run(self.data["proje"], [ue.INSIDE / "common.py", ue.INSIDE / script],
                      {"seviye": self.data["seviye"], **({"kit": self.data["kit"]} if "kit" in self.data else {}), **arg}, wait=60)

    def set_light(self, group, item):
        light, state = dict(group["isik"]), STATES[group["durum"]]
        if "saat" not in light and "gunes_yukseklik" in state:
            light["saat"] = hour_for(light, state)
        if "poz" in item:
            light["poz"] = item["poz"]
        if self.light == (group["durum"], light):
            return
        text = self.inside("light.py", durum=state, kaydet=True, **light)
        self.light = (group["durum"], light)
        self.note(isik=group["durum"], sonuc=text.splitlines()[-1])
        time.sleep(8)  # gökyüzü ve gölgeler otursun

    def shoot(self, camera, name, samples, denoise):
        """Tek geçiş; bitince PNG yolunu döndürür."""
        done, image = self.folder / f"{name}.json", self.folder / f"{name}.png"
        if done.exists() and image.exists() and json.loads(done.read_text(encoding="utf-8"))["tamam"]:
            return image
        for old in (done, image):  # yarım kalan geçişin kendi artığı
            if old.exists():
                old.rename(old.with_name(f"{old.stem}_yarim_{int(time.time())}{old.suffix}"))
        queue = dict(self.data.get("kuyruk", {}))
        if self.lighter:
            samples = max(64, samples // 2)
            queue["ek_ayar"] = {**queue.get("ek_ayar", {}), **LIGHTER}
        self.inside("queue.py", kamera=camera, klasor=self.folder.as_posix(), ad=name, ornek=samples, giderici=denoise,
                    yol=self.data.get("yontem", "PT"), **self.size, **queue)
        begin, project = time.time(), ue.project_file(self.data["proje"])
        # Yavaş kare ile asılı kare dışarıdan ayırt edilemiyor: sınır, aynı türden en uzun geçişin 4 katı.
        limit, kind = self.data.get("kare_siniri", 1200), (samples, denoise)
        if kind in self.longest:
            limit = min(limit, max(600, 4 * self.longest[kind]))
        while not done.exists():
            time.sleep(2)
            if time.time() - begin > limit:
                raise ue.UnrealError(4, f"{limit} saniyede bitmedi")
            if int(time.time() - begin) % 10 < 2 and not ue.alive(project):
                raise ue.UnrealError(3, "render sırasında kapandı; " + ue.crash_note(project, begin))
        if not json.loads(done.read_text(encoding="utf-8"))["tamam"] or not image.exists():
            raise ue.UnrealError(1, "render tamamlanmadı")
        self.longest[kind] = max(self.longest.get(kind, 0), time.time() - begin)
        return image

    def frame(self, group, item):
        name = item["ad"] + ("_deneme" if self.trial else "")
        final = self.folder / f"{name}.png"
        if final.exists() and (self.folder / f"{name}.olcum.txt").exists():
            return
        self.set_light(group, item)
        begin = time.time()
        if self.data.get("ayrinti", True):
            for stage, pause in (("golge", 3), ("kamera", self.data.get("ayrinti_sn", 9))):
                self.inside("detail.py", kamera=item["kamera"], asama=stage)
                time.sleep(pause)
        clean = self.shoot(item["kamera"], name + "_temiz", self.data.get("temiz_ornek", 768), True)
        if not final.exists():
            if self.trial or self.data.get("yontem") == "LUMEN":
                final.write_bytes(clean.read_bytes())
            else:
                glass = self.folder / f"{name}_cam.json"
                try:
                    self.inside("glass.py", kamera=item["kamera"], cikti=glass.as_posix())
                except ue.UnrealError as e:
                    if e.code != 1:
                        raise
                    glass = None  # maske olmadan da kare çıkar; yalnızca camda tane kalabilir
                    self.note(kare=name, cam_maskesi=str(e)[-300:])
                raw = self.shoot(item["kamera"], name + "_ham", self.data.get("ham_ornek", 2048), False)
                with combine_frames.Image.open(raw) as a, combine_frames.Image.open(clean) as b:
                    combine_frames.combine(a.convert("RGB"), b.convert("RGB"), glass)[0].save(final)
        check = subprocess.run([sys.executable, str(MEASURE), str(final), "--aile", group["aile"]],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
        (self.folder / f"{name}.olcum.txt").write_text(check.stdout, encoding="utf-8")
        self.note(kare=name, sure=round(time.time() - begin), hafif=self.lighter,
                  tasan_gb=ue.spilled(ue.alive(ue.project_file(self.data["proje"]))), olcum={0: "GEÇTİ", 1: "KALDI"}.get(check.returncode, "ÖLÇÜLEMEDİ"))

    def expose(self, group, item):
        """Karenin pozunu gerçek fotoğrafların ortalama parlaklık bandına getirir.

        Güneş batmışsa poz durumdakinden daha aydınlık yapılmaz: karanlık sahneyi banda çekmek
        göğü açar (T32). Karanlık kalan akşam karesi olduğu gibi kaydedilir, bant=False yazılır."""
        if "poz" in item:
            return
        base = group["isik"].get("poz", STATES[group["durum"]]["poz"])
        low, high = LIMITS[group["aile"]]["gercekci"]["mean"]["ic"]
        poz, seen = base, []
        for step in range(3):
            self.set_light(group, {"poz": poz})
            image = self.shoot(item["kamera"], f"{item['ad']}_poz{step + 1}_{poz:.2f}".replace(".", "p"), POZ_SAMPLES, True)
            check = subprocess.run([sys.executable, str(MEASURE), str(image), "--aile", group["aile"], "--json"],
                                   capture_output=True, text=True, encoding="utf-8", errors="replace")
            mean = json.loads(check.stdout)["olcum"]["mean"]
            seen.append(round(mean, 3))
            if low <= mean <= high or step == 2:
                break
            goal = low * 1.2 if mean < low else high * .85
            brighter = 0 if STATES[group["durum"]].get("gunes_yukseklik", 90) < 0 else POZ_RANGE
            new = min(base + POZ_RANGE, max(base - brighter, poz - math.log2(goal / max(mean, 1e-3))))
            if abs(new - poz) < .05:
                break
            poz = new
        item["poz"] = round(poz, 2)
        self.path.write_text(json.dumps(self.data, ensure_ascii=False, indent=1), encoding="utf-8")
        self.note(kare=item["ad"], poz=item["poz"], ortalama=seen, bant=low <= seen[-1] <= high)

    def close_hung(self):
        """Cevap vermeyen Unreal'i kapatır; yalnızca bu betik açtıysa ve izin verildiyse."""
        pid = ue.alive(ue.project_file(self.data["proje"]))
        if not self.data.get("asiliyi_kapat") or not pid or pid != self.own:
            return False
        subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], capture_output=True)
        return True

    def recover(self, error):
        """Çökmeden sonra Unreal'i açar. False: iş durmalı."""
        self.crashes += 1
        self.light = None
        self.note(coktu=str(error)[:500], toplam=self.crashes)
        if self.crashes >= TOTAL_LIMIT or not self.data.get("yeniden_ac", True):
            return False
        for _ in range(12):  # çöken süreç kapanıp belleği bıraksın
            if not ue.alive(ue.project_file(self.data["proje"])):
                break
            time.sleep(5)
        return self.open()

    def open(self):
        """Unreal'i çalışma seviyesiyle açar. False: açılamadı, iş durmalı."""
        for _ in range(self.data.get("takili_bekle", 300) // 10):
            if not ue.editors(stuck=True):
                break
            time.sleep(10)
        else:
            self.note(durdu="kapatılan Unreal ekran kartında takılı kaldı ve belleği bırakmıyor (C06); "
                            "bilgisayar yeniden başlatılmalı, sonra aynı komut kaldığı kareden sürer",
                      surec=[p for p, _ in ue.editors(stuck=True)])
            return False
        try:
            self.note(acildi=ue.start(self.data["proje"], self.data["seviye"]))
            self.own = ue.alive(ue.project_file(self.data["proje"]))
        except ue.UnrealError as e:
            self.note(acilamadi=str(e)[:400])
            return False
        return True

    def run(self):
        missing = 0
        if not ue.alive(ue.project_file(self.data["proje"])) and self.data.get("yeniden_ac", True):
            if not self.open():  # baştan kapalıysa çökme sayılmaz, kare yarı örneğe düşmez
                return 1
        for group in self.data["gruplar"]:
            for item in group["kareler"]:
                crashed = False
                for attempt in range(1, FRAME_LIMIT + 1):
                    if self.end and datetime.now() >= self.end:
                        self.note(durdu="bitiş saati geldi")
                        return 1
                    self.lighter = crashed
                    try:
                        (self.expose if self.exposing else self.frame)(group, item)
                        break
                    except ue.UnrealError as e:
                        gone = e.code == 3 or not ue.alive(ue.project_file(self.data["proje"]))
                        if e.code == 4 and self.close_hung():
                            gone = True
                        if gone:
                            crashed = True
                            if not self.recover(e):
                                return 1
                        else:
                            self.note(kare=item["ad"], hata=str(e)[-500:])
                            if e.code == 4:  # asılı render, süreç bizim değil: kapatmak kullanıcının işi
                                return 1
                        if attempt == FRAME_LIMIT:
                            self.note(kare=item["ad"], durum="insan-gozu-gerekli")
                            missing += 1
        try:
            self.inside("detail.py", asama="geri")
        except ue.UnrealError:
            pass
        return 1 if missing else 0


def end_time(text):
    if not text:
        return None
    hour, minute = map(int, text.split(":"))
    end = datetime.now().replace(hour=hour, minute=minute, second=0, microsecond=0)
    return end if end > datetime.now() else end + timedelta(days=1)


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cekim")
    ap.add_argument("--deneme", action="store_true")
    ap.add_argument("--poz", action="store_true")
    ap.add_argument("--bitis")
    a = ap.parse_args()
    try:
        data = json.loads(Path(a.cekim).read_text(encoding="utf-8"))
        names = [k["ad"] for g in data["gruplar"] for k in g["kareler"]]
        if len(names) != len(set(names)):
            raise ValueError("aynı kare adı iki kez geçiyor")
        unknown = {g["durum"] for g in data["gruplar"]} - set(STATES)
        if unknown:
            raise ValueError(f"light_states.json içinde yok: {unknown}")
        final = not a.deneme and not a.poz and data.get("yontem", "PT") == "PT" and data.get("en", 3840) >= 3840
        if final and len(ue.editors()) > 1 and not data.get("iki_unreal"):
            raise ValueError("birden çok Unreal açık; 4K Path Tracer belleği sistem belleğine taşar ve "
                             "kare çok yavaşlar (C05). Ötekini kapat ya da çekime \"iki_unreal\": true yaz")
        return Job(a.cekim, data, a.deneme, a.poz, end_time(a.bitis)).run()
    except (OSError, ValueError, KeyError) as e:
        print(f"BAŞLAYAMADI: {type(e).__name__}: {e}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
