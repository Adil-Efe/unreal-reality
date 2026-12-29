# En çok 6 modeli alır. import_models.py çağırır; common.py'den sonra. ARG: seviye, kit, dosyalar {ad: yol}


def al():
    sinir()
    assert len(ARG["dosyalar"]) <= 6, "en çok 6 dosya (C02)"
    yer, n = KIT + "/Model", 0
    eski = {a for a in ARG["dosyalar"] if VARLIK.does_asset_exist(yer + "/" + a)}
    if eski:
        for x in AKTOR.get_all_level_actors():
            m = [c.static_mesh.get_name() for c in x.get_components_by_class(unreal.StaticMeshComponent) if c.static_mesh]
            if eski & set(m):
                assert x.get_actor_label().startswith("UR_"), "modeli başka aktör kullanıyor: " + x.get_actor_label()
                AKTOR.destroy_actor(x)
                n += 1
        assert SEVIYE.save_current_level()
        unreal.SystemLibrary.collect_garbage()
    T = []
    for ad, dosya in ARG["dosyalar"].items():
        t = unreal.AssetImportTask()
        t.filename, t.destination_path, t.destination_name = dosya, yer, ad
        t.automated, t.save, t.replace_existing = True, True, True
        T.append(t)
    ARAC.import_asset_tasks(T)  # C02: guvenli (en çok 6, kullanan aktör kaldırıldı)
    S = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
    for t in T:
        o = unreal.load_asset(yer + "/" + str(t.destination_name))
        assert o, "alınamadı: " + str(t.destination_name)
        k = S.get_nanite_settings(o)
        if k.enabled:
            k.enabled = False
            S.set_nanite_settings(o, k, False)
        b = S.get_lod_build_settings(o, 0)
        b.use_full_precision_u_vs = True
        b.recompute_normals = o.get_name().startswith(("SM_UR_Cim", "SM_UR_Mazi"))
        S.set_lod_build_settings(o, 0, b)
        assert VARLIK.save_loaded_asset(o, False)
    print("alindi", len(T), "kaldirilan aktor", n)


al()
