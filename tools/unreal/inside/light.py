# Işık durumunu kurar ya da çağırır. common.py'den sonra.
# ARG: seviye, durum (light_states.json içindeki sözlük), enlem, boylam, saat_dilimi, tarih [yıl, ay, gün],
#      saat (ondalık yerel saat), kuzey (kuzeyin yaw açısı), poz (yoksa durumdaki),
#      gok_koru (true: sahnenin kendi göğü ve güneşi kalır, yalnızca poz ve film ayarı kurulur),
#      lamba_klasoru (Outliner klasörü; verilirse lambaları durum açar, kapatır), lamba_kati (sayı ya da {Outliner klasörü: kat}; oda ve cephe ayrı kısılabilir), kaydet
# Eski ışıklar silinmez: aynı işi yapan aktörler UR_ESKI etiketi alıp gizlenir.
GOK0 = {"Randomize Cloud Formation on Run": False, "Light Pollution Intensity": 0., "Light Pollution Color": (.63, .481, .378),
        "Night Sky Glow": .6, "Saturation": 1., "Contrast": .1, "Twilight Color (Absorption)": (.03, .181, 1.),
        "Twilight Color Intensity (Absorption Scale)": .004, "Stars Intensity": .75,
        "Rayleigh Scattering Color (Day)": (.169, .408, 1.), "Rayleigh Scattering Color (Night)": (.241, .347, .609),
        "Mie Scattering Scale Multiplier": 1., "Cloud Phase": 0., "Cloud Speed": 0.}
UDS = "/Game/UltraDynamicSky/Blueprints/Ultra_Dynamic_Sky.Ultra_Dynamic_Sky_C"


def lamba_kati(klasor):
    k = ARG.get("lamba_kati", 1)
    if not isinstance(k, dict):
        return float(k)
    uygun = [x for x in k if klasor.startswith(x)]
    return float(k[max(uygun, key=len)]) if uygun else 1.


def kur(sinif, ad):
    x = etiketli(ad)
    if not x:
        x = AKTOR.spawn_actor_from_class(sinif, unreal.Vector(0, 0, 3000))
        x.set_actor_label(ad)
        x.set_folder_path("UR_Isik")
    return x


def eskiyi_gizle(gok, poz, muayene, gok_koru=False):
    n = 0
    for x in AKTOR.get_all_level_actors():
        if x in (gok, poz, muayene):
            continue
        if "UR_ESKI" in [str(t) for t in x.tags]:
            x.set_is_temporarily_hidden_in_editor(True)  # editör gizliliği seviyeye yazılmaz, her açılışta yenilenir
            continue
        gokmu = isinstance(x, (unreal.DirectionalLight, unreal.SkyLight, unreal.SkyAtmosphere, unreal.VolumetricCloud,
                               unreal.ExponentialHeightFog)) or x.get_class().get_name().startswith("Ultra_Dynamic_")
        pozmu = isinstance(x, unreal.PostProcessVolume) and x.get_editor_property("unbound")
        if gokmu and not gok_koru or pozmu:
            x.tags = list(x.tags) + [unreal.Name("UR_ESKI")]
            x.set_actor_hidden_in_game(True)
            x.set_is_temporarily_hidden_in_editor(True)
            if pozmu:
                x.set_editor_property("enabled", False)
            n += 1
    return n


def isik():
    sinir()
    d = ARG["durum"]
    muayene = d.get("muayene", False)
    koru = ARG.get("gok_koru", False) and not muayene
    sinif = None if koru else unreal.load_object(None, UDS)
    assert koru or sinif, "Ultra Dynamic Sky bu projede yok (/Game/UltraDynamicSky)"
    gok, poz, mua = None if koru else kur(sinif, "UR_Gokyuzu"), kur(unreal.PostProcessVolume, "UR_Pozlama"), kur(unreal.SkyLight, "UR_MuayeneGok")
    gizlenen = eskiyi_gizle(gok, poz, mua, koru)
    eksik = []

    def s(n, v):
        try:
            gok.set_editor_property(n, renk(v) if isinstance(v, (list, tuple)) else v)
        except Exception:
            eksik.append(n)
    saat = ARG.get("saat", 12.)
    if gok:
        s("Sky Mode", getattr(type(gok.get_editor_property("Sky Mode")), "2D_DYNAMIC_CLOUDS"))
        yil, ay, gun = ARG["tarih"]
        assert muayene or "saat" in ARG, "saat verilmedi"
        for n, v in {"Adjust for Path Tracer": True, "Simulate Real Sun": True, "Latitude": float(ARG["enlem"]),
                     "Longitude": float(ARG["boylam"]), "Time Zone": float(ARG.get("saat_dilimi", 3)),
                     "Apply Daylight Savings Time": False, "Year": yil, "Month": ay, "Day": gun, "North Yaw": float(ARG["kuzey"]),
                     "Apply Exposure Settings": False, **GOK0, **d.get("gok", {}), "Cloud Coverage": float(d.get("bulut", 0)),
                     "Fog": float(d.get("pus", 0)), "Time of Day": float(saat) * 100.,
                     "Fade Down High Sun Light Intensity Below Horizon": False,
                     "Sun Light Intensity": float(d.get("gunes", 0))}.items():
            s(n, v)
        gok.set_actor_hidden_in_game(muayene)
    poz.set_editor_property("unbound", True)
    poz.set_editor_property("priority", 1000.)
    p = poz.get_editor_property("settings")
    ayar = {"auto_exposure_method": unreal.AutoExposureMethod.AEM_MANUAL, "auto_exposure_apply_physical_camera_exposure": False,
            "auto_exposure_bias": -float(ARG.get("poz", d["poz"])), "white_temp": float(d["beyaz"]),
            "white_tint": float(d.get("ton", 0)), "blue_correction": 1., "expand_gamut": 0.,
            "bloom_method": unreal.BloomMethod.BM_FFT if d.get("parlama_fft") else unreal.BloomMethod.BM_SOG,
            "bloom_intensity": float(d.get("parlama", .2)), "vignette_intensity": .2, "film_grain_intensity": 0.,
            "scene_fringe_intensity": .03, "lens_flare_intensity": 0., "motion_blur_amount": 0.,
            "film_toe": float(d.get("film_toe", .55)), "color_correction_shadows_max": .09,
            "color_saturation_shadows": unreal.Vector4(1, 1, 1, float(d.get("golge_doygunluk", 1))),
            "local_exposure_method": unreal.LocalExposureMethod.BILATERAL,
            "local_exposure_shadow_contrast_scale": float(d.get("golge", 1)),
            "local_exposure_highlight_contrast_scale": 1., "local_exposure_detail_strength": 1.}
    for n, v in ayar.items():
        p.set_editor_property("override_" + n, True)
        p.set_editor_property(n, v)
    poz.set_editor_property("settings", p)
    c = mua.light_component
    c.set_editor_property("source_type", unreal.SkyLightSourceType.SLS_SPECIFIED_CUBEMAP)
    c.set_editor_property("cubemap", unreal.load_asset("/Engine/EngineResources/GrayLightTextureCube"))
    c.set_editor_property("intensity", float(d.get("gok_siddeti", 1)))
    mua.set_actor_hidden_in_game(not muayene)
    lamba = 0
    if ARG.get("lamba_klasoru"):
        for x in AKTOR.get_all_level_actors():
            if not isinstance(x, (unreal.PointLight, unreal.SpotLight, unreal.RectLight)) or not str(x.get_folder_path()).startswith(ARG["lamba_klasoru"]):
                continue
            q = x.light_component
            ilk = [t for t in x.tags if str(t).startswith("ur_ilk=")]
            if not ilk:
                ilk = [unreal.Name("ur_ilk=%r" % q.get_editor_property("intensity"))]
                x.tags = list(x.tags) + ilk
            q.set_editor_property("intensity", float(str(ilk[0])[7:]) * lamba_kati(str(x.get_folder_path())))
            x.set_actor_hidden_in_game(not d["lambalar"])
            lamba += 1
    for x in AKTOR.get_all_level_actors():  # sahnedeki sunum sekansı render sırasında kamerayı ele geçirmesin
        if isinstance(x, unreal.LevelSequenceActor):
            q = x.get_editor_property("playback_settings")
            if not q.get_editor_property("disable_camera_cuts"):
                q.set_editor_property("disable_camera_cuts", True)
                x.set_editor_property("playback_settings", q)
                print("kamera kesmesi kapatildi:", x.get_actor_label())
    g = [k for k in gok.get_components_by_class(unreal.DirectionalLightComponent) if "Sun" in k.get_name()] if gok else []
    if g:
        r = g[0].get_world_rotation()
        print("gunes yukseklik %.1f yon %.1f" % (-r.pitch, (r.yaw + 180) % 360))
    if ARG.get("kaydet"):
        assert SEVIYE.save_current_level(), "seviye kaydedilemedi"
    print("saat %.2f poz %.2f gizlenen %d lamba %d taninmayan %s" % (saat, float(ARG.get("poz", d["poz"])), gizlenen, lamba, eksik))


isik()
