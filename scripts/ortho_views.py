#!/usr/bin/env python3
"""Quick check renders from front, side, top and the scene camera (when no viewport screenshot).

In Blender:  ns = {}; exec(open(PATH).read(), ns); ns["ortho_views"]("/tmp/checks", size=512)
Renders small Workbench images framed on the visible meshes, then removes its temporary cameras.
Check:       python ortho_views.py --selftest
"""
import math
import os
import sys

try:
    import bpy
    from mathutils import Vector
except ImportError:
    bpy = None

VIEWS = {"front": (0, -1, 0), "side": (1, 0, 0), "top": (0, 0, 1)}


def bounds(points):
    """Axis-aligned bounds (min, max, centre, max extent) of a list of xyz tuples."""
    mn = [min(p[i] for p in points) for i in range(3)]
    mx = [max(p[i] for p in points) for i in range(3)]
    c = [(a + b) / 2 for a, b in zip(mn, mx)]
    return mn, mx, c, max(b - a for a, b in zip(mn, mx))


def ortho_views(out_dir, size=512, include_camera=True, engine="BLENDER_WORKBENCH"):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    bpy.context.view_layer.update()
    sc = bpy.context.scene
    meshes = [o for o in sc.objects if o.type == "MESH" and o.visible_get()]
    if not meshes:
        return {"error": "no visible meshes"}
    pts = [tuple(o.matrix_world @ Vector(c)) for o in meshes for c in o.bound_box]
    _, _, centre, ext = bounds(pts)
    os.makedirs(out_dir, exist_ok=True)
    r = sc.render
    keep = (r.engine, r.resolution_x, r.resolution_y, r.resolution_percentage, r.filepath, sc.camera)
    r.engine, r.resolution_x, r.resolution_y, r.resolution_percentage = engine, size, size, 100
    written = []
    try:
        for name, d in VIEWS.items():
            cd = bpy.data.cameras.new(f"_chk_{name}")
            cd.type, cd.ortho_scale = "ORTHO", ext * 1.25 or 1
            cam = bpy.data.objects.new(f"_chk_{name}", cd)
            sc.collection.objects.link(cam)
            dist = ext * 3 + 1
            cam.location = Vector(centre) + Vector(d) * dist
            cam.rotation_euler = (Vector(centre) - cam.location).to_track_quat("-Z", "Y").to_euler()
            cd.clip_end = dist * 4
            sc.camera = cam
            r.filepath = os.path.join(out_dir, f"check_{name}.png")
            bpy.ops.render.render(write_still=True)
            written.append(r.filepath)
            bpy.data.objects.remove(cam)
            bpy.data.cameras.remove(cd)
        if include_camera and keep[5]:
            sc.camera = keep[5]
            r.filepath = os.path.join(out_dir, "check_camera.png")
            bpy.ops.render.render(write_still=True)
            written.append(r.filepath)
    finally:
        r.engine, r.resolution_x, r.resolution_y, r.resolution_percentage, r.filepath, sc.camera = keep
    return {"written": written}


def selftest():
    mn, mx, c, ext = bounds([(0, 0, 0), (2, 1, 4)])
    assert c == [1.0, 0.5, 2.0] and ext == 4
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    import tempfile
    bpy.ops.wm.read_factory_settings(use_empty=False)
    d = tempfile.mkdtemp()
    res = ortho_views(d, size=64)
    assert len(res["written"]) == 4 and all(os.path.exists(p) for p in res["written"]), res
    assert not any(o.name.startswith("_chk_") for o in bpy.data.objects)
    print("selftest ok: 4 check renders written, temporary cameras removed — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        print(ortho_views(sys.argv[-1] if len(sys.argv) > 1 else "/tmp/checks"))
