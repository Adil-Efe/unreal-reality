# Tek kameradan bir ya da birkaç kareyi kuyruğa koyar ve başlatır; dönüşü beklemez. common.py'den sonra.
# ARG: seviye, kamera, klasor, ad, ornek, en, boy, yol ("PT" | "LUMEN"), giderici, isinma, exr, kare, giderici_karo (piksel, -1 = motorun kendi değeri), ek_ayar {konsol: değer}
# Bitince <klasor>/<ad>.json yazılır. Seviye kaydedilmiş olmalı: render, diskteki seviyeyi açar.
import json


def sekans(kam):
    """Kameraya bir karelik çekim; varsa kamera bağı yenilenir (kamera silinip yeniden konmuş olabilir)."""
    ad = "SEQ_" + "".join(c if c.isalnum() else "_" for c in kam.get_actor_label())
    klasor = KIT + "/Sekans/" + seviye_yolu().split("/")[-1]
    y = klasor + "/" + ad
    s = unreal.load_asset(y) if VARLIK.does_asset_exist(y) else ARAC.create_asset(ad, klasor, unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
    for b in s.get_bindings():
        b.remove()
    for t in s.get_tracks():
        s.remove_track(t)
    s.set_display_rate(unreal.FrameRate(25, 1))
    s.set_playback_start(0)
    s.set_playback_end(max(1, ARG.get("kare", 1)))
    b = s.add_possessable(kam)
    x = s.add_track(unreal.MovieSceneCameraCutTrack).add_section()
    x.set_range(0, max(8, ARG.get("kare", 1)))
    i = unreal.MovieSceneObjectBindingID()
    i.set_editor_property("guid", b.get_id())
    x.set_camera_binding_id(i)
    VARLIK.save_loaded_asset(s, False)
    return y


def kuyruk():
    sinir()
    Q = unreal.get_editor_subsystem(unreal.MoviePipelineQueueSubsystem)
    assert not Q.is_rendering(), "render sürüyor"
    assert not unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages(), "seviye kaydedilmemiş"
    q = Q.get_queue()
    for j in list(q.get_jobs()):
        if j.job_name.startswith("UR_"):
            q.delete_job(j)
    assert not q.get_jobs(), "kuyrukta başka iş var"
    kam = etiketli(ARG["kamera"])
    assert kam, "kamera yok: " + ARG["kamera"]
    y, L, ad, klasor, pt = sekans(kam), seviye_yolu(), ARG["ad"], ARG["klasor"], ARG.get("yol", "PT") == "PT"
    n = ARG.get("kare", 1)
    j = q.allocate_new_job(unreal.MoviePipelineExecutorJob)
    j.job_name = "UR_" + ad
    j.sequence = unreal.SoftObjectPath(y + "." + y.split("/")[-1])
    j.map = unreal.SoftObjectPath(L + "." + L.split("/")[-1])
    f = j.get_configuration().find_or_add_setting_by_class
    o = f(unreal.MoviePipelineOutputSetting)
    o.output_directory = unreal.DirectoryPath(klasor)
    o.file_name_format = ad + (".{frame_number}" if n > 1 else "")
    o.output_resolution = unreal.IntPoint(ARG["en"], ARG["boy"])
    o.override_existing_output = False
    o.use_custom_playback_range, o.custom_start_frame, o.custom_end_frame = True, 0, n
    f(unreal.MoviePipelineImageSequenceOutput_PNG)
    if ARG.get("exr"):
        f(unreal.MoviePipelineImageSequenceOutput_EXR)
    a = f(unreal.MoviePipelineAntiAliasingSetting)
    a.override_anti_aliasing = True
    a.anti_aliasing_method = unreal.AntiAliasingMethod.AAM_NONE if pt else unreal.AntiAliasingMethod.AAM_TSR
    a.spatial_sample_count, a.temporal_sample_count = ARG["ornek"], 1
    a.engine_warm_up_count = a.render_warm_up_count = ARG.get("isinma", 100)
    a.use_camera_cut_for_warm_up = False
    f(unreal.MoviePipelineDeferredPass_PathTracer if pt else unreal.MoviePipelineDeferredPassBase)
    k = f(unreal.MoviePipelineConsoleVariableSetting)
    # InstancedStaticMeshes.Culling 0: açıkken uzak çim ve ince dal siliniyor (T20)
    for ay, v in {"r.RayTracing.Culling": 0., "r.RayTracing.Geometry.InstancedStaticMeshes.Culling": 0., "r.RayTracing.Nanite.Mode": 1.,
                  # GPU parçacıkları (fıskiye) kuyruk kapanırken birikip çökertebiliyor; 0 = işleme, sırada tut
                  "fx.Niagara.Batcher.TickFlush.Mode": 0., "r.PathTracing.FilterWidth": 1.25, "r.PathTracing.Denoiser": 1. if ARG.get("giderici", True) else 0.,
                  **ARG.get("ek_ayar", {})}.items():
        k.add_or_update_console_variable(ay, float(v))
    if pt and ARG.get("giderici", True):
        # Bellek darken küçük karo gidericinin ekran kartı belleğini düşürür (motorun en küçüğü 768); süreye etkisi ölçülmedi.
        # Yalnızca bu oturumda geçerli, projeye yazılmaz.
        g = unreal.load_class(None, "/Script/NNEDenoiser.NNEDenoiserSettings")
        if g:
            unreal.get_default_object(g).set_editor_property("MaximumTileSizeOverride", ARG.get("giderici_karo", 768))
    os.makedirs(klasor, exist_ok=True)
    e, bas = unreal.MoviePipelinePIEExecutor(), time.time()

    def bitti(_, tamam):
        with open(klasor + "/" + ad + ".json", "w", encoding="utf-8") as g:
            json.dump({"ad": ad, "tamam": bool(tamam), "sure": round(time.time() - bas, 1), "ornek": ARG["ornek"], "en": ARG["en"]}, g)
        unreal._ur_yurutucu = None
    e.on_executor_finished_delegate.add_callable_unique(bitti)
    unreal._ur_yurutucu = e  # çöp toplayıcı bitmeden silmesin
    Q.render_queue_with_executor_instance(e)
    print("basladi", ad)


kuyruk()
