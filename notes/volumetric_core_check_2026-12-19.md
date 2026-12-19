# Checking the lobe-tip radius against the volumetric sim (19 December 2026)

Source: `sims/full_structure_volumetric.html` (uploaded by Chris on 19 December 2026). It stores 16 helix vertices (unit balls, radius R = 0.5196 s from the axis) and three marching-cubes meshes (core, mid, skin). Script: `sims/volumetric_core_check.py`.

## What the file contains

| Shell | Largest distance from the axis (mesh) | Overlap depth at the mesh vertices |
|---|---|---|
| core | 0.5119 | 5 or 6 (a few at 4 and 7) |
| mid | 0.9846 | 3 or 4 |
| skin | 1.3683 | 1 or 2 |

The page text says the core is "points where 4 or more bodies overlap". On the same 16 balls the region of depth 4 or more reaches 0.998 s from the axis, so it is not the small three-lobed core drawn. The drawn surface sits at depth 5 to 6.

## The 0.512 lobe tip

Region of overlap depth at least k on the same 16 balls, fine grid (0.012 s): k = 5 reaches 0.5182, k = 6 reaches 0.5148, k = 7 reaches 0.5066. The mesh grid is coarser (spacing 0.024 to 0.034 s) and a marching-cubes surface rounds off the tips, which gives 0.5119. Refining the tip of the depth-5 to 7 region on an infinite chain (`sims/helix_core_tip.py`) gives exactly 0.5196 s = 3 sqrt(3)/10 s, the helix radius: the lobe tips sit at the helix vertices.

So the measured 0.512 is most simply read as 0.5196 s seen through the sim's grid. The single-parent edge-arc radius sqrt(3)/2 - sqrt(2)/4 = 0.5125 s is 1.4% away and nothing here needs it; I would treat the closeness as a coincidence unless something else links them.

## What would change if the tip is 0.5196 s

- Heart edge (mass extent, pressure sign change): 0.5196 s = 0.437 fm at s = 0.8414 fm, against 0.512 s = 0.431 fm.
- Skin edge declared as heart edge plus the 0.1835 s bulge: 0.703 s, against 0.696 s.
- Earlier preregistrations used 0.512 s. Their outcomes do not change in kind; the numbers move by about 1.5%.

Whether to switch is Chris's decision. Nothing has been re-run.
