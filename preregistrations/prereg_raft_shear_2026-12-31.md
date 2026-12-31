# Preregistration: shear of a raft of helix chains (31 Dec 2026)

Declared before the run. Status: see Result section at the bottom (empty until run).

## Question (Chris)
In a bubble raft, shear localises into sharp slip lines and the raft has a definite edge. Does a raft of our BC chains do the same, with the slip sitting between chains (along the skin) and not inside them?

## Model [placeholder stiffness, not derived]
- 20 chains of 9 unit balls (6 parents each), axes parallel (z), on a hexagonal lattice, 5 rows of 4, chain spacing D = 2.5 s (superseded, see correction), rows along x.
- Springs: ball-to-ball within a chain (steps 1-3, rest length 1, KS = 20); contact repulsion between balls of different chains when centre distance < 2 (energy KC/2 (1 - r/2)^2, KC = 1). Same forms as `sims/chain_relaxation.py`.
- Bottom row held fixed. Top row held rigid and displaced in x by u, from 0 to 2.2 s (one chain spacing) in steps of 0.1 s. Middle three rows free, relaxed (L-BFGS) at each step from the previous state. Left and right sides: free in the first two runs, periodic in the third.
- Measured: row-mean x displacement X_j(u); interface jump dU_j = X_{j+1} - X_j (j = 0..3); energy in intra-chain springs vs contacts.

## Setup correction (before any judged result)
The first run used D = 1.6 s. Ball contact reaches out to centre distance 2, so at D = 1.6 the raft was heavily over-compressed (initial energy 64) and the free chains drifted sideways by several s before any shear. That run was not judged. D was changed to 2.5 s (light contact) and the end displacement to one chain spacing. The second run (D = 2.5, free sides) also failed as a test: with repulsive contacts only and free sides, the rows drifted apart at zero shear and the energy did not change with the imposed displacement, so there was nothing to measure. That is itself a finding of the setup: a raft held by repulsion alone has no shear rigidity and no edge, so cohesion or confinement has to be declared first. Not judged.

Third setup (used for the judged run): periodic in x (width 4 chain spacings), confined between the fixed top and bottom rows as before, chain spacing D = 2.2 s so that neighbouring chains are in contact (a jammed raft held by confinement, no attraction added). The P1 and P2 thresholds were set before this third run.

## Predictions (declared)
- P1 (localised slip): at the end (u = 2.2), one interface carries at least 50% of the imposed displacement, max_j dU_j / u >= 0.5. Elastic spreading would give 25% each.
- P2 (slip between chains, not inside them): at the end, every intra-chain bond length is within 0.10 of its rest length (max |r - 1| <= 0.10), and the intra-chain share of the total energy is below 10%.

A miss on either is recorded as "not supported by this model", not retuned.

## Not claimed
- No energy law. Stiffnesses are placeholders; this run can show where slip sits, not a number for energy. An energy law would need the springs derived from the geometry first.
- No comparison with real raft data. Shear along y (60 deg to the rows) is not run.
- Comparisons counted: 2 (P1, P2) at the declared stiffness. A second run with KC = 2 is reported for robustness and not judged.

## Result (31 Dec)
Script `sims/raft_shear.py` (KC = 1, periodic in x, D = 2.2 s, top row driven 0 to 2.2 s).
- Formal output: one interface carries 96% of the imposed displacement (P1 threshold 50%), no intra-chain bond deviates from rest (P2 threshold 0.10), intra-chain energy share 0%.
- Coupling check added afterwards: at the end the nearest ball distance across the driven interface is 2.61 (contact needs < 2), and across the others 2.14, 2.00 and 2.06 with zero contacts. The energy is constant in u to three decimals. The relaxed rows had already separated at zero shear, so the driven row never touched the raft.
- Verdict: **not a valid test**. P1 and P2 are formally met but empty, because nothing resisted the shear. They are not counted as hits.
- What this does show: with contact repulsion only, a raft of these chains has no shear rigidity and no definite edge, whether the sides are free or periodic. In a real bubble raft the rigidity and the edge both come from attraction (surface tension) or from confinement pressure. So the model needs one of these declared before the slip-line question can be asked.
- Not run: the version with a declared cohesion or confining pressure; no energy-law claim from this run.

## Addendum (31 Dec), declared before the run: confined raft
Same model and thresholds, with one change: the vertical gap between the fixed bottom and top rows is squeezed by 10% (all row y-positions multiplied by 0.90), a confining pressure, no attraction added. Validity rule declared now: the run counts only if every interface has at least one ball contact (< 2) at the end and the total energy changes by more than 10% between u = 0 and u = 2.2. If the rule fails, P1 and P2 are not judged. If it passes, P1 and P2 are judged as written (>= 50% of u at one interface; bond deviation <= 0.10 and intra-chain energy share < 10%). One run, KC = 1.

### Addendum result (31 Dec)
Run: `python3 sims/raft_shear.py 1.0 0.9`.
- Validity rule failed: zero ball contacts across every interface at the end (nearest distances 2.29, 2.03, 2.46, 2.03), and the energy is constant in u (2.143). The free rows had rearranged at zero shear into an uneven spacing (row mean y 1.31, 3.33, 5.31 against 1.70, 3.42, 5.13 initially) in which rows only touch within themselves.
- P1 and P2 are therefore **not judged**. The formal print-out (one interface 113% of u) is an artefact of the top row sliding over an empty gap.
- Reading: a raft of these chains with repulsion alone finds a way to unload itself, with or without confinement. Shear resistance and a definite edge need a declared cohesion or a stiffer confinement. Two runs of the confined version would be needed to ask more, and I stopped at the one declared run.
- Two failed setups plus this one: three runs not judged, zero hits, zero misses on the physics question.

## Addendum 2 (31 Dec), declared before the run: pressure-controlled raft
Chris: "we should have pressure". Same model, thresholds and validity rule as the first addendum, with the top row now a piston: free to move in y as a rigid row (and driven in x by u), loaded by a constant downward force F = 2.0 (total, in units of contact energy per s) instead of a fixed gap. The piston settles where the raft carries the load, so contact across every interface is by construction under load. Start from the unsqueezed lattice (D = 2.2). One run, KC = 1, KS = 20. `sims/raft_shear_pressure.py`. Reported but not judged: the piston height at u = 0 and at the end.

### Addendum 2 result (31 Dec)
Run: `python3 sims/raft_shear_pressure.py 1.0 2.0`.
- The piston fell 5.24 s of a 6.85 s gap at zero shear: with F = 2.0 the raft collapsed, because the contact repulsion is soft (maximum force per ball pair is 0.5 KC) and chains overlap heavily at D = 2.2. The chains rearranged out of their rows, so the row labels no longer mean anything; the printed jump table (+2.2, 0.0, -2.9, +0.6 at u = 0) is not a slip pattern.
- Validity rule failed (no ball contacts counted across the original row interfaces; energy unchanged with u, 0.0%). P1 and P2 **not judged**.
- Lesson: the pressure has to be declared as a response (for example "the piston settles at a given compression"), because the right force depends on a stiffness we have not derived. And slip has to be measured between neighbouring chains, not by original row labels.
- Four setups, none judged. No result for or against the slip-between-chains reading.
