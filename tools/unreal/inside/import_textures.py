# Doku dosyalarını kite alır; oyunda var olanı atlar. ue.py --ayri ile çalışır, açık editörü etkilemez.
# Dosya adı sonu türü belirler: _BaseColor, _Normal, _Roughness, _AmbientOcclusion. ARG: klasor, kit
import glob
import os
import unreal
E, T = unreal.EditorAssetLibrary, unreal.AssetToolsHelpers.get_asset_tools()
D, yeni = ARG.get("kit", "/Game/UR_Kit") + "/Doku", 0
for f in sorted(glob.glob(ARG["klasor"] + "/T_UR_*.*")):
    ad, uz = os.path.splitext(os.path.basename(f))
    if uz.lower() not in (".png", ".jpg", ".tga") or E.does_asset_exist(D + "/" + ad):
        continue
    t = unreal.AssetImportTask()
    t.filename, t.destination_path, t.destination_name = f.replace("\\", "/"), D, ad
    t.automated, t.save, t.replace_existing = True, False, False
    T.import_asset_tasks([t])  # C02: guvenli (tek tek, sahnede kullanılmayan yeni doku)
    o = unreal.load_asset(D + "/" + ad)
    assert o, "alınamadı: " + ad
    renk, normal = ad.endswith("BaseColor"), ad.endswith("Normal")
    C = unreal.TextureCompressionSettings
    o.set_editor_property("compression_settings", C.TC_BC7 if renk else C.TC_NORMALMAP if normal else C.TC_MASKS)
    o.set_editor_property("srgb", renk)
    o.set_editor_property("virtual_texture_streaming", False)
    assert E.save_loaded_asset(o, False), "kaydedilemedi: " + ad
    yeni += 1
print("yeni doku", yeni, "toplam", len(E.list_assets(D)))
