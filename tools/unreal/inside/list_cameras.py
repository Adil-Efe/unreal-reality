# Açık seviyedeki kameraları yazar; yalnızca okur. common.py'den sonra. ARG: cikti
import json


def kameralar():
    L = []
    for x in AKTOR.get_all_level_actors():
        if not isinstance(x, unreal.CameraActor):
            continue
        p, r, c = x.get_actor_location(), x.get_actor_rotation(), x.camera_component
        L.append({"kamera": x.get_actor_label(), "klasor": str(x.get_folder_path()), "yer": [round(v, 1) for v in (p.x, p.y, p.z)],
                  "yon": [round(v, 2) for v in (r.pitch, r.yaw, r.roll)], "gorus": round(c.field_of_view, 1)})
    json.dump({"seviye": seviye_yolu(), "kameralar": L}, open(ARG["cikti"], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print("kamera", len(L))


kameralar()
