# Birçok kameranın küçük Lumen önizlemesini tek render işinde alır: her kamera bir karelik ayrı çekim.
# common.py'den sonra. ARG: seviye, kameralar [etiket], klasor, ad, en, boy, isinma. Kare numarası = listedeki sıra.
import json


def onizleme():
    sinir()
    Q = unreal.get_editor_subsystem(unreal.MoviePipelineQueueSubsystem)
    assert not Q.is_rendering(), "render sürüyor"
    assert not unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages(), "seviye kaydedilmemiş"
    q = Q.get_queue()
    [q.delete_job(j) for j in list(q.get_jobs()) if j.job_name.startswith("UR_")]
    assert not q.get_jobs(), "kuyrukta başka iş var"
    L, ad, hepsi = seviye_yolu(), "SEQ_Onizleme", {}
    for x in AKTOR.get_all_level_actors():
        if isinstance(x, unreal.CameraActor):
            hepsi.setdefault(x.get_actor_label(), x)
    klasor = KIT + "/Sekans/" + L.split("/")[-1]
    y = klasor + "/" + ad
    s = unreal.load_asset(y) if VARLIK.does_asset_exist(y) else ARAC.create_asset(ad, klasor, unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
    [b.remove() for b in s.get_bindings()]
    [s.remove_track(t) for t in s.get_tracks()]
    K = ARG["kameralar"]
    s.set_display_rate(unreal.FrameRate(25, 1))
    s.set_playback_start(0)
    s.set_playback_end(len(K))
    t = s.add_track(unreal.MovieSceneCameraCutTrack)
    for n, k in enumerate(K):
        x = t.add_section()
        x.set_range(n, n + 1)
        i = unreal.MovieSceneObjectBindingID()
        i.set_editor_property("guid", s.add_possessable(hepsi[k]).get_id())
        x.set_camera_binding_id(i)
    VARLIK.save_loaded_asset(s, False)
    j = q.allocate_new_job(unreal.MoviePipelineExecutorJob)
    j.job_name, j.sequence, j.map = "UR_" + ARG["ad"], unreal.SoftObjectPath(y + "." + ad), unreal.SoftObjectPath(L + "." + L.split("/")[-1])
    f = j.get_configuration().find_or_add_setting_by_class
    o = f(unreal.MoviePipelineOutputSetting)
    o.output_directory, o.file_name_format = unreal.DirectoryPath(ARG["klasor"]), ARG["ad"] + ".{frame_number}"
    o.output_resolution, o.override_existing_output, o.zero_pad_frame_numbers = unreal.IntPoint(ARG["en"], ARG["boy"]), True, 4
    f(unreal.MoviePipelineImageSequenceOutput_JPG)
    a = f(unreal.MoviePipelineAntiAliasingSetting)
    a.override_anti_aliasing, a.anti_aliasing_method = True, unreal.AntiAliasingMethod.AAM_TSR
    a.spatial_sample_count = a.temporal_sample_count = 1
    a.engine_warm_up_count, a.render_warm_up_count, a.use_camera_cut_for_warm_up = 0, ARG.get("isinma", 24), False
    f(unreal.MoviePipelineDeferredPassBase)
    os.makedirs(ARG["klasor"], exist_ok=True)
    e, bas = unreal.MoviePipelinePIEExecutor(), time.time()

    def bitti(_, tamam):
        with open(ARG["klasor"] + "/" + ARG["ad"] + ".json", "w", encoding="utf-8") as g:
            json.dump({"tamam": bool(tamam), "sure": round(time.time() - bas, 1), "kameralar": K}, g, ensure_ascii=False)
        unreal._ur_yurutucu = None
    e.on_executor_finished_delegate.add_callable_unique(bitti)
    unreal._ur_yurutucu = e
    Q.render_queue_with_executor_instance(e)
    print("basladi", len(K))


onizleme()
