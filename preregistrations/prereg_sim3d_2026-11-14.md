# Pre-registration: 3D Gross-Pitaevskii flow past the Reuleaux tetrahedron (written before running)
14 Nov 2026. New document; no existing project document was changed. Labels: derived, computed, assumed, null, open. Follows claude/prereg_edge3d_2026-11-14.md (local exponents: edge -1/4, vertex -0.159) and claude/prereg_gp_obstacle_2026-11-12.md (2D GP).

## Model [assumed]
- 3D GP, hbar = m = g = 1, background density 1 (sound speed 1, healing length 1). Split-step Fourier, periodic box.
- Obstacle: smooth potential V0 = 10 following the body implicit distance d (max over the four ball distances minus width s for the Reuleaux tetrahedron; |x| - R for the control sphere), V = V0 (1 - tanh(d/w))/2, rounding scale w = 0.6.
- The body moves through fluid at rest. Speed ramps linearly from 0 to vmax = 0.8 over Tr = 30, then holds. Body width s = L/4 (6 on the fast grid, 8 on the standard grid).
- Control sphere has the same volume as the Reuleaux tetrahedron (volume computed on a fine grid at set-up).
- Initial state: analytic depletion profile relaxed in imaginary time (80 steps) with the body at rest.
- Vortex detection: phase winding on every grid plaquette in the three coordinate planes, counted only where all four corners have V < 0.05 and the mean density is below 0.75. Onset = at least 6 plaquettes in two consecutive checks (every 10 steps). Onset speed = body speed at the first of the two checks. The ramp makes the onset speed an overestimate of the true critical speed; the comparison between shapes under the same ramp is the test.
- Feature class of each plaquette at onset (body frame): vertex if within 2.0 of a vertex; else edge if within 1.5 of an edge arc; else face. Edge arcs are the circle arcs where two spherical faces meet.
- Orientations (direction of travel in body frame): vertex-first, edge-first, face-first, generic (tilted).

## Declared predictions
- P1 [control, null expected]: with no obstacle (V0 = 0) and the same ramp to 0.8, zero vortex plaquettes at every check. Also, at any shape with vmax = 0.2 (subcritical), zero vortices. Pass: both hold.
- P2 [assumed, from the 2D result]: the Reuleaux tetrahedron has a lower onset speed than the equal-volume sphere in at least 2 of its 4 orientations. Pass: onset speed below the sphere's by more than one detection interval (0.4 time units of ramp, i.e. 0.011 in speed) in 2 or more orientations.
- P3 [assumed, from the local exponents: edge -0.25 stronger than vertex -0.159]: at onset the largest share of plaquettes is of class edge in at least 3 of the 4 tetrahedron runs. Pass: edge is the modal class in 3 or more runs.
- P4 [exploratory, no prediction]: onset speed and time per configuration, reported only.

## Comparison count
3 judged (P1 counted as one, P2, P3). A missed prediction is recorded as a null, not retuned. The first runs on the fast grid (32^3, dx = 0.75) are exploratory checks of the page; the judged runs use the standard grid (64^3, dx = 0.5, dt = 0.025). Detection thresholds are fixed above and not changed after seeing results.

## Amendment 1 (written after two runs, before the rest)
Page check runs (fast grid): no-obstacle at 0.8 and tetrahedron at vmax 0.2 gave zero plaquettes. Two standard-grid runs (generic orientation, ramp 30, vmax 0.8) were then done: tetrahedron onset at t = 32.5, sphere onset at t = 38.5, both at body speed 0.8 (the hold speed). Observed after these:
- Every onset happens after the ramp has ended, so the onset speed equals vmax by construction and P2 as declared (onset speed lower by more than 0.011) cannot discriminate. P2 is recorded as NOT SATISFIED (uninformative, not retuned). The measurable difference is onset delay at fixed speed.
- The detection mask (V < 0.05) can only see vortices after they leave the body's smooth tail (about 1.6 healing lengths from the surface). The first detected plaquettes may therefore be shed vortices, not the nucleation site. The declared P3 test still runs as written on the declared mask; any looser mask is reported as post-hoc.

Declared runs still to do (standard grid): tetrahedron vertex-first, edge-first, face-first (generic is done); no-obstacle at 0.8; tetrahedron generic at vmax 0.2. These complete P1, P2 and P3 as declared.

Exploratory E1 (declared now, before running; counts as a 4th comparison): on the fast grid, hold-speed sweep with ramp 10, Tend 70, vmax in {0.5, 0.6, 0.7, 0.8}, shapes sphere and tetrahedron (4 orientations). Prediction: at the lowest vmax where the sphere nucleates before t = 70, the tetrahedron nucleates earlier in at least 2 of its 4 orientations (or nucleates where the sphere does not). Fast-grid results are rough (dx = 0.75) and are labelled as such.

## Results (code: claude/superfluid_edge_lab.html via its _g3.run test hook; runs by headless Chromium)
### Declared runs, standard grid (64^3, dx 0.5, dt 0.025, ramp 30 to 0.8, rounding 0.6, mask V < 0.05)
| Configuration | Onset time (body speed 0.8, held) | Plaquettes at onset | Class tally at onset (vertex / edge / face) |
|---|---|---|---|
| Sphere, equal volume | 38.5 | 8 | 0 / 0 / 8 |
| Tetrahedron, vertex first | 32.75 | 31 | 0 / 0 / 31 |
| Tetrahedron, edge first | 35.0 | 12 | 4 / 0 / 8 |
| Tetrahedron, face first | 41.5 | 7 | 0 / 0 / 7 |
| Tetrahedron, generic | 32.5 | 6 | 0 / 0 / 6 |
| No obstacle, vmax 0.8 | none | 0 | |
| Tetrahedron generic, vmax 0.2 | none | 0 | |
- P1: PASS. No vortex plaquettes with no obstacle at 0.8 or for the tetrahedron at 0.2 (also true on the fast grid).
- P2: NOT SATISFIED as declared. All onsets came after the ramp ended, so the onset speed is 0.8 for every body. Recorded as uninformative, not retuned. The measurable difference is onset delay at 0.8: the tetrahedron started earlier than the sphere in 3 of 4 orientations (vertex 32.75, generic 32.5, edge 35.0 against 38.5), and later for face first (41.5, close to the end of the run at 42, and the body had travelled 21 of a box length of 32).
- P3: FAIL (null). The modal class at onset was face in 4 of 4 tetrahedron runs; edge was never modal.
### Amendment 1 exploratory E1 (fast grid 32^3, dx 0.75; rough), hold-speed sweep, ramp 10, Tend 70
| vmax | sphere | vertex | edge | face | generic |
|---|---|---|---|---|---|
| 0.5 | none | none | none | none | none |
| 0.6 | none | none | none | none | none |
| 0.7 | 30.0 | 22.0 | 26.0 | 32.5 | 23.0 |
| 0.8 | 23.0 | 16.5 | 19.5 | 25.5 | 17.0 |
- E1 prediction: PASS. At the lowest speed where the sphere nucleates (0.7), the tetrahedron nucleated earlier in 3 of 4 orientations (vertex, edge, generic). Face first is later than the sphere at both speeds.
- Caveats [assumed]: on the fast grid the box is 24 long, so at the later onsets (sphere 0.7, face 0.7) the body has nearly wrapped to its own wake; the runs at 0.5 and 0.6 (70 time units, about 35 and 42 box-units of travel) went around the box and still showed no vortices.
### Post-hoc exploratory E2 (not declared; fast grid; looser detection mask), vmax 0.8, ramp 10
| Mask | vertex first (v/e/f) | edge first | face first | generic |
|---|---|---|---|---|
| V < 0.5 | 0 / 6 / 13 | 16 / 0 / 0 | 0 / 0 / 11 | 1 / 3 / 2 |
| V < 1 | 2 / 15 / 0 | 8 / 0 / 0 | 0 / 0 / 8 | 3 / 5 / 3 |
Each cell is one run, 6 to 19 plaquettes. The nearest feature depends on the direction of travel and on the mask: vertex first gave mostly edge-class plaquettes with the looser masks, edge first gave vertex-class, face first gave face-class. No consistent modal class. This is not evidence for edges or vertices as the nucleation site.

## Reading
- Computed: onset delay at fixed speed differs by orientation (vertex first earliest, face first latest, sphere between) in this model [computed, fast and standard grids agree in order for the sphere and the generic and vertex orientations].
- The 3D local exponents (edge -0.25, vertex -0.159) predicted edges stronger than vertices. The declared test of where vortices first appear failed on the declared mask, and the looser masks give orientation-dependent answers. The data do not support or exclude the local-exponent picture; the detection cannot yet resolve the nucleation site [null].
- Open: a detector that resolves the nucleation site (finer grid near the surface, vortex-line tracking back to birth); the dependence on rounding scale w; longer boxes; whether onset delay at fixed speed maps to a critical speed.

## Comparison count
P1, P2, P3, E1 (4 judged) plus E2 (post-hoc, not judged). P1 pass, P2 not satisfied, P3 fail, E1 pass.
