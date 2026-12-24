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
