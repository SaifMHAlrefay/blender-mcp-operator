#!/usr/bin/env python3
"""Apply preview/final render presets (and restore them), plus render-time estimates.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             saved = ns["apply_preset"]("preview")      # returns previous values
             ... render ...
             ns["restore"](saved)
CLI estimate: python render_budget.py --estimate 18 --frames 300      (seconds per frame, frames)
Check:        python render_budget.py --selftest
"""
import argparse
import sys

try:
    import bpy
except ImportError:
    bpy = None

PRESETS = {
    "lookdev": dict(pct=50, cycles_samples=64, threshold=0.08, eevee_samples=16, denoise=True, simplify_subdiv=1),
    "preview": dict(pct=50, cycles_samples=128, threshold=0.05, eevee_samples=32, denoise=True, simplify_subdiv=2),
    "final": dict(pct=100, cycles_samples=1024, threshold=0.01, eevee_samples=128, denoise=True, simplify_subdiv=None),
}


def estimate(sec_per_frame, frames, overhead=0.1):
    total = sec_per_frame * frames * (1 + overhead)
    h, rem = divmod(int(round(total)), 3600)
    m, s = divmod(rem, 60)
    return total, f"{h}h {m:02d}m {s:02d}s"


def _props(sc):
    r = sc.render
    return {
        (r, "resolution_percentage"): None, (r, "use_simplify"): None, (r, "simplify_subdivision_render"): None,
        (sc.cycles, "samples"): None, (sc.cycles, "adaptive_threshold"): None,
        (sc.cycles, "use_adaptive_sampling"): None, (sc.cycles, "use_denoising"): None,
        (sc.eevee, "taa_render_samples"): None,
    }


def apply_preset(name, scene=None):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    p = PRESETS[name]
    sc = scene or bpy.context.scene
    saved = [(owner, attr, getattr(owner, attr)) for (owner, attr) in _props(sc)]
    r = sc.render
    r.resolution_percentage = p["pct"]
    sc.cycles.samples = p["cycles_samples"]
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = p["threshold"]
    sc.cycles.use_denoising = p["denoise"]
    sc.eevee.taa_render_samples = p["eevee_samples"]
    if p["simplify_subdiv"] is not None:
        r.use_simplify = True
        r.simplify_subdivision_render = p["simplify_subdiv"]
    return saved


def restore(saved):
    for owner, attr, val in saved:
        setattr(owner, attr, val)


def selftest():
    total, txt = estimate(18, 300, 0.1)
    assert round(total) == 5940 and txt == "1h 39m 00s", (total, txt)
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    sc = bpy.context.scene
    before = (sc.render.resolution_percentage, sc.cycles.samples)
    saved = apply_preset("preview")
    assert sc.render.resolution_percentage == 50 and sc.cycles.samples == 128
    restore(saved)
    assert (sc.render.resolution_percentage, sc.cycles.samples) == before
    print("selftest ok: 18 s x 300 frames = 1h 39m; preview applied and restored — blender ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--estimate", type=float, help="seconds per frame")
    ap.add_argument("--frames", type=int, default=1)
    ap.add_argument("--overhead", type=float, default=0.1)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else None)
    if a.selftest:
        return selftest()
    if a.estimate:
        print(estimate(a.estimate, a.frames, a.overhead)[1])


if __name__ == "__main__":
    main()
