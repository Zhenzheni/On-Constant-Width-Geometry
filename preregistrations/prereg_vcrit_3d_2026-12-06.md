# Pre-registration: 3D critical speed by orientation (written before any run)
6 Dec 2026. New document; nothing existing changed. Follows prereg_sim3d_2026-11-14, prereg_birth_rounding_2026-11-15, prereg_size_mach_2026-11-15. Labels: derived, computed, assumed, open.

## Set-up [assumed]
3D GP (hbar = m = g = 1, background density 1). Frame moving with the body; damping layer 10 units thick downstream so the wake cannot wrap. Box 48 x 32 x 32, dx 0.5, dt 0.025. Reuleaux tetrahedron s = 8, potential V0 = 10, rounding 0.6; equal-volume sphere R = 3.72. Speed ramps over 10 time units and holds to t = 100. Detector: strict (phase winding, all corners V < 0.05, mean density < 0.75), damping layer excluded, onset = at least 6 plaquettes at two consecutive checks (1 time unit apart). Critical speed bracket: bisection on speeds 0.40 to 0.80 in steps of 0.025. "v_c" means the lowest speed that emits by t = 100.

## Derived point
A steady flow at speed v conjugates (psi -> psi*) into a steady flow at -v in the same static potential. Vertex-first and face-first are one axis in opposite directions, so the speed at which steady flow ceases to exist is identical for both. The earlier face-first lateness (fixed speed 0.8) therefore cannot be a difference in that critical speed. A finite-time bracket can still differ, because onset delay is not reversal-symmetric.

## Geometry [computed, before the runs]
sqrt(frontal area)/length: edge 0.886, generic 0.863, vertex 0.839, face 0.839, sphere 0.886.

## Predictions
- C0 control: no obstacle at 0.8 and sphere at 0.35 give no vortices.
- Q1 [derived]: v_c(vertex) and v_c(face) differ by at most one step (0.025).
- Q2 [assumed, bluntness]: v_c(edge) < v_c(vertex) and v_c(edge) < v_c(face), each by at least one step; generic lies between or ties.
- Q3 [assumed, repeat of earlier result]: at v = 0.8, face-first onset is later than vertex-first by more than 1 time unit.
- Q4 [assumed]: v_c(sphere) exceeds v_c of all four orientations by at least one step.
- Q5 [convergence]: at dx 0.375, v_c(face) and v_c(sphere) move by at most one step.

5 judged (Q1 to Q5) plus control. A miss is recorded, not retuned.

---
# RESULTS (appended 6 Dec 2026; predictions unchanged)
Code: session scratchpad vc/gp.py, drv.py, conv.py (new Python solver, not the lab page; not saved to the project).

## Onset time by speed, dx 0.5 [computed] ("-" = none by t = 100)
| body | 0.40 | 0.50 | 0.55 | 0.575 | 0.60 | 0.80 | v_c |
|---|---|---|---|---|---|---|---|
| vertex first | - | - | - | 35 | 26 | 15 | 0.575 |
| face first | - | - | - | - | 52 | 26 | 0.600 |
| edge first | - | - | - | - | 35 | 19 | 0.600 |
| generic | - | - | - | 31 | 26 | 16 | 0.575 |
| sphere | - | - | - | - | 60 | 21 | 0.600 |
Convergence, dx 0.375, dt 0.015, box 48 x 33 x 33 (transverse size changed slightly to fit the grid): face 0.575 none, 0.60 at 49.3; sphere 0.575 none, 0.60 at 60.3.

## Judged
- C0 PASS: no obstacle at 0.8 and sphere at 0.35 gave zero plaquettes.
- Q1 PASS: vertex 0.575, face 0.600 (one step).
- Q2 FAIL: edge 0.600 is not below vertex or face. Frontal-area bluntness did not order the thresholds.
- Q3 PASS: at 0.8, face 26 against vertex 15.
- Q4 FAIL: sphere 0.600 ties face and edge.
- Q5 PASS: face and sphere stay at 0.600 on the finer grid.
Score: 3 of 5.

## Reading
- [computed] All five bodies have v_c within one step (0.575 to 0.600). Critical speed does not separate them at this resolution.
- [computed] Orientation changes the delay before shedding: at 0.60, vertex 26, generic 26, edge 35, face 52, sphere 60.
- [computed] The earlier "face-first later than the sphere" holds at 0.8 (26 against 21) and reverses at 0.6 (52 against 60). It is not a stable property.
- Limits: finite window (t = 100); delays lengthen near threshold, so each v_c is an upper bound. One size (s = 8), one rounding, one detector. The vertex/generic 0.575 results were not rerun on the finer grid.
- [open] Why orientation changes the delay. Whether v_c differences smaller than 0.025 exist.
