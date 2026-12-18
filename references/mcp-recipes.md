# bpy recipes for connector work

## Load and call a script from the connector
```python
ns = {"__name__": "skill_script"}            # not "__main__", so main() does not run
exec(open(r"PATH/TO/scene_inventory.py").read(), ns)
result = ns["inventory"]()                     # call the function you need
print(result)                                  # the connector returns stdout
```

## Return compact JSON from every step
```python
import json
print(json.dumps({"changed": ["Cube.001 bevel"], "tris": 1284}, indent=1))
```

## Data API instead of operators
| Instead of | Use |
|---|---|
| `bpy.ops.mesh.primitive_cube_add()` | `bmesh.ops.create_cube` into a new mesh, link a new object |
| `bpy.ops.object.modifier_add(type="BEVEL")` | `obj.modifiers.new("Bevel", "BEVEL")` |
| `bpy.ops.object.select_all()` + delete | `bpy.data.objects.remove(obj)` — only with approval |
| `bpy.ops.material.new()` | `bpy.data.materials.new(name)` |

## When an operator is unavoidable
```python
win = bpy.context.window_manager.windows[0]
area = next(a for a in win.screen.areas if a.type == "VIEW_3D")
with bpy.context.temp_override(window=win, area=area, active_object=obj, selected_objects=[obj]):
    res = bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
assert "FINISHED" in res
```
In background mode there is no VIEW_3D area: use data-API equivalents (e.g. apply scale by
`obj.data.transform(Matrix.Diagonal(...))` then reset `obj.scale`).

## Evaluated (modifier-applied) triangle count
```python
dg = bpy.context.evaluated_depsgraph_get()
ev = obj.evaluated_get(dg); me = ev.to_mesh()
tris = sum(len(p.vertices) - 2 for p in me.polygons); ev.to_mesh_clear()
```

## Keyframes without operators
```python
obj.location = (0, 0, 0); obj.keyframe_insert("location", frame=1)
for fc in obj.animation_data.action.fcurves: ...      # pre-4.4 layout
```
Blender 4.4+ uses layered/slotted actions: get F-curves with
`action.layers[0].strips[0].channelbag(slot).fcurves` — write version-safe helpers (see
`blender-versions.md`).

## Safety checklist before sending code
- Saved a version? Inspected? Single logical change?
- No `read_factory_settings`, `orphans_purge`, file deletes, or `bpy.data.*.remove` without approval.
- Long loops print progress; heavy work goes to background mode.
- Prints a JSON summary.
