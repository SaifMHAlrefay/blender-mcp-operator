#!/usr/bin/env python3
"""Incremental versioned save: scene.blend -> scene_v001.blend, scene_v007.blend -> scene_v008.blend.

In Blender:  ns = {}; exec(open(PATH).read(), ns); print(ns["safe_save"]())   # keeps working in new version
             ns["safe_save"](copy=True)   # write a backup copy, stay in the current file
Check:       python safe_save.py --selftest
"""
import os
import re
import sys

try:
    import bpy
except ImportError:
    bpy = None

VER = re.compile(r"^(?P<stem>.*?)[_-]v(?P<num>\d{2,4})$", re.I)


def next_version_path(path, existing=()):
    """Return the next free _v### path. `existing` lets tests fake the folder contents."""
    folder, name = os.path.split(path)
    stem, ext = os.path.splitext(name)
    m = VER.match(stem)
    base, num, width = (m["stem"], int(m["num"]), len(m["num"])) if m else (stem, 0, 3)
    taken = set(existing) | (set(os.listdir(folder)) if folder and os.path.isdir(folder) else set())
    n = num + 1
    while f"{base}_v{n:0{width}d}{ext}" in taken:
        n += 1
    return os.path.join(folder, f"{base}_v{n:0{width}d}{ext}")


def safe_save(copy=False, fallback_dir=None):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    cur = bpy.data.filepath
    if not cur:
        d = fallback_dir or os.path.expanduser("~")
        cur = os.path.join(d, "untitled.blend")
    target = next_version_path(cur)
    bpy.ops.wm.save_as_mainfile(filepath=target, copy=copy)
    return {"saved": target, "working_file": bpy.data.filepath, "copy": copy}


def selftest():
    assert next_version_path("/x/shot.blend", existing=[]) == "/x/shot_v001.blend"
    assert next_version_path("/x/shot_v007.blend", existing=["shot_v008.blend"]) == "/x/shot_v009.blend"
    assert next_version_path("car-v12.blend", existing=[]) == "car_v13.blend"
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    import tempfile
    bpy.ops.wm.read_factory_settings(use_empty=False)
    d = tempfile.mkdtemp()
    r1 = safe_save(fallback_dir=d)
    r2 = safe_save(copy=True)
    assert os.path.exists(r1["saved"]) and r1["saved"].endswith("untitled_v001.blend")
    assert r2["saved"].endswith("untitled_v002.blend") and bpy.data.filepath == r1["saved"]
    print("selftest ok: v001 saved and opened, v002 written as copy — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        print(safe_save())
