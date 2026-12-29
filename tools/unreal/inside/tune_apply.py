# Ayar yolu: malzemelerin türevini kurar, standart ayar katmanını ekler ve çalışma seviyesindeki yüzeylere atar.
# common.py'den sonra. ARG: seviye, plan {malzeme yolu: {ayar adı: sayı ya da [r, g, b]}}, kayit (geri alma dosyası), kaydet
# Asıl malzeme, doku ve model varlıkları değişmez. Türev zinciri: ana malzemenin kopyası + ayar katmanı, üstünde örneklerin kopyası;
# paketin kendi değerleri ve dokuları olduğu gibi gelir. Yeniden çalıştırınca yalnızca sayılar güncellenir.
import json
import zlib
YER = KIT + "/Ayar"
SAYI = {"UA_Kontrast": 1., "UA_Doygunluk": 1., "UA_Makro": 0., "UA_MakroCm": 350., "UA_RenkUst": 1., "UA_PuruzKat": 1., "UA_PuruzAlt": 0.,
        "UA_PuruzUst": 1., "UA_Ozgul": .5, "UA_OzgulKarma": 0., "UA_Kabartma": 1.}
RENK = {"UA_Ton": (1., 1., 1.), "UA_Orta": (.18, .18, .18), "UA_GecirTon": (1., 1., 1.)}
RENK_KOD = """float3 c=max(C,1e-5); float3 o=max(Orta,1e-4); float lc=dot(c,float3(.2126,.7152,.0722)), lo=dot(o,float3(.2126,.7152,.0722));
c*=pow(max(lc/lo,1e-4),K-1); float l=dot(c,float3(.2126,.7152,.0722)); c=max(lerp(l.xxx,c,D),0)*Ton;
if(Mk>0){ float s=0,a=.65; float3 q=P/max(Cm,1); for(int k=0;k<3;k++){ float3 i=floor(q),f=frac(q); f=f*f*(3-2*f); float v=0;
 for(int n=0;n<8;n++){ int3 b=int3(n&1,(n>>1)&1,n>>2); uint3 u=uint3(int3(i)+b+32768); uint h=u.x*73856093u^u.y*19349663u^u.z*83492791u; h=(h^(h>>13))*1274126177u; h^=h>>16;
  float3 w=lerp(1-f,f,float3(b)); v+=w.x*w.y*w.z*(h&65535u)/65535.; } s+=(v-.5)*a; a*=.5; q*=2.7; } c*=1+2*Mk*s; }
return min(c,max(Ust,0));"""
CIKTI = {"BaseColor": "BASE_COLOR", "Roughness": "ROUGHNESS", "Specular": "SPECULAR", "Normal": "NORMAL", "SubsurfaceColor": "SUBSURFACE_COLOR"}
TASI = ("Metallic", "Anisotropy", "EmissiveColor", "Opacity", "OpacityMask", "Tangent", "WorldPositionOffset", "ClearCoat", "ClearCoatRoughness", "AmbientOcclusion")
TUREV, ATLANAN = {}, {}


def yol(o):
    return o.get_path_name().split(".")[0]


def ad(o, on):
    y = yol(o)
    return "%s_%s_%04x" % (on, o.get_name()[:60], zlib.crc32(y.encode()) & 0xffff)


def katman(m):
    """Malzemenin son çıkışlarıyla sonuç düğümü arasına ayar katmanını ekler. Dönüş: eklenen çıkışlar."""
    e = lambda tip, x, y: ML.create_material_expression(m, getattr(unreal, "MaterialExpression" + tip), x, y)
    bagla = ML.connect_material_expressions
    par = {}

    def p(n):
        if n not in par:
            par[n] = x = e("VectorParameter" if n in RENK else "ScalarParameter", 200, 100 * len(par))
            x.set_editor_property("parameter_name", n)
            x.set_editor_property("group", "UR Ayar")
            x.set_editor_property("default_value", unreal.LinearColor(*RENK[n], 1.) if n in RENK else SAYI[n])
        return par[n]

    def ozel(kod, tip, girdi, y):
        k = e("Custom", 700, y)
        k.set_editor_property("code", kod)
        k.set_editor_property("output_type", getattr(unreal.CustomMaterialOutputType, "CMOT_FLOAT%d" % tip))
        L = []
        for n in girdi:
            c = unreal.CustomInput()
            c.set_editor_property("input_name", n)
            L.append(c)
        k.set_editor_property("inputs", L)
        for n, (d, c) in girdi.items():
            assert bagla(d, c, k, n), (m.get_name(), n)
        return k
    kaynak, yeni, eklenen = {}, {}, []
    topla = m.get_editor_property("use_material_attributes")
    if topla:
        s = ML.get_material_property_input_node(m, MP.MP_MATERIAL_ATTRIBUTES)
        assert s, "malzeme çıkışı boş"
        boz = e("BreakMaterialAttributes", 0, 0)
        assert bagla(s, ML.get_material_property_input_node_output_name(m, MP.MP_MATERIAL_ATTRIBUTES), boz, ""), "ayırma düğümü bağlanmadı"
        kaynak = {n: (boz, n) for n in CIKTI}
        yap = e("MakeMaterialAttributes", 1100, 0)
        for n in TASI:
            bagla(boz, n, yap, n)
    else:
        for n, x in (("BaseColor", MP.MP_BASE_COLOR), ("Roughness", MP.MP_ROUGHNESS), ("Specular", MP.MP_SPECULAR), ("Normal", MP.MP_NORMAL),
                     ("SubsurfaceColor", MP.MP_SUBSURFACE_COLOR)):
            s = ML.get_material_property_input_node(m, x)  # C04: guvenli
            if s:
                kaynak[n] = (s, ML.get_material_property_input_node_output_name(m, x))  # C04: guvenli
    if "BaseColor" in kaynak:
        w = e("WorldPosition", 200, -400)
        t = e("TruncateLWC", 400, -400)
        assert bagla(w, "", t, "")
        yeni["BaseColor"] = ozel(RENK_KOD, 3, {"C": kaynak["BaseColor"], "Orta": (p("UA_Orta"), ""), "K": (p("UA_Kontrast"), ""), "D": (p("UA_Doygunluk"), ""),
                                 "Ton": (p("UA_Ton"), ""), "Mk": (p("UA_Makro"), ""), "Cm": (p("UA_MakroCm"), ""), "Ust": (p("UA_RenkUst"), ""), "P": (t, "")}, -200)
    sabit = e("Constant", 0, 300)
    sabit.set_editor_property("r", .5)
    yeni["Roughness"] = ozel("return clamp(R*Kat,Alt,max(Alt,Ust));", 1, {"R": kaynak.get("Roughness", (sabit, "")), "Kat": (p("UA_PuruzKat"), ""),
                             "Alt": (p("UA_PuruzAlt"), ""), "Ust": (p("UA_PuruzUst"), "")}, 100)
    yeni["Specular"] = ozel("return lerp(S,H,saturate(Kr));", 1, {"S": kaynak.get("Specular", (sabit, "")), "H": (p("UA_Ozgul"), ""), "Kr": (p("UA_OzgulKarma"), "")}, 250)
    if "Normal" in kaynak and m.get_editor_property("tangent_space_normal"):
        yeni["Normal"] = ozel("return normalize(float3(N.xy*G,max(N.z,.05)));", 3, {"N": kaynak["Normal"], "G": (p("UA_Kabartma"), "")}, 400)
    elif topla:
        bagla(boz, "Normal", yap, "Normal")
    if "SubsurfaceColor" in kaynak:
        yeni["SubsurfaceColor"] = ozel("return saturate(S*T);", 3, {"S": kaynak["SubsurfaceColor"], "T": (p("UA_GecirTon"), "")}, 550)
    for n, d in yeni.items():
        ok = bagla(d, "", yap, n) if topla else ML.connect_material_property(d, "", getattr(MP, "MP_" + CIKTI[n]))
        assert ok, (m.get_name(), n)
        eklenen.append(n)
    if topla:
        assert ML.connect_material_property(yap, "", MP.MP_MATERIAL_ATTRIBUTES)
    ML.recompile_material(m)
    return eklenen


def uygun(b):
    """Katman eklenemeyecek ana malzeme için neden; yoksa None."""
    if b.get_editor_property("material_domain") != unreal.MaterialDomain.MD_SURFACE:
        return "yüzey malzemesi değil"
    if b.get_editor_property("shading_model") in (unreal.MaterialShadingModel.MSM_UNLIT, unreal.MaterialShadingModel.MSM_FROM_MATERIAL_EXPRESSION):
        return "ışıksız ya da gölgeleme türünü kendi seçen malzeme"
    if ML.get_material_property_input_node(b, MP.MP_FRONT_MATERIAL):
        return "Substrate düğümüyle kurulmuş"


def turev(m):
    """m'nin ayar katmanlı türevi; zincirdeki her örnek kopyalanır."""
    y = yol(m)
    if y in TUREV:
        return TUREV[y]
    ana = isinstance(m, unreal.Material)
    h = YER + ("/Ana/" + ad(m, "M_UA") if ana else "/Tur/" + ad(m, "MI_UA"))
    if VARLIK.does_asset_exist(h):
        t = unreal.load_asset(h)
    else:
        ust = None if ana else turev(m.get_editor_property("parent"))
        t = VARLIK.duplicate_asset(y, h)
        assert t, "kopyalanamadı: " + y
        if ana:
            katman(t)
        else:
            ML.set_material_instance_parent(t, ust)
            ML.update_material_instance(t)
        assert VARLIK.save_loaded_asset(t, False), h
    TUREV[y] = t
    return t


def ornek(m):
    """Yüzeye atanacak örnek: ana malzeme doğrudan kullanılıyorsa üstüne bir örnek açılır."""
    t = turev(m)
    if not isinstance(t, unreal.Material):
        return t
    h = YER + "/Tur/" + ad(m, "MI_UA")
    if VARLIK.does_asset_exist(h):
        return unreal.load_asset(h)
    i = ARAC.create_asset(h.split("/")[-1], YER + "/Tur", unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    ML.set_material_instance_parent(i, t)
    return i


def uygula():
    sinir()
    kayit = json.load(open(ARG["kayit"], encoding="utf-8")) if os.path.exists(ARG["kayit"]) else {"seviye": ARG["seviye"], "yuzeyler": [], "malzeme": {}}
    assert kayit["seviye"] == ARG["seviye"], "geri alma dosyası başka seviyenin"
    YENI = {}
    for y, d in ARG["plan"].items():
        m = unreal.load_asset(y)
        neden = uygun(m.get_base_material()) if m else "bulunamadı"
        if neden:
            ATLANAN[y] = neden
            continue
        try:
            i = ornek(m)
        except AssertionError as h:
            ATLANAN[y] = str(h)
            continue
        for n, v in {**SAYI, **RENK, **d}.items():
            if n in RENK:
                ML.set_material_instance_vector_parameter_value(i, n, renk(v))
            else:
                ML.set_material_instance_scalar_parameter_value(i, n, float(v))
        ML.update_material_instance(i)
        assert VARLIK.save_loaded_asset(i, False)
        YENI[y], kayit["malzeme"][y] = i, yol(i)
    n = 0
    for a in AKTOR.get_all_level_actors():
        for c in a.get_components_by_class(unreal.MeshComponent):
            eski = None
            for i in range(c.get_num_materials()):
                m = c.get_material(i)
                if not m or yol(m) not in YENI:
                    continue
                if eski is None:
                    eski = list(c.get_editor_property("override_materials"))
                kayit["yuzeyler"].append({"aktor": a.get_path_name(), "bilesen": c.get_name(), "sira": i, "asil": yol(m),
                                          "eski": yol(eski[i]) if i < len(eski) and eski[i] else None})
                c.set_material(i, YENI[yol(m)])
                n += 1
    os.makedirs(os.path.dirname(ARG["kayit"]), exist_ok=True)
    with open(ARG["kayit"], "w", encoding="utf-8") as f:  # seviye kaydından önce: yarıda kalırsa geri alınabilsin
        json.dump(kayit, f, ensure_ascii=False, indent=0)
    if ARG.get("kaydet", True):
        assert SEVIYE.save_current_level(), "seviye kaydedilemedi"
    print("turev", len(YENI), "yeni atanan yuzey", n, "atlanan", json.dumps(ATLANAN, ensure_ascii=False))


uygula()
