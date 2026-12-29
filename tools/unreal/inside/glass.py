# Kameranın gördüğü camların köşelerini yazar; combine_frames.py cam içinde temiz kareyi kullanır. Yalnızca okur.
# common.py'den sonra. ARG: seviye, kamera, cikti
# Cam: bütün malzemeleri saydam (Translucent) olan ince model. Bütün pencereleri tek modelde
# toplanmış cephe karenin büyük parçasını kaplar; o maske sayılmaz, "buyuk" olarak bildirilir.
import json
import math


def camlar():
    sinir()
    kam = etiketli(ARG["kamera"])
    assert kam, "kamera yok: " + ARG["kamera"]
    k = kam.camera_component
    yer, d = k.get_world_location(), k.get_world_rotation()
    on, sag, ust = (f(d) for f in (unreal.MathLibrary.get_forward_vector, unreal.MathLibrary.get_right_vector, unreal.MathLibrary.get_up_vector))
    t = math.tan(math.radians(k.field_of_view / 2))
    saydam, model, L, buyuk = {}, {}, [], 0

    def saydammi(m):
        y = m.get_path_name() if m else ""
        if y not in saydam:
            b = m.get_base_material() if m else None
            saydam[y] = bool(b) and b.get_editor_property("blend_mode") == unreal.BlendMode.BLEND_TRANSLUCENT
        return saydam[y]
    for x in AKTOR.get_all_level_actors():
        if x.get_editor_property("hidden"):
            continue
        for c in x.get_components_by_class(unreal.StaticMeshComponent):
            m = c.static_mesh
            if not m or not c.is_visible():
                continue
            M = c.get_materials()
            if not M or not all(saydammi(q) for q in M):
                continue
            if m not in model:
                b = m.get_bounding_box()
                model[m] = [unreal.Vector(p, q, r) for p in (b.min.x, b.max.x) for q in (b.min.y, b.max.y) for r in (b.min.z, b.max.z)]
            T = [c.get_instance_transform(i, True) for i in range(c.get_instance_count())] if isinstance(c, unreal.InstancedStaticMeshComponent) else [c.get_world_transform()]
            for w in T:
                K = []
                for p in model[m]:
                    v = unreal.MathLibrary.transform_location(w, p).subtract(yer)
                    K.append([round(v.dot(q), 2) for q in (on, sag, ust)])
                if min(q[0] for q in K) <= 10:
                    continue
                X, Y = [q[1] / q[0] / t for q in K], [q[2] / q[0] / t for q in K]
                if max(X) < -1 or min(X) > 1 or max(Y) < -1 or min(Y) > 1:
                    continue
                if (max(X) - min(X)) * (max(Y) - min(Y)) > .6:
                    buyuk += 1
                    continue
                L.append(K)
    json.dump({"odak": 1 / t, "sen": [2, 2], "cam": L}, open(ARG["cikti"], "w", encoding="utf-8"))
    print("cam", len(L), "buyuk", buyuk)


camlar()
