# Blender MCP Operator

**Safe, efficient protocol for driving Blender with code — inspect, version, change one thing, verify — plus the router for a family of 3D design and animation skills.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(3D pipeline). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Scripts tested against Blender 5.2 LTS. Version notes are dated December 2026.

## What's inside

```
blender-mcp-operator/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/blender-versions.md` | Blender and engine versions (checked December 2026 — re-verify each release) |
| `references/mcp-recipes.md` | bpy recipes for connector work |
| `references/render-budgets.md` | Render and simulation budgets |
| `references/sources.md` | Sources |
| `references/troubleshooting.md` | Troubleshooting |

| Script | What it does |
|---|---|
| `scripts/ortho_views.py` | Quick check renders from front, side, top and the scene camera (when no viewport screenshot). |
| `scripts/render_budget.py` | Apply preview/final render presets (and restore them), plus render-time estimates. |
| `scripts/safe_save.py` | Incremental versioned save: scene.blend -> scene_v001.blend, scene_v007.blend -> scene_v008.blend. |
| `scripts/scene_inventory.py` | Scene inventory: a JSON snapshot of a Blender scene to read before editing anything. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/blender-mcp-operator ~/.claude/skills/blender-mcp-operator
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/blender-mcp-operator .claude/skills/blender-mcp-operator
```

**Claude.ai / Claude desktop app**: download [`dist/blender-mcp-operator.skill`](dist/blender-mcp-operator.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Inspect this .blend before you change anything.

> Set up preview render settings and estimate the render time.

> Render quick front/side/top checks of my model.

> Which 3D skill should handle a car commercial?

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
