# Pre-registration: birth-site detector and rounding-scale sweep for the 3D Reuleaux tetrahedron (written before running)
15 Nov 2026. New document; no existing project document was changed. Labels: derived, computed, assumed, null, open. Follows claude/prereg_sim3d_2026-11-14.md (the 3D sim; P3 failed because the strict detector reads shed vortices; E1 passed; E2 post-hoc was orientation dependent).

## Part 1: birth-site detector
Changes to the detector (declared here, applied to the new runs only; the earlier strict results stand as recorded):
- Mask V < 1.0 (looser, closer to the surface), with a floor: every plaquette corner must have density > 0.02 (the phase is unreliable where the density is near zero). Mean-density cap 0.75 as before.
- Checks every 2 steps (fast grid 0.1 time units, standard grid 0.05).
- Birth = the first check of a run of at least 3 consecutive checks that each hold at least 3 plaquettes. Class tally and mean implicit surface distance (d, in healing lengths; d < 0 inside) are taken from that first check. Class rule as before (vertex within 2.0, edge within 1.5, else face).
- Runs: vmax 0.8, ramp 10, rounding w = 0.6, stop 1.0 time unit after birth. Four orientations (vertex first, edge first, face first, generic). Fast grid (32^3) and standard grid (64^3).
Declared predictions:
- P5 [assumed, from the local exponents]: the modal class at birth is edge or vertex (not face) in at least 3 of the 4 orientations on the standard grid. Pass: non-face modal in 3 or more, and the fast grid agrees on the modal class in 3 or more of the 4.
- P6 [control]: the same detector gives zero birth events (a) on the fast grid for each of the four orientations at vmax 0.6 over Tend = 70, (b) on the fast grid with no obstacle at vmax 0.8, (c) on the standard grid for the generic orientation at vmax 0.6 with ramp 10 and Tend 50. Pass: all zero. If a control gives events, the loose detector is judged unreliable and P5 is recorded as untestable.

## Part 2: rounding-scale sweep
Strict detector as in the earlier runs (mask V < 0.05, onset = at least 6 plaquettes at two consecutive checks every 10 steps); onset time at fixed speed. Delta(w) = onset time of the sphere minus onset time of the tetrahedron at the same w (a run that has not nucleated by t = 70 counts as 70).
- Fast grid, vmax 0.8, ramp 10, Tend 70, w in {0.6, 0.8, 1.0, 1.2, 1.5}; bodies: sphere, tetrahedron vertex first, tetrahedron generic.
- P7 [assumed, from 2D: rounding reduced the corner effect]: Delta(1.5) < Delta(0.6) - 1.0 time units for both the vertex-first and the generic orientation. (Margin 1.0 = two detection intervals.)
- P8 [confirmation on the standard grid]: vmax 0.8, ramp 10, Tend 60, w in {0.5, 1.5}, bodies sphere and tetrahedron vertex first: Delta(1.5) < Delta(0.5) - 1.0.
- Note [assumed]: the sphere is also smoothed by w, so Delta measures how much of the tetrahedron's advantage survives the same blur, not the sphere's own critical speed.

## Comparison count
4 judged: P5, P6, P7, P8. A missed prediction is recorded as a null, not retuned. Detection thresholds above are fixed. Any change after seeing results is an amendment, labelled post-hoc.

## Results (run after the declarations above; claude/superfluid_edge_lab.html via its _g3.run hook, headless Chromium)
### Part 1: birth detector (V < 1.0, corner density floor 0.02, checks every 2 steps, birth = run of 3 checks with at least 3 plaquettes; vmax 0.8, ramp 10, w 0.6)
| Orientation | Fast grid: birth t, tally (vertex/edge/face), depth | Standard grid: birth t, tally, depth |
|---|---|---|
| vertex first | 15.0, 0/2/3, 1.5 | 14.5, 0/0/5, 1.6 |
| edge first | 17.1, 4/0/0, 1.2 | 17.85, 4/0/0, 1.9 |
| face first | 23.2, 0/0/11, 1.4 | 25.05, 0/0/4, 1.8 |
| generic | 16.0, 2/0/2, 1.5 | 16.15, 1/0/4, 2.0 |
Depth = mean implicit distance of the first plaquettes from the nominal surface, in healing lengths (positive = outside).
### Controls (P6)
- (a) Fast grid, four orientations at vmax 0.6, Tend 70: zero events in all four. (b) Fast grid, no obstacle at 0.8: zero. (c) Standard grid, tetrahedron generic at vmax 0.6, ramp 10, Tend 50: ONE EVENT at t = 24.1 (4 plaquettes, tally 1/0/3, depth 1.4).
- P6: FAIL as declared (control (c) produced an event). By the declared rule, P5 is recorded as UNTESTABLE.
- Post-hoc diagnostic D1 (not declared): the strict detector on the same standard-grid configuration at 0.6 also finds vortices (onset t = 26.25, 9 plaquettes), about 2 time units after the loose detector's event, and finds none at vmax 0.5 over 60 time units. This points to a real nucleation at 0.6 on the standard grid, not a loose-detector false positive. On the fast grid there was none at 0.6 up to t = 70, so the fast grid (dx 0.75) over-estimates the critical speed. Bracket for this body on the standard grid [computed, generic orientation, w 0.6, ramp 10]: critical speed between 0.5 and 0.6.
- P5 data anyway (not judged): modal class non-face in 1 of 4 orientations on the standard grid (edge first, vertex class) and in 1 of 4 on the fast grid; vertex first gave face (standard) or face (fast), face first gave face, generic gave face (standard) or a tie (fast). The first plaquettes sit 1.2 to 2.0 healing lengths outside the nominal surface, near the inner edge allowed by the mask, so the depth is set largely by the detector, not resolved by it.
### Part 2: rounding sweep (strict detector; onset time at vmax 0.8, ramp 10)
Fast grid:
| w | sphere | vertex first | generic | Delta vertex | Delta generic |
|---|---|---|---|---|---|
| 0.6 | 23.0 | 16.5 | 17.0 | 6.5 | 6.0 |
| 0.8 | 23.0 | 17.0 | 17.5 | 6.0 | 5.5 |
| 1.0 | 23.0 | 17.0 | 18.5 | 6.0 | 4.5 |
| 1.2 | 25.0 | 17.5 | 18.5 | 7.5 | 6.5 |
| 1.5 | 27.0 | 18.5 | 18.5 | 8.5 | 8.5 |
Standard grid:
| w | sphere | vertex first | Delta |
|---|---|---|---|
| 0.5 | 20.5 | 14.5 | 6.0 |
| 1.5 | 26.5 | 17.0 | 9.5 |
- P7: FAIL. Delta(1.5) is larger than Delta(0.6), not smaller (vertex 8.5 vs 6.5, generic 8.5 vs 6.0).
- P8: FAIL. Delta(1.5) = 9.5 against Delta(0.5) = 6.0 on the standard grid. Both grids agree on the sign.

## Reading
- Judged: P5 untestable, P6 fail, P7 fail, P8 fail. Four declared comparisons, none passed.
- Rounding delays the sphere's onset much more than the tetrahedron's (sphere 23 to 27 and 20.5 to 26.5; tetrahedron 16.5 to 18.5 and 14.5 to 17.0), so the tetrahedron's earlier onset is not a sharp-corner effect that rounding removes [computed]. The 2D picture (corner enhancement that shrinks with rounding) does not carry over in this metric. Reason not known [open]; one candidate is that rounding shrinks the sphere's effective size and not the tetrahedron's, which would make the comparison body-size dependent.
- The birth detector does not resolve the nucleation site: the depth reflects the mask, the tally changes with orientation, and no class is consistently modal. The edge-versus-vertex question stays open [null].
- Standard-grid critical speed for the tetrahedron (generic) is between 0.5 and 0.6; the fast grid misses it. Earlier fast-grid results (E1 and the first sweeps) are therefore rough in absolute terms; their ordering by orientation (vertex first earliest) was also found on the standard grid at 0.8.
- Open: a size-matched sphere sweep (not just equal volume); vortex-line tracking from a finer grid or adaptive refinement at the surface; the 3D critical speed against body width; whether orientation dependence is a corner effect or a projected-area effect.
