# Malzemeleri düğüm düğüm JSON'a döker; yalnızca okur. ue.py --ayri ile çalışır.
# ARG: malzeme {ad: oyun yolu}, turler [oyun klasörü], cikti (JSON dosyası)
import json
import unreal
ML, MP = unreal.MaterialEditingLibrary, unreal.MaterialProperty
CIKIS = ("EMISSIVE_COLOR", "OPACITY", "OPACITY_MASK", "BASE_COLOR", "METALLIC", "SPECULAR", "ROUGHNESS", "NORMAL",
         "SUBSURFACE_COLOR", "AMBIENT_OCCLUSION", "WORLD_POSITION_OFFSET", "REFRACTION", "MATERIAL_ATTRIBUTES")
MALZEME = ("blend_mode", "shading_model", "two_sided", "tangent_space_normal", "use_material_attributes",
           "opacity_mask_clip_value", "translucency_lighting_mode", "refraction_method",
           "used_with_instanced_static_meshes", "used_with_nanite")
DUGUM = {"Custom": ("code", "output_type"), "ScalarParameter": ("parameter_name", "default_value"),
         "VectorParameter": ("parameter_name", "default_value"),
         "TextureSampleParameter2D": ("parameter_name", "texture", "sampler_type"),
         "TextureSample": ("texture", "sampler_type"), "Constant": ("r",), "Constant3Vector": ("constant",),
         "Multiply": ("const_a", "const_b"), "LinearInterpolate": ("const_a", "const_b", "const_alpha"),
         "ComponentMask": ("r", "g", "b", "a"), "Fresnel": ("exponent", "base_reflect_fraction"),
         "TextureCoordinate": ("coordinate_index", "u_tiling", "v_tiling"),
         "Noise": ("scale", "quality", "noise_function", "turbulence", "levels", "output_min", "output_max",
                   "level_scale", "tiling", "repeat_size"),
         "WorldPosition": ("world_position_shader_offset",), "OneMinus": (), "PerInstanceRandom": (), "TruncateLWC": (),
         "VertexNormalWS": (), "ObjectPositionWS": (), "ObjectBounds": (), "MakeMaterialAttributes": (),
         "ThinTranslucentMaterialOutput": ()}
OZEL = ("ThinTranslucentMaterialOutput",)  # malzeme çıkışına bağlanmayan son düğümler; cikis'ten gezince görünmez


def deger(v):
    if v is None or isinstance(v, (bool, int, str)):
        return v
    if isinstance(v, float):
        return round(v, 6)
    if isinstance(v, unreal.LinearColor):
        return [round(c, 6) for c in (v.r, v.g, v.b, v.a)]
    if isinstance(v, unreal.Name):
        return str(v)
    if isinstance(v, unreal.EnumBase):
        return {"enum": [type(v).__name__, v.name]}
    if isinstance(v, unreal.Object):
        return {"varlik": v.get_path_name().split(".")[0]}
    raise TypeError(str(v))


def dok(m):
    D = {}

    def gez(e):
        ad = e.get_name().replace("MaterialExpression", "")
        if ad in D:
            return ad
        tip = type(e).__name__.replace("MaterialExpression", "")
        D[ad] = d = {"tip": tip, "oz": {n: deger(e.get_editor_property(n)) for n in DUGUM[tip]}, "gir": {}}
        if tip == "Custom":
            d["adlar"] = [str(i.get_editor_property("input_name")) for i in e.get_editor_property("inputs")]
        for n, s in zip(ML.get_material_expression_input_names(e), ML.get_inputs_for_material_expression(m, e)):
            if s:
                o = ML.get_input_node_output_name_for_material_expression(e, s)
                d["gir"][str(n)] = [gez(s), str(o or "")]
        return ad
    C = {}
    for p in CIKIS:
        s = ML.get_material_property_input_node(m, getattr(MP, "MP_" + p))  # C04: guvenli
        if s:
            o = ML.get_material_property_input_node_output_name(m, getattr(MP, "MP_" + p))  # C04: guvenli
            C[p] = [gez(s), str(o or "")]
    for tip in OZEL:
        for i in range(4):
            e = unreal.find_object(m, "MaterialExpression%s_%d" % (tip, i))
            if e:
                gez(e)
    n = ML.get_num_material_expressions(m)
    if n != len(D):  # hiçbir yere bağlı olmayan düğüm ya da burada tanınmayan özel çıkış
        print("UYARI", m.get_name(), "düğüm", n, "dökülen", len(D))
    return {"oz": {n: deger(m.get_editor_property(n)) for n in MALZEME}, "dugum": D, "cikis": C}


SON, TUR = {ad: dok(unreal.load_asset(y)) for ad, y in ARG["malzeme"].items()}, {}
ANA = {y: ad for ad, y in ARG["malzeme"].items()}
for klasor in ARG["turler"]:
    for a in unreal.EditorAssetLibrary.list_assets(klasor, True):
        i = p = unreal.load_asset(a.split(".")[0])
        while isinstance(p, unreal.MaterialInstanceConstant):
            p = p.get_editor_property("parent")
        k = ANA.get(p.get_path_name().split(".")[0]) if p and isinstance(p, unreal.Material) else None
        if k and p != i:
            TUR[i.get_name()] = {"ana": k,
                "s": {str(n): round(ML.get_material_instance_scalar_parameter_value(i, n), 6) for n in ML.get_scalar_parameter_names(p)},
                "v": {str(n): deger(ML.get_material_instance_vector_parameter_value(i, n)) for n in ML.get_vector_parameter_names(p)},
                "t": {str(n): deger(ML.get_material_instance_texture_parameter_value(i, n)) for n in ML.get_texture_parameter_names(p)}}
with open(ARG["cikti"], "w", encoding="utf-8") as f:
    json.dump({"malzeme": SON, "tur": TUR}, f, ensure_ascii=False, indent=1)
print("malzeme", len(SON), "tur", len(TUR))
