# Pre-registration: relaxation of the pod chain in a bath of other pods (written before the run)
25 Dec 2026. New document; nothing existing changed. Labels: derived, computed, assumed, null, open. Follows notes/bubble_dynamics_step1_2026-12-25.md and the declarations of 20 Dec and 21 Dec 2026 (bubble rules; "one strut moves, they all move").

## Declaration (author, 25 Dec 2026)
- Dynamics: overdamped relaxation (gradient flow to the nearest balance), no inertia.
- Driver: a bath of other pods, modelled as six identical neighbour chains placed in a hexagon around the central chain at axis spacing D, held fixed; the compression is done by lowering D.
- Contacts: a unit ball of one chain pushes on a unit ball of another with the Sphere Lab strain eps = 1 - d/2 (soft repulsion, energy 1/2 eps^2 per overlapping pair).
- Struts: inside the central chain, each pair of balls i, j with |i - j| <= 3 is joined by a spring with rest length 1 (the BC chain geometry, s = 1), stiffness 20 times the contact stiffness. Balls of one chain do not repel each other.
- Central chain: 6 parents (9 balls) on the BC helix; the neighbours are copies of the unrelaxed helix.

## Model quantities [derived]
- Fifth sphere of a parent with its four balls at positions p1..p4: largest ball inside the intersection of four unit balls, radius 1 - R, R the smallest enclosing radius of the four centres. At rest, 0.3876.

## Predictions (judged)
- R1 (rest control): with no bath (D large), the relaxed chain equals the starting chain (maximum displacement below 1e-6) and all six fifth spheres are 0.3876 within 0.001.
- R2 (the declared rule: all struts move together): under compression of the bath to D = 1.5, the relaxed strut lengths of the three classes (|i - j| = 1, 2, 3) stay within 5% of each other (maximum relative spread below 0.05). A miss means the three length classes respond differently, so a single common strut length is not what the relaxation produces.
- R3 (layers survive): at D = 1.5 every parent still has a fifth sphere (radius above 0.01) and its radius is below the rest value 0.3876 and above 0.2.
- R4 (symmetry): in the relaxed chain at D = 1.5 the six parents' fifth-sphere radii are equal to within 0.01 for the four interior parents (the two end parents may differ).

## Not tested
Rupture and coalescence (not in this version; ball radii stay 1); non-hexagonal baths; inertial motion; any comparison with data.

## Comparison count
4 judged (R1 to R4). Thresholds fixed. A miss is a null for that prediction, not retuned.

---
# RESULTS (appended 25 Dec 2026). Script: sims/chain_relaxation.py (run A with no argument, run B with argument 41); scan: sims/chain_relaxation_scan.py

## Run A: neighbour chains of 9 balls, as first implemented
R1 pass. R2 to R4: not interpretable. With neighbours the same short length as the central chain, the central chain slid out of the bath along its axis (displacements of 4 to 5 units) with its struts unchanged, so nothing was squeezed. This was a flaw in the setup, not a result; the preregistration said "copies of the unrelaxed helix" without fixing their length. Kept on record.

## Run B (amended setup, same predictions and thresholds): neighbour chains of 41 balls
- R1 **pass**: no bath, maximum displacement 0.0, all six fifth spheres 0.3876.
- R2 **pass**: at D = 1.5 the mean strut lengths of the three classes are 0.9757 (|i - j| = 1), 0.9964 (2), 1.0058 (3); relative spread 3.0%, below the 5% threshold. Note that the classes do not move together in direction: the nearest-neighbour struts shorten by 2.4% while the three-apart struts lengthen by 0.6%. The prediction (spread below 5%) is met, but the reading "all struts move together" is only approximately true: they move by different amounts and in opposite directions.
- R3 **miss**: the fifth spheres are 0.394 to 0.396, larger than the rest value 0.3876, not smaller. My prediction had the wrong sign: squeezing brings the four centres of a parent closer together, which enlarges the region where the four balls overlap (the Sphere Lab had already shown larger fifth spheres under squeeze, 0.390 to 0.392 at squeeze 0.8). Recorded as a miss; the prediction was poorly reasoned.
- R4 **pass**: the four interior parents' fifth spheres agree to 0.0023 (threshold 0.01).
Tally for run B: 3 passes, 1 miss.

## Unscored observation (single minimiser run per spacing, soft contacts)
Scanning the bath spacing: down to D = 1.3 the chain is squeezed in place (common shift about 0.3 along the axis, shape change about 0.13, fifth spheres growing from 0.388 to 0.394 and back to 0.391); at D = 1.25, 1.2 and 1.1 the minimiser finds the chain displaced by 4 to 5 units sideways, struts back to 1, fifth spheres back at 0.388. So between D = 1.3 and 1.25 the chain leaves the bath. Soft overlaps let it pass through the gaps between the neighbour chains, so this may be an artefact of soft contacts and of one starting point; no claim is made that it is a physical expulsion. It would need a hard-core or rupture rule, and repeated random starts, before it means anything.

## Reading
The dynamics are well behaved (the rest state is stable, symmetry is kept, the layers and fifth spheres survive moderate squeeze). The declared rule "all struts move together" holds to a few percent, not exactly. Fifth spheres grow under squeeze up to the point where the chain escapes.
