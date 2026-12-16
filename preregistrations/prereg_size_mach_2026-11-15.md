# Pre-registration: size-matched spheres, flow-based site locator and finer grid for the 3D Reuleaux tetrahedron (written before running)
15 Nov 2026. New document; no existing project document was changed. Labels: derived, computed, assumed, null, open. Follows claude/prereg_birth_rounding_2026-11-15.md (P5 untestable, P6 to P8 failed; the tetrahedron's earlier onset was not removed by rounding and the birth detector was mask-limited).

## Part A: size-matched spheres (standard grid 64^3, dx 0.5, dt 0.025, body width s = 8, w = 0.6, vmax 0.8, ramp 10, Tend 60, strict detector as before: mask V < 0.05, onset = 6 plaquettes at two consecutive checks every 10 steps)
Bodies: tetrahedron in four orientations (vertex first, edge first, face first, generic); sphere of equal volume (R = 3.72); sphere of equal width (R = s/2 = 4.0); and, per orientation, a sphere whose cross-section area equals the tetrahedron's shadow area along the direction of travel (computed on a grid at set-up).
- P9 [assumed]: the equal-width sphere has an onset earlier than the equal-volume sphere by more than 1.0 time unit.
- P10 [assumed]: the tetrahedron in vertex-first and generic orientation both have onset earlier than the equal-width sphere by more than 1.0.
- P11 [assumed]: the tetrahedron's onset is earlier than its area-matched sphere's by more than 1.0 in at least 3 of 4 orientations.

## Part B: flow-based site locator
Local relative Mach number M = |u - U| / sqrt(n), u = Im(psi* grad psi)/n, U body velocity, cells with n > 0.2. Maximum near the body found at fixed subcritical speed (vmax 0.45, ramp 5, Tend 20; every 20 steps for t in [14, 20], averaged; strict detector must give zero plaquettes or the run is discarded). Class: vertex within 2.0 of a vertex, edge within 1.5 of an edge arc, else face.
- P12 [assumed]: the maximum is non-face class in at least 3 of 4 orientations (s = 8).
- P13 [assumed]: window-mean max M for the tetrahedron exceeds the equal-volume sphere's in at least 3 of 4 orientations.
- P14 [convergence]: s = 6 on dx 0.5 (64^3, L = 32) and dx 0.375 (64^3, L = 24, dt 0.014): same modal class in at least 3 of 4 orientations and window-mean M within 10 percent.

## Part C: birth detector closer to the surface
Mask V < 3.0, corner density floor 0.003, vmax 0.8, ramp 10, four orientations, stop 1.0 after birth.
- P15: control (generic, vmax 0.5, Tend 40) must give zero events, else untestable; then mean birth depth over four orientations below 1.5 healing lengths (V < 1 detector gave 1.8).

## Comparison count
7 judged: P9 to P15. A miss is a null, not retuned. Thresholds fixed; any change after results is a post-hoc amendment.

---
# RESULTS (appended 15 Nov 2026, after the runs; thresholds unchanged)
Runs: scratchpad t11.js groups G1 (strict onsets), G2 (Mach map plus convergence), G4 (birth detector). Standard grid unless noted. Labels: computed, null, post-hoc.

## Part A: strict-detector onset times (s = 8, w = 0.6, vmax 0.8, ramp 10) [computed]
| body | R | onset t | depth (xi) |
|---|---|---|---|
| sphere, equal volume | 3.72 | 21.50 | 2.01 |
| sphere, equal width | 4.00 | 21.75 | 1.93 |
| sphere, area-matched to vertex-first shadow | 3.79 | 21.50 | 1.97 |
| sphere, area-matched to edge-first | 4.05 | 21.25 | 1.95 |
| sphere, area-matched to face-first | 3.79 | 21.50 | 1.97 |
| sphere, area-matched to generic | 3.94 | 21.00 | 1.88 |
| tetrahedron vertex first | - | 14.75 | 1.91 |
| tetrahedron edge first | - | 17.50 | 1.89 |
| tetrahedron face first | - | 25.50 | 2.07 |
| tetrahedron generic | - | 15.50 | 1.97 |
- P9 FAIL [null]: the equal-width sphere's onset (21.75) is 0.25 later than the equal-volume sphere's (21.50), not earlier by more than 1.0. Sphere onset hardly depends on size over R 3.72 to 4.05 (range 0.75, detector resolution 0.25 per check).
- P10 PASS [computed]: vertex first 14.75 and generic 15.50 are both earlier than the equal-width sphere (21.75) by more than 1.0 (7.0 and 6.25).
- P11 PASS [computed], 3 of 4: vertex first (14.75 vs 21.50), edge first (17.50 vs 21.25), generic (15.50 vs 21.00) are earlier by more than 1.0. Face first (25.50 vs 21.50) is LATER than its sphere by 4.0.
- Reading [computed, then analogical for any mechanism]: the earlier onset is not explained by size or shadow area. It is an orientation-dependent shape effect: vertex- and edge-first bodies go critical earlier than any sphere tried, face-first goes later than all of them.

## Part B: Mach-map locator (vmax 0.45, ramp 5, Tend 20, window t 14 to 20, 13 scans) [computed]
Strict check: zero plaquettes in every run (maxN 0), so no run discarded.
| body (s = 8, dx 0.5) | window-mean max M | max M | modal class (counts vertex/edge/face) | mean depth |
|---|---|---|---|---|
| tet vertex first | 2.183 | 2.44 | vertex (10/3/0) | 0.85 |
| tet edge first | 1.998 | 2.09 | edge (0/13/0) | 0.82 |
| tet face first | 1.999 | 2.05 | edge (4/9/0) | 0.78 |
| tet generic | 2.421 | 2.50 | edge (2/11/0) | 0.86 |
| sphere equal volume | 1.947 | 2.01 | (surface, 0/0/13) | 0.82 |
- P12 PASS [computed]: the maximum is non-face class in 4 of 4 orientations.
- P13 PASS [computed], 4 of 4, but the margins are small for two: edge first 2.6 percent and face first 2.7 percent above the sphere; vertex first 12 percent, generic 24 percent.
- P14 PASS [computed], s = 6, dx 0.5 vs dx 0.375 (dt 0.0141): window-mean M agree within 1.2, 1.6, 1.9 and 8.2 percent (generic, vertex, face, edge); modal class matches in 3 of 4 (vertex, edge, face same; generic changes from vertex 11/2 to edge 6/15). The vertex-first dx 0.5 tally is a near tie (7 vertex, 6 edge).
- Caveat [post-hoc, computed]: M is about 2 everywhere, including on the sphere with no vortices at all, so it is not a local Mach number near 1 that marks criticality. The maximum sits at depth about 0.8 xi from the surface, where density is near my n > 0.2 floor and u/sqrt(n) is inflated. The locator therefore shows where flow speed relative to the local sound speed is largest in the low-density skin, not where nucleation occurs. P12 and P13 passed as declared, but their physical meaning is weaker than declared. Not tested: whether a higher floor (0.4 or 0.5) moves the maximum.

## Part C: birth detector with mask V < 3, nmin 0.003 (vmax 0.8, ramp 10, check every 2 steps) [computed]
| orientation | onset t | tally (vertex/edge/face) | depth (xi) |
|---|---|---|---|
| vertex first | 12.75 | 0/5/0 | 0.67 |
| edge first | 15.45 | 4/0/0 | 0.86 |
| face first | 22.90 | 0/0/5 | 1.02 |
| generic | 14.20 | 0/2/1 | 1.15 |
- Control (generic, vmax 0.5, Tend 40): zero events [pass].
- P15 PASS [computed]: mean birth depth 0.93 xi, below 1.5.
- Caveat [post-hoc]: depth has now followed the mask three times (strict V < 0.05: about 1.9 to 2.0; V < 1: 1.8; V < 3: 0.93). The detector reports its own mask boundary, so P15 passing does not locate the nucleation site. The class tally is not clean either (vertex-first reports edge-class plaquettes). Birth onset order is vertex < generic < edge < face, the same as with the strict detector.

## Score
7 judged: 6 pass (P10, P11, P12, P13, P14, P15), 1 fail (P9). Of the 6, three (P12, P13, P15) carry caveats that weaken what they show, so the clean results are P10, P11, P14.
## What this settles and what stays open
- Settled [computed, this grid and detector]: tetrahedron vs sphere onset difference is shape and orientation, not size or shadow area (P9 fail, P10, P11 pass).
- Open: where the vortices are born. Neither the Mach map nor the birth detector separates a site from its own cutoff. Next test would be a higher density floor for M, or tracking vortex lines back frame by frame at fine dx.
- Grid caveat: all at dx 0.5; dx 0.375 checked only for the Mach map at s = 6, not for onset times.
