# Blender and engine versions (checked December 2026 — re-verify each release)

| Version | Date | Notes |
|---|---|---|
| Blender 4.5 LTS | July 2025 | Supported until July 2027 |
| Blender 5.0 | 18 Nov 2025 | ACES 1.3/2.0 views and ACEScg/Rec.2020 working spaces; HDR output; volume grids/SDF in Geometry Nodes; Cycles null-scattering volumes, NanoVDB; Render Time pass |
| Blender 5.1 | 17 Mar 2026 | Python 3.13, OCIO 2.5; EEVEE Raycast node; Gaussian-smooth F-curve modifier; faster action and shape-key evaluation |
| **Blender 5.2 LTS** | 14 Jul 2026 | Supported to Jul 2028 — **default target for scripts**. Experimental GN hair/cloth physics (XPBD); lists and bundles in GN; remote asset libraries; Cycles texture cache; Principled Thin Wall; native Circle/Space/Flatten tools |
| Blender 5.3 | 10 Nov 2026 | Gaussian splat import (PLY/SPZ, no export); DLSS viewport denoiser (NVIDIA driver 620+); Cycles dispersion; EEVEE panoramic cameras; compositor effects stack; GN fluid building blocks; opt-in Project system; Vulkan default on Windows and Linux; macOS 13 minimum |
| Blender 5.4 | alpha | Do not target |

## API changes that break scripts

| Change | From | What to do |
|---|---|---|
| Geometry Nodes modifier inputs: `mod["Socket_2"] = x` replaced by RNA properties under `mod.properties.inputs` | 5.2 | Detect version; use the helper in `geometry-nodes-procedural/scripts/gn_set_input.py` pattern |
| GN tool asset files must be re-saved; some socket identifiers (Compare, Random Value) changed | 5.2 | Re-save assets; look sockets up by name, not index |
| PLY import node output renamed "Geometry" | 5.3 | Look up outputs by name |
| Grease Pencil "Frame Duration" disabled; end frames become empty drawings | 5.3 | Don't rely on frame-duration scripts |
| Layered/slotted actions (`action.layers[].strips[].channelbag(slot).fcurves`) | 4.4 | Use a helper that falls back to `action.fcurves` on older files |
| AgX default view transform; Filmic deprecated | 4.0 | Use AgX (or ACES/Khronos PBR Neutral by intent) |
| EEVEE engine id `BLENDER_EEVEE` (EEVEE Next) | 4.2 | Don't use `BLENDER_EEVEE_NEXT` |

## Version-safe pattern
```python
import bpy
V = bpy.app.version            # e.g. (5, 2, 6)
if V >= (5, 2, 0):
    ...                        # new API
else:
    ...                        # legacy API
```

## Engines and tools (December 2026)

| Tool | Version / status |
|---|---|
| Unreal Engine | 5.9 (10 Dec 2026): Experimental Unreal MCP and expanded Python (Sequencer, Niagara, PCG, materials, animation…), Gaussian splat import, AI motion generation in Sequencer, new animation framework, web/WebGPU target. 5.8 was billed as the last planned major UE5 release |
| Unreal features | 5.7: PCG and Substrate production-ready, Nanite Foliage experimental. 5.8: MegaLights and Dataflow production-ready, Mesh Terrain experimental |
| VFX Reference Platform | CY2027: Python 3.13, OpenColorIO 2.6 |
| glTF | `KHR_gaussian_splatting` ratified (2026) |
