# Ayar yolu: tune_apply.py'nin ve tune_lamps.py'nin seviyede değiştirdiği her şeyi kayıttaki eski haline döndürür. common.py'den sonra.
# ARG: seviye, kayit, kaydet. Türev varlıklar silinmez, yalnızca kullanılmaz olur.
import json


def geri():
    sinir()
    kayit = json.load(open(ARG["kayit"], encoding="utf-8"))
    assert kayit["seviye"] == ARG["seviye"], "geri alma dosyası başka seviyenin"
    A = {a.get_path_name(): a for a in AKTOR.get_all_level_actors()}
    C, eksik, n, kisalt = {}, [], 0, {}
    for s in kayit["yuzeyler"]:
        k = (s["aktor"], s["bilesen"])
        if k not in C:
            a = A.get(k[0])
            C[k] = next((c for c in a.get_components_by_class(unreal.MeshComponent) if c.get_name() == k[1]), None) if a else None
        if not C[k]:
            eksik.append(k)
            continue
        kisalt.setdefault(k, {})[s["sira"]] = unreal.load_asset(s["eski"]) if s["eski"] else None
        n += 1
    for k, d in kisalt.items():
        L = list(C[k].get_editor_property("override_materials"))
        for i, m in d.items():
            L[i] = m
        while L and L[-1] is None:
            L.pop()
        C[k].set_editor_property("override_materials", L)
    for s in kayit.get("lambalar", []):
        a = A.get(s["aktor"])
        c = next((c for c in a.get_components_by_class(unreal.LocalLightComponent) if c.get_name() == s["bilesen"]), None) if a else None
        if not c:
            eksik.append((s["aktor"], s["bilesen"]))
            continue
        for p, v in s["eski"].items():
            c.set_editor_property(p, v)
        n += 1
    siddet = 0
    for a in A.values():  # light.py'nin lamba_kati ile değiştirdiği şiddet; ilk değer etikette durur
        ilk = [str(t) for t in a.tags if str(t).startswith("ur_ilk=")]
        if ilk and isinstance(a, unreal.Light):
            a.light_component.set_editor_property("intensity", float(ilk[0][7:]))
            siddet += 1
    if ARG.get("kaydet", True):
        assert SEVIYE.save_current_level(), "seviye kaydedilemedi"
    print("geri alinan", n, "ilk siddetine donen lamba", siddet, "bulunamayan", len(eksik), eksik[:5])


geri()
