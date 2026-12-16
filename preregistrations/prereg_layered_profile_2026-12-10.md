# Prereg: layered pressure profile (heart +, skin -, membrane 0) with r = d (10 Dec 2026)

Status: written before the run. Lineage B reading. Supersedes the uniform-P_ext reading in prereg_pressure_profile_2026-12-10.md, which stays on record as a separate result. Card rows used: k, s, heart edge, skin edge, layer signs, pressure law, area floor.

## Declared by Chris (10 Dec)
- k = hbar c / s; s = 0.8414 fm.
- Heart (r from 0 to 0.512 s): outward pressure, the law P(r) with r = d ("radial profile (r = d)"). So d is a radius here; the earlier d = L reading applies to the rim only, per his choice.
- Skin (0.512 s to 0.696 s, the 0.184 s bulge laid on the heart edge): inward (negative) pressure.
- Membrane (beyond 0.696 s): no pressure (EM field effect).
- Sign pattern +, -, 0 (his answer); skin edge 0.696 s (his answer, geometric: 0.512 + 0.184).

## My assumptions [assumed]
- The skin's pressure is uniform, -Q, constant over 0.512 to 0.696 s. His declaration gives only the sign.
- Q is fixed by the von Laue condition, the integral of r^2 p(r) from 0 to 0.696 s equals zero. Computed, not fitted.
- The heart uses the law with the area floor eps (the law diverges as 1/r^2 at the axis, so the central pressure is infinite unless a floor is used). Floors, declared earlier: eps = 0.0339 and 0.0200. Both run.

## Targets and tolerances (set before the run)
- Central pressure near 1e35 Pa (Burkert et al. 2018, order of magnitude, no uncertainty), within a factor of 2: 0.5e35 to 2e35 Pa.
- Sign change near 0.6 fm (primary, 10% band 0.54 to 0.66 fm). Secondary near 0.4 fm (2021 analysis) is post hoc and not counted as a pass. This position is 0.512 s = 0.431 fm, already compared on 10 Dec (prereg_pressure_sign_change_2026-12-10.md); it is not counted again.
- Number of sign changes: the measured profile has one.

## Predictions (written before the run)
- P1: central pressure p(0) = 1/eps in k/s^3 times the unit 6.31e34 Pa: 29.5 k/s^3 = 1.86e36 Pa for eps = 0.0339, and 50 k/s^3 = 3.15e36 Pa for eps = 0.0200. These are 19 and 32 times 1e35 Pa, outside the factor-2 band. Closed form, so not a blind prediction. Miss expected.
- P2: exactly one sign change (at 0.431 fm). Hit on count, miss on position, as already recorded.
- P3: Q (skin pressure) is reported only; no measured number for the skin is used.

## Counting
Two new comparisons (central pressure at two floors). The sign-change position is not counted again.

## Rules
Misses recorded, not retuned. The uniform skin pressure is my assumption; if Chris corrects it the test is rerun and counted again.

## Results (run 10 Dec 2026, script /home/claude/cf/lay.py)
| eps | p(0) (k/s^3) | p(0) (Pa) | ratio to 1e35 | heart integral | skin pressure Q (k/s^3) | Q (Pa) |
|---|---|---|---|---|---|---|
| 0.0339 | 29.5 | 1.86e36 | 18.6 | 0.4628 | 6.84 | 4.31e35 |
| 0.0200 | 50.0 | 3.15e36 | 31.5 | 0.5602 | 8.28 | 5.22e35 |
| 0 (no floor) | infinite | infinite | infinite | 1.0869 | 16.07 | 1.01e36 |

- P1: MISS, as predicted (closed form). Central pressure is 19 and 32 times 1e35 Pa; the factor-2 band is 0.5e35 to 2e35. Without a floor it diverges.
- P2: one sign change, at 0.431 fm. Hit on count; position miss already recorded (primary 0.6 fm, 28% below). The skin region ends at 0.586 fm, but that is where the negative region ends, not a sign change; not counted as a match.
- P3: Q = 6.8 to 8.3 k/s^3 (4.3e35 to 5.2e35 Pa), reported only.

## Reading [labelled]
- [computed] The layered picture fixes the sign pattern (one change, as measured) but makes the core far too high. The law diverges toward the axis, so the central pressure is set by the floor, not by anything the geometry gives.
- [computed] The binding pressure Q (4e35 to 5e35 Pa) is larger than the heart's pressure at its own edge (about 4e35 Pa) and several times the measured peak; it jumps from +6.3 to -6.8 k/s^3 across the heart edge. The measured profile is smooth.
- [computed] The earlier pass at d = 1 (1.68e35 Pa) and this miss use different readings of d (state vs radius). They cannot both be counted as evidence for one model. The card now has to say which reading is in force; Chris chose radius (r = d) on 10 Dec.
- [assumed] Uniform skin pressure is mine; a skin pressure shaped like the law would change Q and the jump.
- Counts: 2 new comparisons (central pressure at two floors), both miss.
