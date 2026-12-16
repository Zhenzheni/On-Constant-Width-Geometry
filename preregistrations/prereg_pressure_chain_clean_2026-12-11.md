# Prereg: the pressure chain rerun cleanly, one reading (11 Dec 2026)

Status: written before the run. Lineage B reading. Replaces, for the pressure chain, the separate 10 Dec runs (prereg_proton_pressure, prereg_pressure_sign_change, prereg_pressure_profile, prereg_layered_profile, prereg_lumpy_skin). Those stay on record; this is the single version I would quote. Card rows used: k, s, heart, skin edge, layer signs, r = d, pressure law, floor.

## Declared by Chris (10 Dec, all from this session)
- k = hbar c / s, s = 0.8414 fm; pressure unit k/s^3 = 6.31e34 Pa.
- Heart pressure: the law P(r) = F/A with r = d, r = distance from the helix axis, outward (positive).
- Skin: the 0.184 s bulge laid on the heart, inward (negative), "stronger at lobe tips". Membrane: no pressure.
- Other pods push inward (read here as the skin's inward push; there is no separate external pressure).
- The d = L reading is not used in this chain (it applied to the rim only, and there is no rim in it).

## Geometry (measured from the sim's own mesh, not declared)
- Heart = core shell of the single-bundle mesh in full_structure_volumetric.html. Skin = points outside the heart within 0.184 s (Euclidean) of its surface.

## Changes from the 10 Dec runs (my choices, all [assumed])
1. Averaging region: the central slab |y| < 0.4318 s (half the pitch 0.8635 s, so one full turn of the helix), not the whole column. This removes the end caps of the 3.5 s column, which the 10 Dec run mixed into the radial bins.
2. Von Laue condition applied inside the slab: the integral of p over heart plus skin voxels in the slab equals zero. It fixes the skin's overall size c.
3. Skin pressure = -c times the positive part of the mean curvature of the smoothed heart surface (smoothing 0.04 s) at the nearest surface point. Clipping at zero is my choice.
4. Radial profile p(r): angle-and-slab average in cylindrical bins of 0.02 s from the axis.
5. Heart pressure floor eps = 0.0339 and 0.0200 (both declared 10 Dec from existing lengths: the lift bulge squared and the inner-path radius squared).

## Definitions of the compared quantities
- Central pressure p_c = mean of p over voxels with r < 0.1 s in the slab.
- Sign change r0 = first sign change of p(r) in the slab, by linear interpolation.

## Targets and tolerances (fixed before the run)
- p_c within a factor of 2 of 1e35 Pa (Burkert et al. 2018, order of magnitude, no uncertainty): 0.5e35 to 2e35 Pa.
- r0 primary: near 0.6 fm, 10% band 0.54 to 0.66 fm (0.642 to 0.784 s). Secondary, post hoc, not counted as a pass: near 0.4 fm (2021 analysis), 0.36 to 0.44 fm (0.428 to 0.523 s).
- Number of sign changes: measured profile has one.

## Predictions (written before the run)
- P1: p_c lies outside the factor-2 band for both floors (about 5e35 to 1e36 Pa); floor-limited.
- P2: r0 between 0.28 and 0.45 s (0.24 to 0.38 fm): outside both bands.
- P3: exactly one sign change.

## Counting
Four comparisons (p_c and r0, two floors). The earlier 10 Dec runs are not re-added; together with them, the totals are stated in the results.

## Rules
Misses recorded, not retuned. Items 1 to 5 are my choices; if Chris corrects any, the run is repeated and counted again.

## Results (run 11 Dec 2026, script /home/claude/chain.py)
Slab heart volume 0.110 s^3, slab skin volume 0.449 s^3. Heart maximum radius inside the slab 0.459 s; skin maximum radius 0.628 s.

| eps | c | p_c (k/s^3) | p_c (Pa) | ratio to 1e35 | r0 (s) | r0 (fm) | sign changes |
|---|---|---|---|---|---|---|---|
| 0.0339 | 0.693 | 8.92 | 5.62e35 | 5.6 | 0.328 | 0.276 | 1 |
| 0.0200 | 0.952 | 14.99 | 9.45e35 | 9.5 | 0.321 | 0.271 | 1 |

Profile at eps = 0.0339 (k/s^3): +10.9 at 0.01 s, +5.6 at 0.13 s, +1.1 at 0.31 s, -2.4 at 0.37 s, -5.0 at 0.49 s, -7.8 at 0.61 s. Von Laue residual 1e-16 and 3e-16 (by construction).

- P1: HOLD. p_c is 5.6 and 9.5 times 1e35 Pa, outside the factor-2 band. This is a MISS against the target.
- P2: HOLD. r0 is 0.328 and 0.321 s, inside my predicted 0.28 to 0.45 s. This is a MISS against the target: 0.27 fm is 54% below 0.6 fm and below the 0.4 fm band as well.
- P3: HOLD. Exactly one sign change.

## Totals on these two targets, all runs this session (11 Dec)
- Zero-crossing position, 7 comparisons: lobe-tip 0.431 fm (1), uniform external pressure (2), lumpy skin whole column (2), this clean run (2). None in the primary band. (The layered run reused the lobe-tip position and was not counted.)
- Central pressure, 5 comparisons: rest state d = 1 (1, weak pass under the d = L reading, which this chain no longer uses), layered spherical (2, miss), this clean run (2, miss). The only pass was under the superseded reading.

## Reading [labelled]
- [computed] The clean version agrees with the 10 Dec lumpy-skin run: one smooth sign change at about 0.27 fm and a central pressure 6 to 10 times the quoted 1e35 Pa. Removing the end caps and applying von Laue in the slab changed the numbers by only a few percent, so the result does not depend on those choices.
- [computed] Inside the central slab the heart's maximum radius is 0.459 s (0.386 fm), not the 0.512 s used for the declared mass extent on 9 Dec. The 0.512 s is the largest value anywhere along the 3.5 s column. Not re-compared; recorded because the mass-extent row of the model card uses the larger value.
- [assumed] Central pressure is floor-limited: with the floor, p_c scales as 1/eps. The geometry does not fix it.
- Nothing in this chain has reached a target. It reproduces one sign change and the order of magnitude of the pressure unit.
