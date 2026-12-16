# 4D chain: declarations (written before any run)
5 Nov 2026. Labels: derived (closed form), computed (to be run), assumed, open.

## Object [assumed reading of "the 4D chain"]
- Same construction one dimension up: n+1 unit-edge simplex vertices (n=2 triangle, 3 tetrahedron, 4 five-cell). Core = intersection of the n+1 unit balls centred on the vertices. Chain = intersections of balls of radius rho = 1 - delta (delta = inward step), shrinking until empty.

## Predictions from closed forms [derived, not yet checked numerically]
1. Collapse radius: rho* = circumradius R_n = sqrt(n/(2(n+1))): 0.5774 (n=2), 0.6124 (n=3), 0.6325 (n=4). Collapse depth 1-rho*: 0.4226, 0.3876, 0.3675 (decreasing in n; limit 1-1/sqrt2 = 0.2929).
2. Interior edge angle at collapse = simplex dihedral arccos(1/n): 60.00, 70.53, 75.52 degrees. General rule: 180 - 2*asin(1/(2 rho)).
3. Apex height of the n-simplex lift: sqrt((n+1)/(2n)): 0.8660, 0.8165, 0.7906.
4. Slice identity: the slice of the 4D shell at fourth coordinate w equals the 3D chain at rho3 = sqrt(rho^2 - w^2), trimmed by the fifth ball of radius sqrt(rho^2-(H-w)^2).
5. Unit core (delta=0) volumes [derived, from literature-free Monte Carlo to check]: no closed prediction declared beyond Reuleaux area (pi - sqrt3)/2 = 0.7048 for n=2 and the n=3 core already computed earlier in the project.

## Method [computed, declared]
- Same Monte Carlo in every dimension: uniform points in a bounding box, 4e6 (2D), 4e6 (3D), 1.2e7 (4D); relative volume = fraction inside all n+1 balls, as a function of delta on a grid of 40 steps from 0 to 0.5.
- Collapse found by minimax: min over x of max_k |x - v_k| (scipy, 30 random starts) should equal R_n within 1e-4.
- Edge angle: at rho just below rho*, angle between the outward normals of two adjacent balls at a boundary point of their intersection.
- Slice identity checked at w = 0.1, 0.2 for rho = 0.8, comparing areas/volumes of both sides within MC error.
- Chart: relative volume vs delta/delta*, three curves.

## Controls and counting
- Positive control: n=2 Reuleaux area at delta=0 must equal 0.7048 within MC error (about 0.001).
- Checks counted: 3 collapse radii, 3 edge angles, 2 slice tests = 8. No numerology: I do not compare the numbers above to physical constants.

## Comparison with the 600-cell thread [open, declared now]
- The 5-cell chain and the S^3 closure (600-cell, BC helix of 30) are different objects. I will test only one concrete thing: the dihedral of the 5-cell, arccos(1/4)=75.52 deg, against the dihedral of the 600-cell's tetrahedral cells (arccos(... ) from the actual 120 quaternion vertices). A match would be a lead; no match closes that route. One comparison, counted.
