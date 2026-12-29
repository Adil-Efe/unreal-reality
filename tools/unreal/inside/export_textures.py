# Oyun içindeki dokuları diske PNG olarak yazar; projede bir şey değiştirmez. ue.py --ayri ile çalışır.
# ARG: dokular {dosya adı: oyun yolu}, klasor
import os
import unreal
for ad, yol in ARG["dokular"].items():
    t = unreal.AssetExportTask()
    t.object = unreal.load_asset(yol)
    t.filename = ARG["klasor"] + "/" + ad + ".png"
    t.automated, t.prompt, t.replace_identical = True, False, False
    t.exporter = unreal.TextureExporterPNG()
    print(ad, "var" if os.path.exists(t.filename) else unreal.Exporter.run_asset_export_task(t))
