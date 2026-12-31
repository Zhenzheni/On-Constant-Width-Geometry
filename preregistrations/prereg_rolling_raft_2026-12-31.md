# Preregistration: rolling parents under breathing pressure, then shear (31 Dec 2026)

Declared before the run. Replaces the chain-raft approach in `prereg_raft_shear_2026-12-31.md` (four setups there, none judged).

## What changed, and why (Chris, 31 Dec)
1. The bodies can roll, so orientation matters: the pointed end (a vertex of the parent) reaches farther than a face (membrane extents 1.61 s through a vertex against 1.02 s through a face), so a vertex contact interacts more. The chain raft kept orientation fixed and ignored this.
2. The pressure should come from the breathing (scale d), not from an external force.

## Model [placeholder stiffness, not derived]
- 16 parents, each a rigid body of four unit balls on a regular tetrahedron of edge d (so vertex radius sqrt(6)/4 d), with centre (x, y) and a free rotation (three angles); z is fixed at 0. Orientation is free, so the bodies can roll.
- Contact energy between balls of different bodies: 0.5 KC (1 - r/2)^2 for centre distance r < 2, KC = 1 (same form as before).
- Hexagonal lattice of centres, 4 rows of 4, spacing 2.2 s, periodic in x (width 8.8 s). Bottom row and top row are fixed in orientation and y; the top row is driven in x by u. Middle two rows free in x, y and orientation. Initial orientations drawn at random (fixed seed 7), the same for every run.
- Pressure: the box (row spacing) is fixed and the breathing sets the pressure: d = 1.2003 (the soft point) is the judged run. d = 1.0 is run as a baseline and not judged.
- Shear: u from 0 to 2.2 s in steps of 0.1 s; relax (L-BFGS, numerical gradient) from the previous step.
- Validity rule (same as before): there must be at least one ball contact (< 2) across every row interface at the end, and the total energy must change by more than 10% between u = 0 and the end; otherwise P1 and P2 are not judged.

## Predictions (declared)
- P1 (localised slip): at the end one row interface carries at least 50% of the imposed displacement.
- P2 (rolling at the slip): the mean rotation angle (from the initial orientation) of the free bodies in the two rows next to the slip interface is larger than that of the free bodies in the other row. (Only one free row is not next to the slip when the slip is in the middle; if the slip is at an outer interface, the comparison is the row next to it against the one farther away.)
- P3 (pointed end): among ball contacts across the slip interface at the end, the share made by a vertex-facing ball (the ball whose centre is on the outward side of its body relative to the contact direction, i.e. its vertex points at the other body within 35 degrees) exceeds its share across the other interfaces.

A miss is "not supported by this model". Comparisons counted: 3 (P1, P2, P3 at d = 1.2003).

## Not claimed
No energy law, no real-raft comparison, no claim about the stiffness. Only z = 0 layer (not a full 3D raft).

## Result (31 Dec)
Script `sims/rolling_raft.py`, run for d = 1.2003 (judged) and d = 1.0 (baseline, not judged).
- d = 1.2003: contacts across the three interfaces 37, 40, 39; initial energy 4.07; energy change over the shear -0.8%; the top interface (next to the driven row) carries 97% of the displacement; mean rotation 51 deg for bodies next to it against 40 deg elsewhere; vertex-facing share of contacts 16%, 10%, 8% for the three interfaces (the slip interface is the third, 8%).
- d = 1.0: same pattern: 102% at the top interface, energy change -0.3%, rotation 68 against 43 deg, vertex-facing share 21%, 15%, 13%.
- The pre-declared validity rule requires the energy to change by more than 10% over the shear. It changed by under 1%, so **P1, P2 and P3 are not judged**, as declared.
- Observations, not results: the raft is loaded (contacts at every interface, energy 4.07 at d = 1.2003 against 2.81 at d = 1.0, so the breathing does raise the stored energy by 45%), and the shear is taken up at one interface with the stored energy staying constant, which is what perfectly plastic flow looks like. But that interface is the one next to the driven row, whose orientations are fixed, so a wall effect cannot be ruled out. P3 would not have been a hit (the slip interface has the lowest vertex-facing share).
- Caveats: one random orientation set (seed 7), a single layer, placeholder stiffness, and the rule that excluded the result was my own choice (energy change is the wrong signature for plastic flow, since a perfectly plastic raft keeps constant energy). A valid reading would need a rule written for flow: for example a yield force against u. That is a new declaration, not a rescue of this run.

## Addendum (31 Dec), declared before the run: flow signature (yield force)
Same model as above, with three changes: (1) the measured quantity is the shear force on the driven row, F(u) = dE/du, taken as the x-force on the top-row bodies from the relaxed state (finite difference of the energy for a shift eps = 1e-4 of the top-row centres, other variables held); (2) the top row's orientations are free (it stays fixed in y and driven in x), so a wall effect from fixed orientations is removed; the bottom row stays fixed; (3) the old validity rule (energy change) is replaced by: the raft is loaded if F is non-zero at u = 0 or contacts exist at every interface at the end. Runs: d = 1.2003 and d = 1.0, same seed 7, u from 0 to 2.2 in steps of 0.1. `sims/rolling_raft_flow.py`.

Predictions:
- P1 (flow plateau): over the last third of the run (u >= 1.5), the force at d = 1.2003 varies by no more than 10% of its mean (max minus min over mean).
- P2 (pressure raises the yield): the mean force over the last third at d = 1.2003 is larger than at d = 1.0.
- P3 (slip is not a wall effect): the interface with the largest jump is the same at both d, and is not the interface next to the driven row (interface 2).

Counted comparisons: 3. A miss is "not supported by this model". The yield force and its ratio to the load are reported as measurements of the model with placeholder stiffness, not as a law.

### Addendum result (31 Dec)
Script `sims/rolling_raft_flow.py`, d = 1.2003 and d = 1.0, seed 7, one run each.
- Force against displacement (every second step, u = 0, 0.2, ..., 2.2): d = 1.2003: -0.02, 0.04, 0.09, 0.13, 0.16, 0.18, 0.05, -0.17, -0.15, -0.10, -0.07, -0.03. d = 1.0: -0.01, 0.06, 0.13, 0.18, 0.23, 0.29, 0.33, -0.20, -0.20, -0.11, -0.04, 0.00.
- Shape: the force rises, then drops and reverses sign at u of about 1.2 to 1.4 (a stick-slip event) and relaxes back towards zero at u = 2.2 (one chain spacing, the lattice period). This is a sawtooth over the lattice period, not a plateau.
- P1 (plateau within 10%): **miss** (the last-third spread is 148% of the mean).
- P2 (mean force over the last third larger at d = 1.2003): met as written (-0.096 against -0.103), but vacuous: both means are negative, taken after the stick-slip drop, so they measure the relaxation, not a yield. Recorded as "met as written, not meaningful". As an undeclared observation, the highest force sampled before the drop is lower at d = 1.2003 (at least 0.18) than at d = 1.0 (at least 0.33), which is the opposite of the intent of P2.
- P3 (slip interface the same at both d and not the one next to the driven row): **miss**. The slip interface is 2 (next to the driven row) at d = 1.2003 and 0 (next to the fixed row) at d = 1.0; in both runs the slip sits at a wall-adjacent interface, so a bulk slip line is not shown.
- Reading: not supported by this definition/test. What the model does show is stick-slip rearrangement of the raft by one lattice period with a force drop, with the yield event next to a wall, and no evidence that more breathing pressure raises the yield. Caveats: one random orientation set (seed 7), a single layer of 16 bodies (only two free rows), periodic length equal to the driven displacement, placeholder stiffness. A bulk test would need more rows and several seeds, which would be a new preregistration.
