# Pre-registration: stage 1, hard-body Monte Carlo of many parents in 2D (written before the judged runs)
16 Nov 2026. New document; no existing project document changed. Labels: derived, computed, cited, assumed, null, open. Follows claude/state_of_play_2026-11-11.md, "Next (proposed) 1": many parents as a fluid, stage 1 = hard-body Monte Carlo of the core shape, equilibrium only, no free parameters, compared with the equal-volume (here equal-area) sphere. The raft is a 2D object (bubble raft), so this stage is 2D: the Reuleaux triangle against the equal-area disc. 3D (Reuleaux tetrahedron against sphere) is not done here.

## What is, and is not, tested
No dynamics, no vortices, no membrane shells, no charges: pure excluded volume. So this says what the shape's hard core alone does to a 2D raft. Equilibrium Monte Carlo has no dynamics and cannot test the vortex or flow picture [stated in state_of_play]. Whether the Reuleaux triangle is the right 2D stand-in for a parent core is a role decision not made here [open].

## Method [assumed]
NPT Monte Carlo (single-particle translation and rotation, isotropic log-area moves, hard overlap rejection), N = 96 particles in a periodic rectangular box of 12 by 8 hexagonal-lattice sites (fixed aspect), started from a dilute hexagonal arrangement (area fraction 0.30) and compressed through an ascending ladder of reduced pressures P* = beta P a, where a is the particle area (same for both shapes: Reuleaux triangle of width 1 has a = (pi - sqrt3)/2 = 0.70477, disc radius sqrt(a/pi)). Reuleaux triangle overlap by separating-axis test on an inscribed 24-gon (8 points per arc; area error about 0.15 percent [computed estimate, not checked]). Disc overlap exact. Order parameters, averaged over the measuring half of each stage: area fraction eta; hexatic bond order psi6 with neighbours inside 1.35 disc diameters; shape-orientation order psi3 = |mean exp(3 i theta)| for the triangle. Two seeds per shape. Each pressure: 50000 sweeps equilibration then 50000 sweeps measuring, ladder P* = 0.05, 0.1, 0.15, 0.2, 0.3, 0.5, 1, 2, 4, 8, 16, 32, 64.

## Disclosure of what I had seen before declaring
I tested the code on quick runs: discs (P* 0.3, 1, 4, 6, 8, 16; psi6 rises from 0.1 to 0.92 between P* 8 and 16, eta 0.69 at P* 8 and 0.787 at P* 16) and ONE short Reuleaux run at P* = 4 (eta 0.498 against the disc's 0.60). The excluded-area derivation below was written down before I saw the Reuleaux number, but the direction in P3 was not blind. The disc controls matched the low-density series.

## Predictions
- P1 [control, cited series, B2 = 2 exact, B3 and B4 recalled: Z = 1 + 2 eta + 3.128 eta^2 + 4.256 eta^3 + 5.34 eta^4]: disc at P* = 0.3: eta within 3 percent of the solution of P* = eta Z(eta) (series coefficients are my recollection of the literature, cited unchecked).
- P2 [derived]: for identical convex hard bodies in 2D the second virial coefficient is B2 = A + P_perim^2 / (4 pi) (Hadwiger-Isihara form, cited from memory). A disc gives 2A. A Reuleaux triangle of width w has perimeter pi w (Barbier) and area 0.70477 w^2, giving B2/A = 1 + pi^2 / (4 pi 0.70477 ) ... = 1 + pi / (4 x 0.70477) = 2.1144. Fit (Z - 1)/eta against eta over P* in {0.05 ... 0.3}; the intercept at eta = 0 should be:
  - P2a: disc within 0.12 of 2.000;
  - P2b: Reuleaux within 0.12 of 2.114;
  - P2c: Reuleaux intercept exceeds the disc intercept by more than 0.04, in both seeds.
- P3 [assumed, from P2: larger excluded area at equal pressure means lower density]: eta(Reuleaux) < eta(disc) at every P* in {1, 2, 4, 8}, averaged over seeds. All four must hold.
- P4 [assumed]: spontaneous alignment of the triangles: psi3 > 0.5 at P* = 16 and psi3 < 0.2 at P* = 1.
- P5 [open, no prediction]: report eta against P* up to 64 for both shapes, and the highest eta reached (the disc limit is 0.9069; the Reuleaux triangle's best known lattice density is not asserted here).

## Counting and rules
Judged: P1, P2a, P2b, P2c, P3, P4 = 6 comparisons (P3 counts once with four conditions). A miss is a null, not retuned. Finite size (N = 96), the fixed box aspect (which favours a hexagonal crystal and may frustrate other packings of the triangles), and equilibration of dense stages are caveats and will be reported, not corrected after the fact. Any threshold change after results is a post-hoc amendment.

---
# RESULTS (appended 16 Nov 2026; thresholds unchanged). Code: scratchpad mc/hb.c (C, NPT, 96 particles, two seeds, 50000 + 50000 sweeps per pressure); picture raft_mc.png.

## Equation of state [computed]
| P* | eta disc (seeds 1, 2) | eta Reuleaux (seeds 1, 2) | psi6 disc | psi6 Reuleaux |
|---|---|---|---|---|
| 0.3 | 0.195, 0.195 | 0.1905, 0.1906 | 0.09 | 0.09 |
| 1 | 0.378 (mean) | 0.3717, 0.3732 | 0.10 | 0.09 |
| 2 | 0.496 (mean) | 0.4848, 0.4854 | - | 0.09 |
| 4 | 0.603 (mean) | 0.5954, 0.5985 | 0.12 | 0.10 |
| 8 | 0.7235 (mean) | 0.6902, 0.6920 | 0.43 | 0.14 |
| 16 | 0.8019, 0.7996 | 0.7767, 0.7916 | 0.91, 0.95 | 0.45, 0.79 |
| 32 | 0.8429, 0.8422 | 0.8461, 0.8578 | 0.95, 0.99 | 0.79, 0.94 |
| 64 | 0.8655, 0.8640 | 0.8785, 0.8913 | 0.96, 1.00 | 0.84, 0.97 |
(disc P* 8 value from the pilot-length-matched set, mean of two seeds; the Reuleaux triangle's psi6 at 16 differs strongly between seeds, so the transition region is not converged.)

## Judged comparisons
- P1 PASS [computed]: disc at P* = 0.3 gives eta 0.195 in both seeds; the series solution is 0.1942 (0.4 percent).
- P2a PASS [computed]: disc intercepts of (Z - 1)/eta against eta: 1.968 and 1.996 (target 2.000 +/- 0.12).
- P2b FAIL on the strict reading [null]: Reuleaux intercepts 1.989 and 2.044 against 2.114 +/- 0.12 (window 1.994 to 2.234). Seed 1 misses by 0.005, seed 2 is inside; the mean 2.017 is inside. The prereg did not say whether the window applies per seed or to the mean; I count the strict per-seed reading, flagging that it is marginal.
- P2c FAIL [null]: Reuleaux minus disc intercept is 0.021 (seed 1) and 0.048 (seed 2); required more than 0.04 in both.
- P3 PASS [computed]: Reuleaux density below disc density at every P* in {1, 2, 4, 8}: 0.3724 vs 0.3782, 0.4851 vs 0.4956, 0.597 vs 0.603, 0.691 vs 0.7235. The P* = 4 gap (1 percent) is comparable to seed scatter, so it is the weakest of the four.
- P4 FAIL [null]: psi3 = |mean exp(3 i theta)| is 0.03 to 0.09 at every pressure, including P* = 64, against the required more than 0.5 at P* = 16.

## Post hoc (labelled), after seeing the pictures
- D1 [post hoc, computed]: the picture shows the triangles in an alternating up/down hexagonal crystal. Adjacent triangles differ by 60 degrees, so exp(3 i theta) cancels (+1 against -1) and psi3 reads zero although the order is perfect. The right measure is psi6-orient = |mean exp(6 i theta)|: 0.75 and 0.77 at P* = 64, 0.67 and 0.66 at P* = 32, 0.24 and 0.48 at P* = 16, 0.01 to 0.08 at P* = 8 and below. So P4 failed as written because I chose the wrong order parameter, not because there is no orientational order; the failed result stays recorded as a null.
- D2 [post hoc, computed]: the excluded-area formula behind P2 is right: a numerical Minkowski-sum average over relative angle on the 24-gon gives B2/A = 2.1150 (formula 2.1150; with the exact perimeter pi it is 2.1144). So the intercept fits are what missed, not the derivation. Probable cause is noise in a linear extrapolation from eta 0.05 to 0.19 with 96 particles [assumed, not tested].
- D3 [post hoc, computed]: crossing of the equations of state. The Reuleaux system is less dense than the disc system up to P* = 16 and denser from P* = 32 (0.8461, 0.8578 against 0.8429, 0.8422) and at P* = 64 (0.8785, 0.8913 against 0.8655, 0.8640). The densest Reuleaux eta reached is 0.891; the disc 0.866 (the disc limit is 0.9069 and P* = 64 is not infinite pressure). Dense Reuleaux packing is therefore denser than the disc packing at the same pressure, in an up/down alternating crystal [computed, one box shape, N = 96].

## Score and reading
6 judged: pass P1, P2a, P3; fail P2b (marginal), P2c, P4. The fails say my low-density intercept test and my orientation parameter were badly designed, not that the physics is absent (D1, D2).
- Settled [computed, 2D, N = 96, two seeds, one box aspect]: at low and moderate pressure the Reuleaux triangle raft is less dense than the disc raft at the same pressure (larger excluded area, as the exact B2 says). At high pressure it crystallises with alternating up/down orientation and ends denser than discs.
- Not settled: the fluid to crystal transition pressure and its order (P* = 16 is bistable between seeds), finite-size effects, whether the box aspect biases the packing, the true densest packing density of the triangle (not asserted).
- Not tested: 3D (Reuleaux tetrahedron), any dynamics, charges, membrane shells, vortex pairs. Nothing here tests the vortex-core picture [open].
