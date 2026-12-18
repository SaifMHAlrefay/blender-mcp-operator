# Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `RuntimeError: Operator bpy.ops... poll() failed, context is incorrect` | Operator needs an area/selection | Data API, or `temp_override` with window/area/object |
| Pink/magenta textures | Missing image paths | File → External Data → Find Missing / relative paths; pack for hand-off |
| Black or blown-out render | No light/world, exposure, wrong view transform | Check world strength, exposure, AgX view, light units |
| Weird shading on flat faces | Bad normals / auto-smooth | Recalculate normals; Weighted Normal modifier; shade smooth by angle |
| Physics/DOF/lights behave oddly | Unapplied scale or wrong unit scale | Apply scale; unit scale 1.0, metres |
| Modifier result differs from expected | Modifier order | Reorder: e.g. Mirror → Bevel → Subdivision → Weighted Normal |
| Fireflies | Caustics, small bright lights | Clamp indirect ~10, larger lights, filter glossy, disable caustics |
| Render much slower than preview | Final samples/resolution, volumes, motion blur | Render Time pass; Simplify; adaptive sampling |
| Crash on render | VRAM | Texture limit in Simplify, fewer subdivisions, CPU fallback, persistent data off |
| Script works in UI, fails in background | Operators needing UI context | Data API version |
| Animation won't play in engine | Unapplied transforms, wrong armature scale, NLA not baked | Apply transforms, bake actions, export settings (`game-realtime-3d`) |
| Python error after upgrade | API change | `blender-versions.md` table |
| `matrix_world` / bounding boxes are stale after setting location or rotation in a script | The dependency graph hasn't updated | Call `bpy.context.view_layer.update()` before reading world matrices |
| `StructRNA ... has been removed` / wrong data after adding UV layers, vertex groups or shape keys | Collection reallocated; old Python references are invalid | Re-fetch items by name after adding to a collection |
| `'Action' object has no attribute 'fcurves'` | Blender 5.x layered actions | Read F-curves via `action.layers[].strips[].channelbag(slot).fcurves` |
