# Model card: what is fixed, what is an input, what is open (9 Dec 2026, updated 10 Dec, DRAFT for Chris to correct)

New document; nothing existing changed. Built only from project docs and what Chris has stated; where sources disagree it says so and does not choose. Labels: derived, computed, stated (Chris, with date), assumed, open. Lineage A and Lineage B stay separate.

Purpose: every test so far has leaned on a different undeclared choice, so results do not accumulate. From now on, a test names the card rows it uses. If a row is open, the test waits.

## 1. Lineage A: the geometry (pure geometry, no physical reading)
Single assumption: keep the three generating circles of the Reuleaux (constant-width) triangle. Derived on that basis (full list and values in claude/must_reproduce_2026-11-08.md, Part A):
- Fork law theta(d) = 2 pi/3 - 2 asin(d/2s); 120 degrees is an unreachable limit [derived].
- Four-sphere lift: body bulges 0.184 s past the flat tetrahedron; cap lengths sqrt6/4, 0.388, 1.612 [derived].
- Boerdijk-Coxeter helix: screw 131.81 degrees; register ladder 1, 10, 61; closure errors 11.81, 1.897, 0.429 degrees (mod 120); 5.69 degrees at n = 30 [derived, computed]. Spine unknot; three rails form T(3,3) [computed].
- Void/join: isolated unit 19% void (three openings); packed seven closes it to 0% [computed]. Density field: interior 0% void out to about r = 1 from the helix axis, void only in the outer rind (volumetric sim plot).
- Constant width: every direction has a double normal of length equal to the width (so a shuttle along it has period independent of orientation) [derived, standard fact].
- Pod (D and Z apexes over base ABC, apex height sqrt(2/3) s): chord through the base centroid G in the base plane ranges 0.915 to 1.000 s; in 3D 0.915 to 1.633 s (along D-Z); thickness is greatest at the centre [computed 8 Dec].
- Reuleaux pod body used in the labs: ball(A) and ball(B) and ball(C) and (ball(D) or ball(Z)), unit radius; the nine struts lie on its surface as circular arcs [computed].
- Heart region (the core of the volumetric sim; measured from its embedded mesh, 9 Dec, lengths in s): largest distance from the helix axis 0.512, about the rail radius 0.5196 (derived, 3 sqrt3/10); width across the lobes 0.94 and 0.90; smallest distance from the axis 0.034; spine radius 0.141 (derived); rise per step 0.3162 and pitch per full turn 0.8635 (derived); core volume about 0.038 s^3 per tetrahedron step. The largest radius at a given height swings between about 0.38 and 0.51 along the axis. Mesh resolution not confirmed.
- Pressure law (dynamical-phase record and frustration note, read 9 Dec; values matched by computation): P(d)/k = F/A with F = 1/sqrt(1 - d^2/4), A = (1/2) d^2 sin(theta); soft point d = 1.2003 s, |P|/k = 2.403 (root of an irreducible degree-8 polynomial in d^2/s^2, so algebraic, not "transcendental" as the note says); force bounded in [1, 2]. Both divergences come from A going to zero, so they follow from the chosen area element. With a floor eps added to A, both ends are finite and the soft point barely moves (prereg_finite_area_2026-12-10.md); eps itself is not fixed. The law is positive for all d in (0, sqrt3): no sign change [computed].
Open inside Lineage A: irrationality of theta_BC/2 pi (not proven); n = 5, 7 void/join; whether sqrt6/9 self-similar scaling continues.

## 2. Lineage B: the physical reading (speculative; every line below is Chris's declaration)
| Item | Declared | Date |
|---|---|---|
| Heart | the three-lobed core: the region where 4 or more bodies overlap (5 to 6 times at the deepest), the yellow helical column in full_structure_volumetric.html ("The Whole Structure", stage "The core"); reading of "this is the heart" with that image [assumed reading, to confirm] | 9 Dec |
| Mass (strong) extent | the lobe-tip radius of the heart, the largest distance of the core from the helix axis, 0.512 s measured (chosen from four candidates) | 9 Dec |
| Mass | the core only, not the mid shell ("pretty sure it's just the core") | 9 Dec |
| Second state of the pod | L = sqrt2 s, the maximum-volume pod, read as the same proton under pressure | 10 Dec |
| Pressure scale k | k = hbar c / s = 234.5 MeV (energy per unit angular deficit); pressure unit k/s^3 = 393.7 MeV/fm^3 = 6.31e34 Pa | 10 Dec |
| Fork distance | d = L (so the rest state has d = 1 s and the squeezed state d = sqrt2 s) | 10 Dec |
| Rest state | L = 1 s [my assumption; Chris did not answer; unconfirmed] | 10 Dec |
| Scale | s = proton charge radius 0.8414 fm; hbar c/s = 234.5 MeV | 6 Dec |
| Charge radius | the strut length between A, B, C (the "seed pod") | 6 Dec |
| Medium | nuclear superfluid; plasma ruled out (EM is produced by the heart/skin slip) | 3 Dec |
| Parents | each parent is a vortex core; membrane shells set a finite range; shell overlap behaves like a bubble raft | 12 Nov |
| Charge roles | A = +, B = -, C = neutral, D combines all three, Z = D's mirror; charge should emerge from layer friction, not be an input | 13 Nov, 3 Dec |
| Layers (sim) | core = heart, mid = skin, skin = membrane | 3 Dec |
| Mechanism | pod contracts and expands with a twist ("wringing a towel"); D and Z act in unison until they cannot (merge at L = sqrt3 s) | 27 Nov, 3 Dec |
| D and Z | first nucleation point and ejection point; C also an ejection point (hypothesis) | 6 Dec |
| Bar (John Sefton) | along AB, in the disc plane, off-centre; the D-Z axis is the jet axis; speed ratio 3:4:2 is John's, not derived | 29 Nov, 8 Dec |
| Membrane | EM, a field effect outside the heart and skin; no string tension | 8 Nov |
| Principle | nothing reduces to zero except as an observer's description of one instant (read as: a zero-area divergence signals a wrong area element, not a real singularity) | 10 Dec |

## 3. Inputs and outputs
Inputs (put in by hand): s = 0.8414 fm; k = hbar c/s; d = L; the role assignments above; the superfluid medium; the squeeze and twist mechanism; the second state L = sqrt2 (read as the same proton under pressure); rest state L = 1 (my assumption).
Outputs (come out, not tested against data): 234.5 MeV = hbar c/s (also used as k, so it is now an input as well; the card no longer treats it as a pure output); the geometry in Section 1; the pressures 1.68e35 Pa (d = 1), 1.78e35 Pa (d = sqrt2).
Not yet either: any mass or coupling.

## 4. Where the sources disagree (needs one decision each)
1. "Heart": three earlier uses (the points A, B, C on 29 Oct; the densest core in the volumetric sim on 3 Dec; the pod's mass, "the combined tets and their lengths", on 6 Dec). On 9 Dec Chris pointed at the three-lobed core image and said "this is the heart", and said mass is just the core. The 6 Dec mass radius "D and Z out to A, B, C" is superseded by the 9 Dec lobe-tip choice unless Chris says otherwise. Still to confirm: what the points A, B, C are now.
2. "Skin" and "membrane": the 29 Oct skin is the 0.184 s bulge and the membrane is the sphere casing; in the 3 Dec sim, mid = skin and skin = membrane; the 22 Nov gap order puts the skeleton (flat tetrahedron) inside the skin.
3. Pod resting length: on 27 Nov Chris chose a length below the 1e-18 m quark and electron size bounds; on 6 Dec s was set to 0.8414 fm. These need reconciling (are they different lengths of the same pod, and which one the squeeze is measured from?).
4. Whether the isolated pod is L = 1 or relaxes to L = sqrt2 under its own pressure. 10 Dec: Chris did not answer; working assumption (mine) is rest at L = 1. Still open until Chris confirms.
5. The fork distance d: RESOLVED 10 Dec, d = L (Chris).

## 5. Open decisions that block any physical-number test
1. Second state of the pod: DECLARED 10 Dec, L = sqrt2, the same proton under pressure. Still needed: a measured number for the squeezed state (none used so far).
2. Which single length is the strong or mass extent: DECLARED 9 Dec, the heart's lobe-tip radius 0.512 s. **Updated 19 Dec 2026 (Chris): the declared heart edge is the helix radius 0.5196 s (3 sqrt3/10), the measured amount; the 0.512 above is the same lobe tip read through the sim's mesh grid (see notes/volumetric_core_check_2026-12-19.md). Heart edge 0.437 fm and skin edge 0.703 s from now on. Results above that used 0.512 are kept as written and not re-run.**
3. What "leakage" is quantitatively (flux, area fraction, coupling ratio). Not declared.
4. What carries the confinement tension (not the membrane). Not declared.
5. The warp: per-step factor, ratio of lengths, step count. Not declared.
6. What drives the bar's rotation relative to the disc, and which strut is the bar (AB assumed). Not declared.
7. The energy law scale: k DECLARED 10 Dec (hbar c/s). The area floor eps (prereg_finite_area_2026-12-10.md) is still a free parameter.
8. Which layer or region pushes inward, so the pressure profile can change sign (the real proton pressure is outward in the core, inward outside, and integrates to zero; our law is positive everywhere). Not declared.

## 6. Tests to date (all counted; misses recorded, not retuned)
- Proton mass radius 0.75 fm against pod lengths: 11 comparisons by 6 Dec, one post hoc pass (R-b at L = 1, 8.3%); chance expectation about 1.
- Heart lobe-tip radius against the same target (9 Dec, the 12th comparison on it; the length was declared before this arithmetic, tolerance 10% as set on 6 Dec): 0.512 s x 0.8414 fm = 0.431 fm against 0.75 fm, ratio 0.575 against 0.89. Miss by about 43%. (At the 19 Dec declared 0.5196 s the length is 0.437 fm and the miss is about 42%; the conclusion is unchanged.) Caveats: 0.75 fm is a distribution radius with no stated uncertainty, while the lobe tip is a maximum extent, not an average (an average radius of the core would be smaller still). With mass declared as the core only (9 Dec), the miss stands. Recorded as a null for this role; not retuned.
- Heart-squeeze (9 Dec): validation V1 failed (my reconstruction of the heart from 16 balls did not match the embedded mesh); P1 to P3 not run. Blocked on the script that built the density field or the definition of a "body". claude/prereg_heart_squeeze_2026-12-09.md.
- Ratio catalogue: 8 of 93 ratios within 1% of 4:3, 3:2, 2; chance mean 4.06 (range 1 to 8). No excess. claude/prereg_ratio_catalogue_2026-12-08.md.
- Volume and surface to f = 4.0008: 0 hits at L = 1; one hit at L = sqrt2 (A + 3V = 4), a rational-number artefact. 70 comparisons. claude/prereg_volume_surface_f_2026-12-08.md.
- Pressure energy to f = 4.0008: depths 0.243 and 0.374 at kappa = 1, 11 to 16 times too small; kappa free. 2 comparisons (83 on this target in total). claude/prereg_pressure_f_2026-12-08.md.
- Finite-area floor (10 Dec, no data compared, count unchanged): P1 to P3 all held; soft point shifts by -0.003 to -0.005 for eps 0.02 to 0.034. claude/prereg_finite_area_2026-12-10.md.
- Proton internal pressure (10 Dec, 1 comparison on a new target): k = hbar c/s, d = L = 1 gives 1.68e35 Pa against "about 1e35 Pa" (order of magnitude, no uncertainty quoted), tolerance factor 2, PASS but weak (a factor-2 band covers d from about 1 to 1.65, and dimensional analysis already puts the unit at 6e34 Pa). Squeezed state d = sqrt2: 1.78e35 Pa, +6.1%, no measured number. Sign change: not reproduced (qualitative miss). The 6% and the rough 1.7e35 were worked out by hand before the prereg was written. claude/prereg_proton_pressure_2026-12-10.md.
- C-focus ray trace (7 Dec): C is not special; the passes come from the A and B terms. claude/prereg_c_focus_raytrace_2026-12-07.md.
- Milky Way comparison (8 Dec, informal, not preregistered): vertical-to-length ratio miss (1.6 against about 0.26); thick-centre profile agrees qualitatively; 1.33 to 1.5 speed ratio only at radii outside corotation.

## 7. Rules for any new test
1. Name the card rows used. If any is open or contradicted in Section 4, stop and declare it first.
2. Write the prediction and tolerance before computing; count every comparison.
3. A single number cannot test a law with a free scale; plan for two numbers and one scale.
4. Misses are recorded as nulls, not retuned.
5. Nothing goes into Lineage A from Lineage B.

## 8. Not claimed
Nothing here says the geometry is the proton, a galaxy or the strong nuclear field. This card lists what is fixed and what is not.
