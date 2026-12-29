# Ayar yolu: seviyedeki malzemeleri, renklerini ve lambaları okur. Projeye tek yazdığı, kendi klasöründeki siyah yardımcı malzemedir.
# common.py'den sonra. ARG: seviye, cikti (JSON), piksel (128), yalniz [malzeme yolu] (verilirse yalnızca bunların rengi ölçülür)
# Renk ölçümü: malzemeyi taşıyan modelin geçici bir kopyası tek başına çekilir, öteki parçaları siyaha boyanır ve taban rengi
# okunur (doğrusal). Kopya silinir. Pencere en çok 2,5 m: büyük duvarda doku küçülüp kontrastını yitirmesin.
import json
OZ = ("blend_mode", "shading_model", "material_domain", "use_material_attributes", "tangent_space_normal", "two_sided")


def siyah():
    y = KIT + "/Ayar/M_UA_Siyah"
    if VARLIK.does_asset_exist(y):
        return unreal.load_asset(y)
    m = ARAC.create_asset("M_UA_Siyah", KIT + "/Ayar", unreal.Material, unreal.MaterialFactoryNew())
    k = ML.create_material_expression(m, unreal.MaterialExpressionConstant, -200, 0)
    ML.connect_material_property(k, "", MP.MP_BASE_COLOR)
    m.set_editor_property("two_sided", True)
    for u in ("NANITE", "INSTANCED_STATIC_MESHES", "SKELETAL_MESH", "SPLINE_MESH"):
        ML.set_base_material_usage(m, getattr(unreal.MaterialUsage, "MATUSAGE_" + u))
    ML.recompile_material(m)
    VARLIK.save_loaded_asset(m, False)
    return m


def yol(o):
    return o.get_path_name().split(".")[0]


def parcalar():
    """(aktör, bileşen, sıra, malzeme); gizli, yalnız editörde görünen ve arşivlenmiş olanlar hariç."""
    for a in AKTOR.get_all_level_actors():
        if a.get_editor_property("hidden") or "UR_ESKI" in [str(t) for t in a.tags]:
            continue
        for c in a.get_components_by_class(unreal.MeshComponent):
            if c.get_editor_property("is_editor_only") or c.get_editor_property("hidden_in_game") or not c.get_editor_property("visible"):
                continue
            for i in range(c.get_num_materials()):
                m = c.get_material(i)
                if m:
                    yield a, c, i, m


def model(c):
    if isinstance(c, unreal.StaticMeshComponent):
        return c.static_mesh
    if isinstance(c, unreal.SkeletalMeshComponent):
        return c.get_skeletal_mesh_asset()


def olc(m, c, sira, rt, yakala, bos):
    """Malzemenin model üzerindeki taban rengi: ortalama ve parlaklık yüzdelikleri."""
    mesh, kemikli = model(c), isinstance(c, unreal.SkeletalMeshComponent)
    if not mesh:
        return None
    t = c.get_world_transform()
    o = AKTOR.spawn_actor_from_class(unreal.SkeletalMeshActor if kemikli else unreal.StaticMeshActor, t.translation, t.rotation.rotator(), True)
    k = o.skeletal_mesh_component if kemikli else o.static_mesh_component
    (k.set_skeletal_mesh_asset if kemikli else k.set_static_mesh)(mesh)
    o.set_actor_scale3d(t.scale3d)
    for j in range(k.get_num_materials()):
        k.set_material(j, m if c.get_material(j) == c.get_material(sira) else bos)
    orta, kutu, r = unreal.SystemLibrary.get_component_bounds(k)
    yon, q = unreal.Rotator(roll=0, pitch=-30, yaw=40), yakala.capture_component2d
    yakala.set_actor_location_and_rotation(orta - yon.get_forward_vector() * (r * 2 + 100), yon, False, True)
    q.clear_show_only_components()
    q.show_only_component(k)
    for en in (min(max(r * 1.6, 1.), ARG.get("pencere", 250.)), max(r * 2, 1.)):  # parça pencereye girmediyse modelin tamamı
        q.set_editor_property("ortho_width", en)
        for _ in range(2):
            q.capture_scene()
        P = [(p.r, p.g, p.b) for p in unreal.RenderingLibrary.read_render_target_raw(dunya(), rt, False)]
        P = [p for p in P if sum(p) > .003]
        if len(P) >= 30:
            break
    AKTOR.destroy_actor(o)
    if len(P) < 30:
        return None
    n = len(P)
    L = sorted(.2126 * r + .7152 * g + .0722 * b for r, g, b in P)
    return {"renk": [round(sum(p[i] for p in P) / n, 4) for i in range(3)], "p10": round(L[n // 10], 4), "p50": round(L[n // 2], 4),
            "p90": round(L[n * 9 // 10], 4), "piksel": n}


def tara():
    sinir()
    temiz = not unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()
    M, ornek = {}, {}
    for a, c, i, m in parcalar():
        y = yol(m)
        if y not in M:
            b = m.get_base_material()
            M[y] = {"ana": yol(b), "tip": type(m).__name__, "adet": 0, "oz": {n: getattr(b.get_editor_property(n), "name", b.get_editor_property(n)) for n in OZ},
                    "nanite": False, "modeller": [], "aktorler": []}
            ornek[y] = (m, c, i)
        d, mesh = M[y], model(c)
        d["adet"] += 1
        for liste, v in (("modeller", mesh and mesh.get_name()), ("aktorler", a.get_actor_label())):
            if v and v not in d[liste] and len(d[liste]) < 5:
                d[liste].append(v)
        if mesh and isinstance(ornek[y][1], unreal.InstancedStaticMeshComponent) and not isinstance(c, unreal.InstancedStaticMeshComponent):
            ornek[y] = (m, c, i)
    bos = siyah()
    rt = unreal.RenderingLibrary.create_render_target2d(dunya(), ARG.get("piksel", 128), ARG.get("piksel", 128), unreal.TextureRenderTargetFormat.RTF_RGBA16F)
    yakala = AKTOR.spawn_actor_from_class(unreal.SceneCapture2D, unreal.Vector(0, 0, 0), transient=True)
    q = yakala.capture_component2d
    for n, v in {"projection_type": unreal.CameraProjectionMode.ORTHOGRAPHIC, "capture_source": unreal.SceneCaptureSource.SCS_BASE_COLOR, "texture_target": rt,
                 "primitive_render_mode": unreal.SceneCapturePrimitiveRenderMode.PRM_USE_SHOW_ONLY_LIST, "capture_every_frame": False, "capture_on_movement": False}.items():
        q.set_editor_property(n, v)
    olculecek = [y for y in M if not ARG.get("yalniz") or y in ARG["yalniz"]]
    for y in olculecek:
        if M[y]["oz"]["material_domain"] == "MD_SURFACE" and "TRANSLUCENT" not in M[y]["oz"]["blend_mode"]:
            M[y]["olcum"] = olc(*ornek[y], rt, yakala, bos)
    AKTOR.destroy_actor(yakala)
    L = []
    for a in AKTOR.get_all_level_actors():
        for q in a.get_components_by_class(unreal.LocalLightComponent):
            v = q.get_editor_property
            L.append({"aktor": a.get_actor_label(), "klasor": str(a.get_folder_path()), "tur": type(q).__name__, "siddet": round(v("intensity"), 2),
                      "birim": v("intensity_units").name, "sicaklik": v("temperature") if v("use_temperature") else None, "menzil": round(v("attenuation_radius")),
                      "yaricap": round(v("source_radius"), 1) if isinstance(q, unreal.PointLightComponent) else None, "ies": bool(v("ies_texture")),
                      "gizli": a.get_editor_property("hidden"), "golge": v("cast_shadows")})
    gok = [a.get_actor_label() for a in AKTOR.get_all_level_actors() if a.get_class().get_name().startswith("Ultra_Dynamic_Sky")]
    json.dump({"seviye": seviye_yolu(), "malzemeler": M, "lambalar": L, "gokyuzu": gok, "uds": VARLIK.does_asset_exist("/Game/UltraDynamicSky/Blueprints/Ultra_Dynamic_Sky")},
              open(ARG["cikti"], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("malzeme", len(M), "olculen", sum(bool(d.get("olcum")) for d in M.values()), "lamba", len(L), "seviye once temizdi" if temiz else "seviye once de kaydedilmemisti")


tara()
