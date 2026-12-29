# Path Tracer ince geometriyi (Nanite) kendisi istemez: bellekte yalnızca editör ekranının çizdiği ayrıntı bulunur.
# Render'dan hemen önce ekranı kameraya çevirir ve ayrıntıyı ister. Ayarlar yalnızca açık oturumda geçerlidir.
# common.py'den sonra. ARG: kamera, asama ("golge" | "kamera" | "geri"), kenar
HAVUZ = 1536  # MB; ekran kartının tek parça sınırı 2048, üstü Unreal'i çökertir (C01)


def ayrinti():
    if ARG["asama"] == "geri":
        konsol("r.Nanite.MaxPixelsPerEdge 1")
        konsol("r.Nanite.Streaming.StreamingPoolSize 512")
        konsol("r.Nanite.Streaming.QualityScale.MinQuality 0.3")
        return
    k = etiketli(ARG["kamera"])
    assert k, "kamera yok: " + ARG["kamera"]
    if int(float(unreal.SystemLibrary.get_console_variable_string_value("r.Nanite.Streaming.StreamingPoolSize"))) != HAVUZ:
        konsol("r.Nanite.Streaming.StreamingPoolSize %d" % HAVUZ)
    golge = ARG["asama"] == "golge"
    konsol("r.Nanite.MaxPixelsPerEdge %g" % (1. if golge else ARG.get("kenar", .2)))
    konsol("r.Nanite.Streaming.QualityScale.MinQuality 1")
    p, r = k.get_actor_location(), k.get_actor_rotation()
    if golge:  # kameranın arkasındaki, kadraja gölge düşüren ağaçlar
        p, r = p + k.get_actor_forward_vector() * 300, unreal.Rotator(roll=0, pitch=5, yaw=r.yaw + 180)
    unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).set_level_viewport_camera_info(p, r)
    SEVIYE.editor_set_viewport_realtime(True)
    SEVIYE.editor_invalidate_viewports()


ayrinti()
