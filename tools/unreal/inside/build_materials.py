# materials.json içindeki malzemeleri ve türlerini kite kurar; var olanı değiştirmez, atlar. ue.py --ayri ile çalışır.
# ARG: dosya (materials.json), kit
import json
import unreal
E, ML, MP = unreal.EditorAssetLibrary, unreal.MaterialEditingLibrary, unreal.MaterialProperty
T = unreal.AssetToolsHelpers.get_asset_tools()
KIT = ARG.get("kit", "/Game/UR_Kit")
VERI = json.load(open(ARG["dosya"], encoding="utf-8"))
YER, EKSIK, FARK = KIT + "/Malzeme", set(), []


def deger(v, ad=None):
    if isinstance(v, dict) and "enum" in v:
        return getattr(getattr(unreal, v["enum"][0]), v["enum"][1])
    if isinstance(v, dict) and "varlik" in v:
        return doku(v["varlik"])
    if isinstance(v, list):
        return unreal.LinearColor(*v)
    return v


def doku(y):
    y = y.replace("{DOKU}", KIT + "/Doku")
    o = unreal.load_asset(y) if E.does_asset_exist(y) else None
    if not o:
        EKSIK.add(y.split("/")[-1])
    return o


def kur(ad, m):
    y = YER + "/M_UR_" + ad
    if E.does_asset_exist(y):
        return unreal.load_asset(y)
    o = T.create_asset("M_UR_" + ad, YER, unreal.Material, unreal.MaterialFactoryNew())
    for n, v in m["oz"].items():
        if n not in ("used_with_nanite", "used_with_instanced_static_meshes"):
            o.set_editor_property(n, deger(v))
    for n, k in (("used_with_nanite", unreal.MaterialUsage.MATUSAGE_NANITE),
                 ("used_with_instanced_static_meshes", unreal.MaterialUsage.MATUSAGE_INSTANCED_STATIC_MESHES)):
        if m["oz"].get(n):
            ML.set_base_material_usage(o, k)
    D = {}
    for i, (n, d) in enumerate(m["dugum"].items()):
        D[n] = e = ML.create_material_expression(o, getattr(unreal, "MaterialExpression" + d["tip"]), -300 - 260 * (i // 8), 160 * (i % 8))
        for a, v in d["oz"].items():
            v = deger(v)
            if v is not None:
                e.set_editor_property(a, v)
        if d["tip"] == "Custom":
            G = []
            for a in d["adlar"]:
                c = unreal.CustomInput()
                c.set_editor_property("input_name", a)
                G.append(c)
            e.set_editor_property("inputs", G)
    for n, d in m["dugum"].items():
        for g, (k, c) in d["gir"].items():
            assert ML.connect_material_expressions(D[k], c, D[n], "" if g == "None" else g), (ad, n, g)
    for p, (k, c) in m["cikis"].items():
        assert ML.connect_material_property(D[k], c, getattr(MP, "MP_" + p)), (ad, p)
    ML.recompile_material(o)
    assert E.save_loaded_asset(o, False)
    return o


ANA, yeni = {ad: kur(ad, m) for ad, m in VERI["malzeme"].items()}, 0
for ad, t in VERI["tur"].items():
    y = YER + "/MI_UR_" + ad
    if E.does_asset_exist(y):
        continue
    i = T.create_asset("MI_UR_" + ad, YER, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    ML.set_material_instance_parent(i, ANA[t["ana"]])
    for n, v in t["s"].items():
        ML.set_material_instance_scalar_parameter_value(i, n, v)
    for n, v in t["v"].items():
        ML.set_material_instance_vector_parameter_value(i, n, unreal.LinearColor(*v))
    for n, v in t["t"].items():
        o = doku(v)
        if o:
            ML.set_material_instance_texture_parameter_value(i, n, o)
    ML.update_material_instance(i)
    for n, v in t["s"].items():
        if abs(ML.get_material_instance_scalar_parameter_value(i, n) - v) > 1e-4:
            FARK.append(ad + "." + n)
    assert E.save_loaded_asset(i, False)
    yeni += 1
print("ana", len(ANA), "yeni tur", yeni, "eksik doku", sorted(EKSIK), "tutmayan deger", FARK[:8])
