# Pre-registration: 3D hard-body Monte Carlo of Reuleaux tetrahedra against equal-volume spheres (written before the judged runs)
18 Nov 2026. New document; no existing project document changed. Labels: derived, computed, cited, assumed, analogical, null, open. Stage 1 in 3D of the many-parents programme (claude/state_of_play_2026-11-11.md, "Next 1"), started from Chris's Apollonian-gasket suggestion, option 1 (pack the bodies themselves). Follows claude/prereg_hard_body_mc_2026-11-16.md (2D).

## Corrections found while building this (computed)
1. The Reuleaux tetrahedron (intersection of four balls of radius s on the vertices of a regular tetrahedron of edge s) is NOT of constant width. Measured over 2,000,000 random directions with an exact support function: width minimum 1.0000 s (vertex to opposite face), maximum 1.0249 s (between the mid-points of opposite edges), mean 1.0066 s. Constant-width bodies in 3D are the Meissner bodies. The page parent_and_lift.png and my earlier replies called this body constant width: wrong. Consequence for the earlier size sweeps (prereg_size_mach): the 'equal width' sphere used R = s/2, which matches the minimum width and is 1.2 percent below the maximum; the sphere onset hardly depended on size there, so I expect no change to those conclusions but have not re-run it [open].
2. The naive 3D Apollonian recursion (reflect through each tangent quadruple, k' = sum k - k, k'c' = sum kc - kc) is correct for the first generation (inner gap sphere radius 0.2247 r, outer enclosing sphere 2.2247 r, both tangent to the four, residual 0 to 6 digits) but produces overlapping spheres from generation 2 (4 overlapping pairs at generation 2, 36 at 3, 310 at 4). In 3D the interstices are not bounded by four spheres only, so a clean gasket needs largest-empty-sphere filling by computer. Not used here [computed].

## Body, tests, method [computed, tested]
Body: four balls of radius 1 on a regular tetrahedron of edge 1; volume V = (3 sqrt2 - 49 pi + 162 arctan sqrt2) / 12 = 0.42216 (formula cited from memory, matches the support-function sampling checks). Equal-volume sphere radius 0.46537. Overlap by GJK with an exact support function (vertices, spherical faces, edge arcs). Checks run before the judged runs: support function never below dense sampling (0 of 2000 failures); GJK against random-point overlap tests on 4000 random tetrahedron pairs: no overlap missed by GJK, 56 thin overlaps found only by GJK (sampling too coarse), as expected; sphere-sphere errors 0 of 5000.
NPT Monte Carlo, N = 108 (FCC 3x3x3 start at nearest-neighbour distance 1.3, random orientations), cubic periodic box, single-particle translation and rotation, isotropic log-volume moves, hard rejection. Reduced pressure P* = beta P v, v = particle volume (same for both shapes). Ladder P* = 0.1, 0.2, 0.4, 0.8, 1, 2, 4, 8, 16, 32, 64, 128, ascending, 15000 equilibration plus 15000 measuring sweeps per stage, two seeds per shape.

## What was computed before declaring (disclosed)
Second virial coefficient by direct integration (4,000,000 random relative placements and orientations, GJK): excluded volume 3.838 +/- 0.002, B2 = 1.919 +/- 0.001, B2/V = 4.546 against exactly 4 for a sphere. My first (derived) estimate for a constant-width body, B2 = 2V + pi/3 = 1.8915, does not apply because the body is not constant width; the numeric value replaces it. I saw this number before writing P2, so P2 is a consistency check between two independent calculations, not a blind prediction.

## Predictions
- P1 [control, cited]: sphere at P* = 2: eta within 3 percent of the Carnahan-Starling solution of P* = eta Z, Z = (1 + eta + eta^2 - eta^3)/(1 - eta)^3.
- P2 [computed reference, not blind]: the intercept of (Z - 1)/eta against eta, fitted over P* in {0.1, 0.2, 0.4, 0.8}, is within 0.30 of 4.000 for the sphere and within 0.30 of 4.546 for the tetrahedron, in each seed; and the tetrahedron intercept exceeds the sphere's by more than 0.2 in both seeds.
- P3 [assumed, from the larger B2]: eta(tetrahedron) < eta(sphere) at P* = 1, 2 and 4, averaged over seeds (all three).
- P4 [analogical, from the 2D result where triangles ended denser than discs above P* about 32]: eta(tetrahedron) > eta(sphere) at P* = 128, averaged over seeds.
- P5 [open, no prediction]: report eta against P*, the crystal or fluid character from the bond-orientational order q6 (computed offline from the saved configurations), and the highest density reached.

## Counting and rules
Judged: P1, P2 (two seeds, both shapes, plus the difference: counted once), P3, P4 = 4 comparisons. A miss is a null, not retuned. Caveats stated in advance: N = 108 and a cubic box that favours FCC packings and may frustrate others, equilibration of dense stages, 15000 sweeps may not reach equilibrium for the tetrahedron at high pressure, pressure ladder run upward only (hysteresis not tested). Any threshold change after seeing results is a post-hoc amendment. Not tested: Meissner bodies, dynamics, vortices, gap-filling (largest empty sphere) of the resulting crystals, the 2D-to-3D link beyond the analogy in P4.

---
# RESULTS (appended 18 Nov 2026; thresholds unchanged). Code: scratchpad rt3/hb3.c, gjk.h; two seeds per shape, 15000 + 15000 sweeps per pressure.

## Equation of state [computed]
| P* | eta sphere (s1, s2) | eta tetrahedron (s1, s2) |
|---|---|---|
| 0.1 | 0.0739, 0.0731 | 0.0718, 0.0718 |
| 0.4 | 0.1855, 0.1820 | 0.1716, 0.1742 |
| 1 | 0.2804, 0.2800 | 0.2622, 0.2681 |
| 2 | 0.3688, 0.3629 | 0.3403, 0.3382 |
| 4 | 0.4455, 0.4394 | 0.4247, 0.4202 |
| 8 | 0.5267, 0.5289 | 0.5005, 0.5079 |
| 16 | 0.5857, 0.5959 | 0.5812, 0.5811 |
| 32 | 0.6147, 0.6256 | 0.6461, 0.6445 |
| 64 | 0.6307, 0.6428 | 0.6800, 0.6771 |
| 128 | 0.6394, 0.6516 | 0.6993, 0.6977 |
Bond-orientational order q6 (neighbours within 1.4 sphere diameters, computed offline from the saved final configurations): spheres 0.38 to 0.44, tetrahedra 0.34 to 0.39 at every P* from 4 to 128. Ideal FCC is 0.575 and a liquid or glass sits near 0.3 to 0.4 [cited, recalled]. So neither shape crystallised: both ladders ran on the fluid and then jammed amorphous branch.

## Judged comparisons
- P1 PASS [computed]: sphere at P* = 2 gives eta 0.3688 and 0.3629; Carnahan-Starling gives 0.3611 (+2.1 and +0.5 percent).
- P2 FAIL [null]: linear-fit intercepts of (Z - 1)/eta over P* 0.1 to 0.8: sphere 3.089 and 3.466 (target 4.000 +/- 0.30), tetrahedron 3.382 and 3.550 (target 4.546 +/- 0.30); difference 0.293 and 0.084 (required more than 0.2 in both). The data themselves follow the virial series (for the sphere (Z - 1)/eta is 4.78 at eta 0.074, 5.45 at 0.12, as 4 + 10 eta predicts); the linear extrapolation over eta up to 0.25 underestimates the intercept because (Z - 1)/eta is convex.
- P3 PASS [computed]: eta(tetrahedron) < eta(sphere) at P* = 1 (0.2652 vs 0.2802), 2 (0.3393 vs 0.3659) and 4 (0.4225 vs 0.4425), seed means.
- P4 PASS ON THE LETTER ONLY [computed]: eta(tetrahedron) 0.6985 > eta(sphere) 0.6455 at P* = 128. Both are amorphous (q6 above), and the sphere value is the jammed-glass density (about 0.64, the random close packing value [cited, recalled]), not the FCC crystal value of about 0.72. So the comparison is between jammed amorphous states reached by fast compression, not equilibrium packings. The 2D analogy (crystal denser than discs) is NOT tested by this: no crystal formed.

## Post hoc, labelled
- D1 [post hoc, computed]: quadratic fits of (Z - 1)/eta over eta give intercepts that scatter too much to separate 4.00 from 4.55: sphere 3.49 to 5.83, tetrahedron 4.31 to 4.93, depending on the points used. The low-density test does not resolve the second virial coefficient at N = 108 and these run lengths. The independent GJK integration (B2/V = 4.546 against 4) stands as the reference value and the lower density of the tetrahedron fluid up to P* = 16 is consistent with it in sign.
- D2 [post hoc, computed]: the tetrahedron fluid is 5 to 7 percent less dense than the sphere fluid at P* = 1 to 8 (largest relative gap at P* = 2: 0.339 against 0.366), crosses the sphere's density between P* = 16 and 32, and ends 8 percent denser at P* = 128.

## Score and reading
4 judged: pass P1, P3; pass on the letter P4 (not counted as support); fail P2.
- Settled [computed, N = 108, two seeds, cubic box]: in the fluid the Reuleaux tetrahedron is less dense than the equal-volume sphere at equal pressure, as its larger excluded volume (B2/V 4.55 against 4) says. On fast compression it jams at a higher density than spheres do (0.70 against 0.65).
- Not settled: whether either shape crystallises, and at what density, at equilibrium (needs longer runs, seeded crystals, or free-energy methods; the q6 values show neither crystallised in 15000 sweeps); whether the 2D finding (crystal denser than discs) carries to 3D; the densest packing of the tetrahedron; hysteresis.
- Not tested: Meissner bodies, dynamics, vortices, and the largest-empty-sphere gap filling that an Apollonian-style description needs.
