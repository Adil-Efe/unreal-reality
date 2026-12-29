# Ayar yolu: var olan lambaların yayılım ayarları. Lamba eklenmez, silinmez; şiddet ve renk değişmez. common.py'den sonra.
# ARG: seviye, kayit, kaynak_cm (3), menzil_lux (0.05), menzil_ust (4000 cm), menzil_sayi (300), kaydet
# Kaynak yarıçapı 0 olan lamba keskin kenarlı gölge verir. Menzil, ışık menzil_lux değerine düşene kadar uzatılır (6. tur: lambalar 6-15 m'de
# kesiliyordu). Lamba sayısı menzil_sayi değerini aşarsa menzile dokunulmaz: her lamba her noktaya ulaşırsa kare gürültülenir ve yavaşlar.
import json


def lambalar():
    sinir()
    kayit = json.load(open(ARG["kayit"], encoding="utf-8")) if os.path.exists(ARG["kayit"]) else {"seviye": ARG["seviye"], "yuzeyler": [], "malzeme": {}}
    assert kayit["seviye"] == ARG["seviye"], "geri alma dosyası başka seviyenin"
    bilinen = {(s["aktor"], s["bilesen"]) for s in kayit.get("lambalar", [])}
    L = [(a, c) for a in AKTOR.get_all_level_actors() if "UR_ESKI" not in [str(t) for t in a.tags] for c in a.get_components_by_class(unreal.LocalLightComponent)]
    uzat, n = len(L) <= ARG.get("menzil_sayi", 300), 0
    for a, c in L:
        yeni = {}
        if isinstance(c, unreal.PointLightComponent) and c.get_editor_property("source_radius") < .5:
            yeni["source_radius"] = float(ARG.get("kaynak_cm", 3))
        if not c.get_editor_property("cast_shadows"):
            yeni["cast_shadows"] = True
        if uzat and c.get_editor_property("use_inverse_squared_falloff" if isinstance(c, unreal.PointLightComponent) else "visible"):
            v, b = c.get_editor_property("intensity"), c.get_editor_property("intensity_units")
            U = unreal.LightUnits
            cd = {U.CANDELAS: v, U.LUMENS: v / (math.pi if isinstance(c, unreal.RectLightComponent) else 4 * math.pi), U.UNITLESS: v / 625.}.get(b, 0)
            r = min(ARG.get("menzil_ust", 4000), 100 * math.sqrt(max(cd, 0) / ARG.get("menzil_lux", .05)))
            if r > c.get_editor_property("attenuation_radius") * 1.05:
                yeni["attenuation_radius"] = r
        if yeni:
            if (a.get_path_name(), c.get_name()) not in bilinen:
                kayit.setdefault("lambalar", []).append({"aktor": a.get_path_name(), "bilesen": c.get_name(), "eski": {p: c.get_editor_property(p) for p in
                                                         ("attenuation_radius", "cast_shadows") + (("source_radius",) if isinstance(c, unreal.PointLightComponent) else ())}})
            for p, v in yeni.items():
                c.set_editor_property(p, v)
            n += 1
    os.makedirs(os.path.dirname(ARG["kayit"]), exist_ok=True)
    with open(ARG["kayit"], "w", encoding="utf-8") as f:
        json.dump(kayit, f, ensure_ascii=False, indent=0)
    if ARG.get("kaydet", True):
        assert SEVIYE.save_current_level(), "seviye kaydedilemedi"
    print("lamba", len(L), "degisen", n, "menzil", "uzatildi" if uzat else "dokunulmadi (lamba cok)")


lambalar()
