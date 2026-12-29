# make_plants.py çıktısını kurar. common.py'den sonra. ARG: seviye, kit, dosya (yerlesim.json), onek
# Yeniden çalıştırınca yalnızca kendi önekli aktörlerini yeniler.
import json
import random


def bitki():
    sinir()
    random.seed(12)
    J, onek, V, R = json.load(open(ARG["dosya"], encoding="utf-8")), ARG.get("onek", "UR_Bitki_"), unreal.Vector, unreal.Rotator
    assert onek.startswith("UR_")
    SS = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
    [AKTOR.destroy_actor(x) for x in AKTOR.get_all_level_actors() if x.get_actor_label().startswith(onek)]
    n = [0]

    def coklu(ad, model, T, mal):
        if not T:
            return
        q, m = unreal.load_asset(KIT + "/Model/SM_UR_" + model), unreal.load_asset(KIT + "/Malzeme/MI_UR_" + mal)
        assert q and m, (model, mal)
        o = AKTOR.spawn_actor_from_class(unreal.Actor, V(0, 0, 0))
        o.set_actor_label(onek + ad)
        o.set_folder_path("UR_Peyzaj")
        H = unreal.HierarchicalInstancedStaticMeshComponent
        SS.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=SS.k2_gather_subobject_data_for_instance(o)[0], new_class=H))
        c = o.get_component_by_class(H)
        c.set_static_mesh(q)
        c.set_material(0, m)
        c.set_editor_property("evaluate_world_position_offset", False)
        c.add_instances(T, False, True)
        n[0] += len(T)
    for tur, model, ad, mal in (("cim", "Cim", 5, "Cim"), ("gur", "CimGur", 2, "CimGur"), ("kenar", "CimKenar", 2, "CimKenar"), ("kuru", "CimKuru", 2, "CimKuru")):
        for j in range(ad):
            coklu("%s_%d" % (tur, j), "%s_%d" % (model, j), [unreal.Transform(V(x, y, z - 1.2), R(roll=random.uniform(-3, 3), pitch=random.uniform(-3, 3), yaw=a), V(s, s, h))
                  for x, y, z, a, s, h in J["cim"].get(tur, [])[j::ad]], mal)
    G, I = {}, []
    for a in J["mazi"]:
        k, (x, y, z), s = J["agac"][a.get("tip", 0)], a["yer"], a.get("olcek", 1.)
        d = R(roll=0, pitch=0, yaw=a.get("donus", 0))
        B = unreal.Transform(V(x, y, z), d, V(s, s, s))
        I.append(unreal.Transform(V(x, y, z), d, V(s * k["r"] / 36., s * k["r"] / 36., s * k["H"] / 100.)))
        for tip, no, q, w, h, yaw, pit, o in k["dal"]:
            G.setdefault((tip, no), []).append(unreal.Transform(V(q, w, h), R(roll=random.uniform(-14, 14), pitch=pit, yaw=yaw), V(o, o, o)).multiply(B))
    for (tip, no), T in G.items():
        coklu("Mazi_%d_%d" % (tip, no), ("MaziUc_%d" if tip else "MaziDal_%d") % no, T, "Mazi")
    coklu("MaziIc", "MaziIc", I, "MaziIc")
    print("ornek", n[0], "kayit", SEVIYE.save_current_level())


bitki()
