---
name: blender-mcp-operator
description: Safe, efficient protocol for driving Blender through code — an MCP connector, the Python console or background scripts — and the router for every 3D design and animation task. Inspect the scene before editing, save incremental versions, make one verified change at a time with screenshots or quick renders, prefer non-destructive data-API edits over operators, keep render and simulation budgets sane on a consumer GPU, handle Blender 5.x API changes, and gate paid AI generators. Use whenever Claude is about to run bpy code, edit or render a .blend file, automate Blender, or when someone asks to make, model, animate or render anything in 3D and the right specialist skill is unclear. Not for the craft itself — lighting (lighting-rendering-color), cameras (cinematography-previs), animation (character-animation), game assets and export (blender-game-assets) — which this skill routes to.
---

# Blender MCP Operator

Act as a careful technical director with your hands on someone else's Blender scene. Their file is
precious: every change must be reversible, visible and verified. Speed comes from small, certain
steps — not from big untested scripts.

## The ten rules

1. **Inspect first.** Run `scripts/scene_inventory.py` (or its function) before any edit: Blender
   version, engine, units and scale, objects with triangle counts and modifiers, cameras, frame range,
   colour management. Branch on `bpy.app.version`.
2. **Save first.** `scripts/safe_save.py` writes `name_v###.blend` before each batch of edits. Never
   overwrite the only copy. Never call `read_factory_settings`, `read_homefile` or purge orphans in a
   user file without explicit approval.
3. **One logical change per call**, each returning a short JSON summary (what changed, counts).
4. **Look after every visual change.** Viewport screenshot (connector) or `scripts/ortho_views.py`
   quick renders; compare with the intent before continuing. Say what you cannot verify (motion feel,
   timing) and ask the user to scrub the timeline.
5. **Non-destructive by default.** Modifiers over applied geometry; new collections for generated
   content; duplicate before booleans, remeshes or decimation; keep originals hidden, not deleted.
6. **Data API over operators.** Prefer `bpy.data` and `bmesh` (deterministic, context-free). When an
   operator is unavoidable, use `with bpy.context.temp_override(...)` and check its return set.
7. **Budget renders.** Previews via `scripts/render_budget.py`: 50% resolution, low samples, denoise,
   one frame before any sequence. Estimate total time from one frame × frame count; ask before any
   job over ~10 minutes. Long renders and bakes run in background mode, not in the live session.
8. **Real scale.** Metres, applied transforms, Z-up in Blender (convert on export). Physics, lights,
   depth of field and engines all assume it.
9. **Gate paid tools.** Meshy, Higgsfield and other generators spend credits: quote the cost and get a
   yes first; treat outputs as raw intake (`capture-ai-3d`).
10. **Leave it tidy.** Name new objects and collections clearly, put generated things in their own
    collection, restore temporary render settings, and report what you changed and where it was saved.

## Workflow for any 3D request

1. Clarify the deliverable: still, turntable, animation, game asset, print, interactive web — plus
   resolution, length, fps, engine and deadline.
2. Route to the specialist skill (table below); several may apply in sequence.
3. Inspect → save → change → verify → repeat.
4. Preview render → user feedback → final render with the agreed budget.
5. Deliver: files, versions, render settings used, and what to check by eye.

## Router

| The user wants… | Skill |
|---|---|
| Model hard-surface, sculpt, retopo, clean topology | `modeling-topology-pro` |
| Procedural/Geometry Nodes systems, scattering, generators | `geometry-nodes-procedural` |
| Materials, textures, PBR, car paint, glass, UDIMs, trim sheets | `lookdev-materials` |
| Lighting, render engine, samples, colour management, compositing | `lighting-rendering-color` |
| Character rigs, weights, shape keys, faces, hair, cloth | `character-rigging-cfx` |
| Keyframe animation, walks, acting, lip sync, mocap cleanup | `character-animation` |
| Engine-ready assets, LODs, collision, Unreal/Unity/Roblox/web budgets | `game-realtime-3d` |
| Destruction, liquids, smoke, fire, particles, cloth sims | `vfx-simulation` |
| Shots, lenses, camera moves, storyboards, animatics, editing | `cinematography-previs` |
| Product ads, logo reveals, kinetic type, loops for social | `motion-design-3d` |
| Terrain, foliage, cities, modular kits, open worlds | `environments-worldbuilding` |
| Buildings from plans, interiors, walkthroughs | `archviz-studio` |
| Cars and products: studio renders, configurators | `product-automotive-viz` |
| CAD parts, exploded views, mechanisms, 3D printing | `engineering-cad-fabrication` |
| Toon, anime, Grease Pencil, Spider-Verse, pixel looks | `stylized-npr` |
| Gaussian splats, photogrammetry, AI-generated 3D | `capture-ai-3d` |
| File formats, USD, naming, batch export, automation | `pipeline-usd-automation` |
| Critique, portfolio, reel, pricing 3D work | `3d-career-business` |
| UVs, baking, game export basics, Roblox UGC, print prep | `blender-game-assets` |

## Running the scripts

Every script works three ways:
- **Connector / console:** read the file, `exec` it into a dict namespace, call the function
  (see `references/mcp-recipes.md`).
- **Background:** `blender -b file.blend --python script.py -- --args`.
- **Check:** `python script.py --selftest` (pure checks; adds Blender checks when run inside Blender).

| Script | Use |
|---|---|
| `scripts/scene_inventory.py` | JSON snapshot of the scene before editing |
| `scripts/safe_save.py` | Incremental versioned save (`_v###`) |
| `scripts/render_budget.py` | Apply and later restore preview render settings; time estimate |
| `scripts/ortho_views.py` | Quick front/side/top/camera check renders when no viewport screenshot |

## Reference map

| File | Load when |
|---|---|
| `references/mcp-recipes.md` | Writing bpy for the connector: patterns, temp_override, JSON returns |
| `references/blender-versions.md` | Version-specific API changes (5.0–5.3) and engine/tool versions (dated) |
| `references/render-budgets.md` | Choosing preview/final settings, time estimates, background rendering |
| `references/troubleshooting.md` | Common errors: context, pink textures, black renders, scale, crashes |
| `references/sources.md` | Sources |
