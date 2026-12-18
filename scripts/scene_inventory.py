#!/usr/bin/env python3
"""Scene inventory: a JSON snapshot of a Blender scene to read before editing anything.

In Blender (connector):  ns = {}; exec(open(PATH).read(), ns); print(ns["inventory_json"]())
Background:              blender -b file.blend --python scene_inventory.py
Check:                   python scene_inventory.py --selftest
"""
import json
import sys

try:
    import bpy
except ImportError:
    bpy = None


def tri_count(poly_sizes):
    """Triangles from a list of polygon vertex counts (n-gon of n verts -> n-2 tris)."""
    return sum(max(0, n - 2) for n in poly_sizes)


def summarize(objects):
    """Totals and warnings from a list of object dicts (pure, testable)."""
    warnings = []
    for o in objects:
        if o.get("type") == "MESH":
            if any(abs(s - 1.0) > 1e-4 for s in o.get("scale", (1, 1, 1))):
                warnings.append(f"{o['name']}: unapplied scale {tuple(round(s, 3) for s in o['scale'])}")
            if o.get("ngons", 0):
                warnings.append(f"{o['name']}: {o['ngons']} n-gons")
            if o.get("tris", 0) > 500_000:
                warnings.append(f"{o['name']}: very heavy ({o['tris']:,} tris)")
    total = sum(o.get("tris", 0) for o in objects)
    return {"objects": len(objects), "total_tris": total, "warnings": warnings}


def inventory():
    if bpy is None:
        raise RuntimeError("run inside Blender")
    sc = bpy.context.scene
    dg = bpy.context.evaluated_depsgraph_get()
    objs = []
    for ob in sc.objects:
        d = {"name": ob.name, "type": ob.type, "collection": ob.users_collection[0].name if ob.users_collection else "",
             "scale": tuple(ob.scale), "hidden": ob.hide_get() if hasattr(ob, "hide_get") else False,
             "modifiers": [m.type for m in getattr(ob, "modifiers", [])]}
        if ob.type == "MESH":
            ev = ob.evaluated_get(dg)
            me = ev.to_mesh()
            sizes = [len(p.vertices) for p in me.polygons]
            d.update(tris=tri_count(sizes), ngons=sum(1 for s in sizes if s > 4),
                     materials=[s.material.name for s in ob.material_slots if s.material])
            ev.to_mesh_clear()
        elif ob.type == "CAMERA":
            d.update(lens_mm=round(ob.data.lens, 2), sensor_mm=ob.data.sensor_width)
        elif ob.type == "LIGHT":
            d.update(light=ob.data.type, watts=round(ob.data.energy, 2))
        objs.append(d)
    r = sc.render
    info = {
        "blender": bpy.app.version_string, "file": bpy.data.filepath or "(unsaved)",
        "scene": sc.name, "engine": r.engine,
        "resolution": [r.resolution_x, r.resolution_y, r.resolution_percentage],
        "fps": round(r.fps / r.fps_base, 3), "frames": [sc.frame_start, sc.frame_end],
        "units": {"system": sc.unit_settings.system, "scale_length": sc.unit_settings.scale_length},
        "camera": sc.camera.name if sc.camera else None,
        "color": {"view": sc.view_settings.view_transform, "look": sc.view_settings.look,
                  "exposure": sc.view_settings.exposure},
        "world": sc.world.name if sc.world else None,
        "summary": summarize(objs), "objects": objs,
    }
    return info


def inventory_json():
    return json.dumps(inventory(), indent=1, default=str)


def selftest():
    assert tri_count([3, 4, 5]) == 1 + 2 + 3
    s = summarize([{"name": "A", "type": "MESH", "scale": (2, 2, 2), "tris": 12, "ngons": 1}])
    assert s["total_tris"] == 12 and len(s["warnings"]) == 2
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)   # selftest only: fresh test scene
    info = inventory()
    cube = next(o for o in info["objects"] if o["name"] == "Cube")
    assert cube["tris"] == 12 and info["camera"] == "Camera", info
    json.dumps(info, default=str)
    print(f"selftest ok: Cube 12 tris, camera found, engine {info['engine']} — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        print(inventory_json())
