# Pre-registration: GP robustness of the corner effect, and a vortex-dipole gate (written before running)
12 Nov 2026. Follows claude/prereg_gp_obstacle_2026-11-12.md (same model and detector). New document; nothing existing changed. Labels: derived, computed, assumed, null, open.

## Part 1: does the corner effect survive?
- R1 [assumed, robustness]: on a grid twice as fine (dx = 0.125, same edge width 0.35) the ordering v_c(A) < v_c(disc) holds on the scan 0.35, 0.40, 0.45, 0.50, and each threshold moves by at most 0.05 from the dx = 0.25 values (A 0.40, disc 0.45).
- R2 [derived from the corner exponent, assumed criterion]: rounding the edges (width 0.8, dx = 0.25, scan 0.35 to 0.55 in steps of 0.05) does not widen the gap: v_c(disc) - v_c(A) <= 0.05, and it is 0 if the corner contribution is washed out.
- Two judged comparisons. Resolution: one scan step (0.05). Equal thresholds count as "not resolved".

## Part 2: dipole gate (stand-in for transit through the three-fold opening)
- Two fixed cores of equal area, centres at (0, +/-(e + g/2)), e the distance from the centroid to the surface facing the gap, g the gap. Shapes: disc (e = 3), Reuleaux with a vertex facing the gap (e = 3.657), Reuleaux with an arc facing the gap (e = 2.677). Gaps g = 2, 3, 4, 5, 6, 8.
- A vortex dipole (+ at y = +2, - at y = -2, both at x = -18, circulation so that it moves toward +x, profile rho = r^2/(r^2+2), no relaxation) is released and followed to t = 120 (dt = 0.02). Imprint profile is approximate and radiates some sound; that is a modelling choice [assumed].
- G0 [control]: with no cores the dipole survives to t = 120 as a + and - vortex pair at x > 6. Failure: the detector or the imprint is not usable and Part 2 is dropped.
- G1 [assumed]: transmission is monotone in gap: if a shape transmits at gap g it also transmits at every wider gap tested. One judged comparison per shape (3).
- Exploratory, not judged: the smallest transmitting gap of each shape; whether sharp corners nucleate extra vortices when the dipole passes.
- Transmitted = at the end both a + and a - vortex outside the obstacles at x > 6.

## Amendment 1 (12 Nov, after the first Part 2 run, before any gate result is read)
- The first Part 2 run FAILED the G0 control: the free run (no cores) and all 18 gate runs returned about 5,000 vortex plaquettes, concentrated on the box edge x = -31.9. Cause: the imprinted dipole phase is not periodic (it differs by about 0.3 rad across the periodic edge, a phase step of 1.2 per cell, more than the sound speed allows), which shatters the edge. The 18 "transmitted = True" results are meaningless (the detector fired on noise) and are discarded.
- Fix [assumed]: imprint the dipole together with its periodic images (3 x 3 copies of the pair, spacing 64). G0 is tightened to: the free run ends with the + and - vortex at x > 6 and a total of at most 6 vortex plaquettes in the whole box. The gap scan is re-run only if G0 passes with this fix. G1 and the exploratory items are unchanged.

## Amendment 2 (12 Nov, still before any gate result is read)
- The periodic-image imprint plus a seam phase ramp (done as above) did not cure the failure. Diagnostic (free dipole, no cores): max flow speed 1.5 at t = 20 and 16 at t = 30 with density up to 2.7: a numerical blow-up. Cause: time step dt = 0.02 is unstable for this field; dt = 0.01 (the setting used in claude/prereg_gp_obstacle_2026-11-12.md) is stable. The free-dipole control with dt = 0.01, the images, the seam ramp and a 400-step phase-pinned imaginary-time relaxation of the density: G0 PASS, exactly 2 vortex plaquettes at t = 120, a + and a - at x = 18.4, y = +/-1.6 (spacing 3.2, a 20% contraction of the 4.0 imprint, inside the 25% I allowed).
- The relaxation step relaxes the density around the cores before release, which the first run lacked. dt = 0.01, T = 120 for the gap scan. Everything else is unchanged.

## Amendment 3 (12 Nov): R1 first attempt invalid
- The dx = 0.125 run used dt = 0.01. At that grid the largest wavenumber is 25, so k^2 dt / 2 reaches 3.1, about pi: the split-step scheme resonates. Result: 27,000 to 28,000 "vortex plaquettes" at t about 25 for every shape and speed (numerical blow-up). Those 8 runs are discarded; R1 is not judged from them.
- Repeat, reduced to save time: dx = 0.125, dt = 0.0025 (k^2 dt / 2 = 0.78), speeds 0.40 and 0.45 only (the bracket), disc and Reuleaux A. R1 is judged on the ordering at these two speeds: disc silent at 0.40 and emitting at 0.45 with A emitting at 0.40 reproduces the dx = 0.25 result.
- Gate scan extension: gaps 12, 16, 24 added (all gaps 2 to 8 gave no transmission, see results).

## Results (scripts scratchpad/gp: gpc.py, gate.py, gate_ext.py, gate_mid.py; the first gate run, the 8-run dx = 0.125 / dt = 0.01 batch and the dt = 0.02 attempts are discarded per amendments 1 to 3)

### Part 1: does the corner effect survive?
- R1 [computed] PASS, dx = 0.125, dt = 0.0025, edge width 0.35: v = 0.40: A emits (t = 36.0, 1 vortex), disc silent; v = 0.45: A emits (t = 27.0), disc emits (t = 33.5). Same brackets and nearly the same times as dx = 0.25 (A 35.0 and disc 33.5). Only the two bracket speeds were run, as declared in amendment 3.
- R2 [computed] PASS, edge width 0.8 (dx = 0.25): disc v_c 0.40 (t = 41.5), A v_c 0.40 (t = 36.5), no emission at 0.35 for either. The gap v_c(disc) - v_c(A) is 0, within the declared <= 0.05. The disc threshold fell from 0.45 to 0.40 with the rounder edge; A stayed at 0.40. Time gap at 0.45: A 28.0 vs disc 29.5 (was 27.0 vs 33.5 at width 0.35), so the corner advantage shrinks as the edge is rounded, as the corner-exponent argument says [derived, assumed criterion].

### Part 2: dipole gate
- G0 [computed] PASS: the free dipole ends with exactly two vortices at x = 18.4, y = +/-1.6 (spacing 3.2).
- Gap scan (t = 120, dt = 0.01): transmitted = a + and a - vortex outside the cores at x > 6.
| gap g | disc (e=3) | Reuleaux, vertex facing (e=3.66) | Reuleaux, arc facing (e=2.68) |
|---|---|---|---|
| 2, 3, 4, 5, 6, 8 | no | no | no |
| 9 | no | YES | no |
| 10, 11, 12, 16, 24 | yes | yes | yes |
- G1 [computed] PASS (3 of 3): every shape is monotone in the gap (no through-pass at a narrow gap followed by a failure at a wider one).
- Smallest transmitting gap (exploratory, resolution 1): disc 10, arc-facing 10, vertex-facing 9. Dipole width is 3.2 after contraction (4.0 imprinted), so transit needs a gap of roughly three times the dipole width. At g = 10 the arc-facing gate lets the dipole through more slowly (it is at x = 7.1 at t = 115, against 10.6 for the disc and 14.1 for the vertex-facing gate).
- Mechanism seen in the non-transmitting runs [computed, diagnostic runs at g = 8 and 9]: the two vortices drift apart toward the opposite walls as they approach the cores (to y = +/-2.9 at g = 8, to +/-3.4 to 3.9 at g = 9), reach them and disappear (lost between t = 60 and 75). The walls absorb vortices, consistent with the image-vortex attraction of a wall [analogical, standard result].

## Reading
- [computed] The corner effect on vortex nucleation survives a finer grid and shrinks as the edges are rounded, as the corner argument says.
- [computed] The geometry changes how the superfluid reacts: a dipole needs a gap of about three dipole widths to get through, and a gate made of corners (vertex-facing) opens one resolution step earlier than a disc gate of the same area. The arc-facing gate behaves like the disc but slows the dipole.
- [open] The corner-facing advantage is one step (1.0) at one dipole size. Its likely reason (the vertices recede from the gap faster than a disc's sides, so the average opening is wider for the same narrowest gap) is geometry and is not tested here. Also open: other dipole widths, 3D (vortex rings, reconnection), mean-field only (no quantum fluctuation, so no true tunneling), the imprint profile is approximate, no check on the box size, and "transit" through the real three-fold opening is not what is modelled (two parallel cores stand in for it).
