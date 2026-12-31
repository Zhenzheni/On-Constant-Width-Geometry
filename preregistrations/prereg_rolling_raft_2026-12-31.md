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
