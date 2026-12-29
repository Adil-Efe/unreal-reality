# make_facade.py çıktısını kurar. common.py'den sonra. ARG: seviye, kit, dosya (yerlesim.json), yer [x, y, z], donus, onek
import json


def cephe():
    sinir()
    J, onek, V = json.load(open(ARG["dosya"], encoding="utf-8")), ARG.get("onek", "UR_Cephe_"), unreal.Vector
    assert onek.startswith("UR_")
    [AKTOR.destroy_actor(x) for x in AKTOR.get_all_level_actors() if x.get_actor_label().startswith(onek)]
    ana = unreal.Transform(V(*ARG["yer"]), unreal.Rotator(roll=0, pitch=0, yaw=ARG.get("donus", 0)), V(1, 1, 1))
    for n, p in enumerate(J):
        s = V(*[v / 100. for v in p["kup"]]) if "kup" in p else V(1, 1, 1)
        q = unreal.load_asset("/Engine/BasicShapes/Cube" if "kup" in p else KIT + "/Model/SM_UR_" + p["model"])
        m = unreal.load_asset(KIT + "/Malzeme/MI_UR_" + p["malzeme"])
        assert q and m, p
        x = AKTOR.spawn_actor_from_class(unreal.StaticMeshActor, V(0, 0, 0))
        x.set_actor_transform(unreal.Transform(V(*p["yer"]), unreal.Rotator(), s).multiply(ana), False, False)
        x.static_mesh_component.set_static_mesh(q)
        x.static_mesh_component.set_material(0, m)
        x.set_actor_label("%s%03d_%s" % (onek, n, p.get("model", p.get("ad"))))
        x.set_folder_path("UR_Cephe")
    print("parca", len(J), "kayit", SEVIYE.save_current_level())


cephe()
