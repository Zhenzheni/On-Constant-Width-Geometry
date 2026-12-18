# Pre-registration: critical speed of a rounded Reuleaux triangle against a disc, 2D (written before any GP run)
18 Dec 2026. New document; nothing existing changed. Labels: derived, computed, assumed, open. No physical reading of the proton is used.

## Question
Does the corner geometry of a Reuleaux-triangle obstacle set its critical speed for vortex shedding, as a local-Landau argument says it should? Two numbers: the critical-speed ratio against a disc, and the orientation spread. The disc sets the scale; nothing is fitted.

## Prior work [cited, not exhaustively searched]
- Frisch and co-workers (arXiv 2602.18876, 2026) treat 2D Gross-Pitaevskii superflow past rectangular obstacles and find sharp corners control the critical velocity. So "corners lower the critical speed" is not new.
- Kwon, Moon, Seo, Shin (arXiv 1502.03542) measured critical velocity for a Gaussian obstacle; it depends strongly on obstacle height, with a minimum near the chemical potential.
- What this test adds is a quantitative prediction for one specific shape and orientation, from a calculation made before the run.

## Prior evidence from our own runs, stated before predicting
In 3D (prereg_vcrit_3d_2026-12-06) the Reuleaux tetrahedron and the equal-volume sphere had critical speeds within one step of each other (0.575 to 0.600), so shape moved the threshold by about 4% at most. A local-Landau scaling would predict a larger difference. This test is therefore likely to fail if the same holds in 2D, and a failure is informative.

## Set-up [assumed]
2D Gross-Pitaevskii, hbar = m = g = 1, background density 1, so the sound speed is 1. Frame moving with the body, absorbing layer downstream. Body: Reuleaux triangle of width w = 8 with corner rounding radius 0.6 (0.075 w), potential height V0 = 10. Comparison disc of equal area: radius 3.849. Speed ramped slowly, held to t = 100. Detector: phase winding with density below a stated threshold, fixed before the runs. Critical speed v_c = lowest speed that sheds by t = 100, found by bisection to a step of 0.01. Flow angles: 0 degrees and 30 degrees to a vertex axis (these are the two extremes by symmetry).

## Calculation done before the runs [computed]
Incompressible potential flow around the same rounded shape (source-panel solver, sims/potential_flow_panel.py, checked on a disc: 1.99998 against exact 2, and on ellipses: 1.49999 and 2.9999 against exact 1.5 and 3). Maximum surface speed over free-stream speed, M:

| Body | Flow angle | M |
|---|---|---|
| Disc | any | 2.000 |
| Rounded Reuleaux | 0 degrees (vertex into the flow) | 3.394 |
| Rounded Reuleaux | 30 degrees | 2.972 |

Both Reuleaux values are converged to better than 0.1% on doubling the panels. Orientation 60 degrees repeats 0 degrees; 90 degrees repeats 30 degrees. M for a coarser rounding (0.15 w) is 2.81 and 2.50.

## Assumption that generates the predictions [assumed]
Local Landau criterion: shedding begins when the fastest point of the potential flow reaches a fixed local speed, so v_c is proportional to 1 / M. This is the assumption under test.

## Predictions
- P1: v_c(Reuleaux, 30 degrees) / v_c(disc) = 2 / 2.972 = 0.67, pass if within 0.05 (0.62 to 0.72).
- P2: v_c(Reuleaux, 0 degrees) / v_c(disc) = 2 / 3.394 = 0.59, pass if within 0.05 (0.54 to 0.64).
- P3: v_c(30 degrees) / v_c(0 degrees) = 3.394 / 2.972 = 1.14, pass if within 0.04 (1.10 to 1.18).
- P4: v_c is lowest at 0 degrees, one step or more below 30 degrees.
- C0 control: no obstacle at a speed of 0.9 sheds nothing; the disc at 0.2 sheds nothing.
- Q5 convergence: halving the grid spacing moves each ratio by no more than 0.02.

5 judged plus control. A miss is recorded as a null and not retuned. If V0 or the rounding is changed afterwards, that is a new preregistration with the comparison count updated.

## What a result would mean
- All pass: local potential-flow speed predicts the shape effect, and the Reuleaux corner effect follows from known fluid mechanics, not from anything special to the shape.
- Ratios near 1 (as in 3D): shape matters much less than the local criterion says, and the simple picture fails for this obstacle.
- Either way the result is about superfluid flow past a shaped body and says nothing about protons.

---
## Erratum (written before any GP run, 18 Dec 2026)
The table above labelled flow angles in the solver's own frame (shape drawn with one vertex pointing up), not relative to a vertex axis. Checking the geometry: flow along a vertex axis (a vertex at one end, a flat arc at the other) has M = 2.972; flow at 30 degrees to a vertex axis (perpendicular to it) has M = 3.394. The numbers are unchanged; the names were swapped. The corrected predictions are:
- P1: v_c(flow along a vertex axis) / v_c(disc) = 0.67 (pass within 0.05).
- P2: v_c(flow 30 degrees off a vertex axis) / v_c(disc) = 0.59 (pass within 0.05).
- P3: v_c(along axis) / v_c(30 degrees off) = 1.14 (pass within 0.04).
- P4: v_c is lowest at 30 degrees off the vertex axis, by one step or more.
Nothing else changes. The detector, fixed before the runs: a plaquette counts as a vortex if the phase winds by exactly one turn around it, all four corners have potential below 0.05, and the mean corner density is below 0.75. Onset is the first time two or more such plaquettes are present at two consecutive checks one time unit apart. Domain 96 x 60 (periodic), obstacle potential ramped up over 5 time units, speed ramped linearly over 20 time units, hold to t = 100, grid spacing 0.5 (0.375 for the convergence check), obstacle edge smoothed over 0.5.

---
# RESULTS (appended 18 Dec 2026; predictions and erratum unchanged)
Code: sims/obstacle_gp2d.py (solver and detector), sims/obstacle_gp2d_run.py (search). Run on the settings above.

## Critical speed v_c [computed] (units of the sound speed; bisection step 0.01)
| Body | dx 0.5 | dx 0.375 |
|---|---|---|
| Disc, equal area | 0.40 | 0.40 |
| Reuleaux, flow along a vertex axis | 0.39 | 0.39 |
| Reuleaux, flow 30 degrees off a vertex axis | 0.41 | 0.41 |

## Judged
- C0 PASS: no obstacle at 0.9 and the disc at 0.2 shed nothing.
- P1 FAIL: ratio 0.39 / 0.40 = 0.975, predicted 0.67.
- P2 FAIL: ratio 0.41 / 0.40 = 1.025, predicted 0.59.
- P3 FAIL: ratio 0.39 / 0.41 = 0.95, predicted 1.14. The sign is also the opposite way.
- P4 FAIL: v_c is highest, not lowest, at 30 degrees off the axis (0.41 against 0.39).
- Q5 PASS: no value moved on the finer grid.
Score: 1 of 5 judged, plus the control.

## Reading
- [computed] Here the shape moves the critical speed by 2.5% or less. The local potential-flow criterion predicted 33 to 41% lower. It fails by a wide margin.
- [computed] The disc value 0.40 is close to the value I recall from the literature for a circular obstacle (about 0.37, from memory, not checked), which is a sanity check on the solver but not a proof.
- Limits: one size (w = 8), one rounding (0.6), one potential height (V0 = 10), one edge smoothing (0.5), a finite window (t = 100), a periodic domain of 96 x 60, and a bisection that assumes the threshold is monotonic in speed. A difference below 0.01 cannot be seen.
- [open, a guess and not a result] The corner rounding (0.6) and the edge smoothing (0.5) are both smaller than or about equal to the healing length (1), so the corner may be too blunt for the local-speed picture to apply. Testing that needs a new preregistration with the comparison count updated, for example larger bodies at the same rounding, or a sharper corner.
- This agrees in direction with the 3D result of 6 Dec (shape moves the threshold by about 4% at most).
