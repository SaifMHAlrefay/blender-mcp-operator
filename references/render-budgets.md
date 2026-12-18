# Render and simulation budgets

## Presets

| Preset | Resolution | Cycles | EEVEE | Use |
|---|---|---|---|---|
| Look-dev | 50% | 32–64 samples, noise threshold 0.05–0.1, denoise | 16 samples | Composition, light balance |
| Preview | 50–75% | 64–128 samples, threshold 0.03–0.05, denoise | 32–64 | Client preview, animatic |
| Final still | 100% (+ crop to safe) | adaptive, threshold ~0.01, 512–4096 max, clamp indirect ~10 | 64–128 | Delivery |
| Final animation | 100% | threshold 0.01–0.02, denoise (temporal-stable settings), persistent data on | 64 | Delivery |

## Time estimate
`total ≈ seconds_per_frame × frames × (1 + overhead)`; overhead 5–15% for writing and scene
updates. Render **one representative frame** (the heaviest shot) at final settings first.

Rules of thumb on a consumer GPU:
- A 10-second Reel at 30 fps is 300 frames: at 20 s/frame that is ~1h40 — ask first.
- Halving resolution ≈ quarters pixel work; halving samples ≈ halves time (noise rises).
- Motion blur, volumes, caustics, SSS and many lights are the usual slowdowns — check the Render
  Time pass (5.0+).

## Background mode
```
blender -b scene_v012.blend -E CYCLES -o //renders/shot010_#### -s 1 -e 300 -a
```
Render image sequences (PNG/EXR), never straight to video — a crash keeps finished frames. Encode
afterwards (FFmpeg or Blender's VSE).

## Simulations
Bake to disk before rendering; preview at low resolution; domain cost scales roughly with the cube of
resolution, so doubling resolution can cost ~8× time and memory.
