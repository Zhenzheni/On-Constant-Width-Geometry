# Prereg: skin pressure on the lumpy heart (10 Dec 2026)

Status: written before the run. Lineage B reading. Supersedes the uniform-skin assumption in prereg_layered_profile_2026-12-10.md. Card rows used: k, s, heart, skin edge (0.184 s bulge), layer signs, r from the helix axis, pressure law, floor.

## Declared by Chris (10 Dec)
- Heart pressure: the law P(r) outward, r = distance from the helix axis (r = d).
- Skin: inward pressure, thickness the 0.184 s bulge laid on the heart; membrane: no pressure.
- Skin pressure "will change with the lumpy heart" and is "stronger at lobe tips" (chosen from four options).

## Geometry used (measured, not declared)
- Heart = the core shell of the single-bundle mesh in full_structure_volumetric.html (volume 0.4206 s^3 on a 0.02 s grid, matching the 0.42 measured on 9 Dec). The mesh is closed; occupancy found by ray parity.
- Skin = all points outside the heart within 0.184 s of the heart surface (Euclidean distance), i.e. the heart surface offset along its normal.

## My assumptions [assumed]
- Skin pressure at a skin point = -c times the positive part of the mean curvature of the heart surface at the nearest surface point: stronger where the surface is convex (lobe tips), zero where concave (troughs). Clipping at zero is my choice. Mean curvature is taken from a smoothed signed-distance field (smoothing width 0.04 s).
- c is fixed by the von Laue condition: integral of p over heart plus skin = 0. Computed, not fitted.
- Heart pressure uses the area floor eps = 0.0339 and eps = 0.0200, both declared earlier.

## Quantities
Angle-and-height-averaged profile p(r) in bins of 0.02 s from the axis; its first sign change r0; the skin outer edge; the ratio of skin pressure at lobe tips (top 10% of curvature) to its mean.

## Targets and tolerances (fixed before the run)
- Sign change near 0.6 fm (primary): band 0.54 to 0.66 fm, that is 0.642 to 0.784 s. Secondary near 0.4 fm (2021 analysis), band 0.36 to 0.44 fm, post hoc, not counted as a pass.
- Central pressure is the closed form 1/eps already compared (miss, 19 and 32 times); not recounted.

## Predictions (written before the run)
- P1: r0 lies between 0.38 and 0.55 s (0.32 to 0.46 fm): the heart edge swings between about 0.38 and 0.51 s, and the skin cannot outweigh the heart before the heart ends. Outside the primary band; miss expected.
- P2: the skin outer edge from the axis reaches about 0.7 s at the lobe tips (0.512 + 0.184) and less in the troughs.
- P3: skin pressure at lobe tips is at least 3 times its mean over the skin.

## Counting
Two new comparisons (r0 at two floors).

## Rules
Misses recorded, not retuned. The curvature rule and its clipping are mine; if Chris corrects either, the test is rerun and counted again.

## Results (run 10 Dec 2026; scripts /home/claude/vox.py and /home/claude/lump.py)
Heart volume 0.4206 s^3, skin volume 1.813 s^3, heart maximum radius from the axis 0.504 s, skin maximum radius 0.676 s.

| eps | c (skin pressure scale) | r0 (s) | r0 (fm) | skin pressure at lobe tips | skin mean |
|---|---|---|---|---|---|
| 0.0339 | 0.642 | 0.330 | 0.277 | 7.08 k/s^3 (4.5e35 Pa) | 3.97 k/s^3 |
| 0.0200 | 0.879 | 0.324 | 0.272 | 9.68 k/s^3 (6.1e35 Pa) | 5.44 k/s^3 |

Angle-and-height-averaged profile (eps = 0.0339, k/s^3): +8.1 at 0.01 s, +3.0 at 0.25 s, about 0 at 0.33 s, -4.3 at 0.45 s, -7.7 at 0.65 s. The profile is continuous through the sign change; the jump of the spherical model is gone.

- P1: MISS. I predicted r0 between 0.38 and 0.55 s; it came out at 0.33 and 0.32 s, below my range. Against the primary target (0.54 to 0.66 fm) it is 0.27 fm, 54% below 0.6 fm. It is also below the secondary band (0.36 to 0.44 fm).
- P2: HOLD, roughly. Skin outer edge 0.676 s against my "about 0.7 s".
- P3: MISS. Lobe-tip skin pressure is 1.78 times the mean (predicted at least 3).
- Von Laue residual 2e-16 and 3e-15: closed by construction, a code check.

## Reading [labelled]
- [computed] The lumpy heart makes the profile smooth and the sign change comes from averaging. That removes the artificial jump and gives one sign change, as measured. It also moves the sign change inward, to about 0.27 fm, farther from the target than the heart edge alone (0.43 fm).
- [computed] Why it moves inward: at a given distance from the axis, the voxels include thin parts of the heart (its smallest distance from the axis is 0.034 s) and skin close to the axis, so the skin starts to outweigh the heart well inside the lobe tip.
- [assumed] r0 depends on my choice to average over height and angle in cylindrical bins; the measured profile is a spherical average from the centre. A different averaging would give a different r0.
- [assumed] The tip/mean ratio of only 1.78 depends on clipping the curvature at zero and on the smoothing width; I did not vary either.
- Counts: 2 new comparisons on the zero-crossing target, both miss. With the earlier lobe-tip and layered comparisons, 5 on this target, none a pass.
