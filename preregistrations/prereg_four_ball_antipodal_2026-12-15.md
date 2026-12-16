# Prereg: four-ball pod (no Z) and the antipodal 4D bar, 15 Dec 2026

Status: RUN. The prereg below was written before any of these numbers were computed. Results are at the bottom. Misses are recorded, not retuned.

Labels used: derived / computed / assumed / open / null.
Lineage: all of this is Lineage B (Chris's declared bar and pod picture). Nothing goes into Lineage A.

## Part 1. Four-ball variant (A, B, C, D only, no Z)

Declaration (mine, needs Chris's confirmation): the pod is the regular tetrahedron A, B, C, D with edge L. The region is the intersection of the four balls (flat) or four 36 degree caps (ring) centred on A, B, C, D. The bar centre is the centroid of those four points, O4. This is not the face centroid G of ABC. With D alone above G, G leaves the region at h = 1, i.e. L = 1.2247, the same as the five-ball case, so G would not test anything new.

Flat setup: O4 at origin, D = (0,0,R), A,B,C at z = -R/3, lateral radius L/sqrt3, A on the x axis. R = L*sqrt(3/8). Ball radius 1. Reach along unit u from O4 in ball centred P: t = u.P + sqrt((u.P)^2 + 1 - |P|^2); rho(u) = min over the four.
Bar length l(phi) = rho(u) + rho(-u). Two turning planes, both containing the D axis: "vertex circle" (plane through axis and A) and "side circle" (plane through axis, parallel to BC).
End-speed ratio = max/min of sqrt(rho^2 + rho'^2) over the full turn (same definition as the 2D, 3D and ring runs).

Ring setup: S^3, pod built with the same pod() construction at edge alpha = 36 deg * L, so D is also at alpha from A, B, C (regular spherical tetrahedron). Caps radius 36 deg. Centre c4 = normalised mean of A,B,C,D. Axis = tangent of D at c4. Same two circles in the tangent space at c4. Bar = geodesic through c4.

Predictions, flat (H) and ring (R):

- H1 (derived). At L = 1 the axis bar is 1.0000 (to 1e-6). Reason: D lies on the boundary of balls A, B, C at L = 1, and the far end is 1 from D.
- H2 (derived). The region closes at R = 1, i.e. L = sqrt(8/3) = 1.632993. Bar length is positive at L = 1.62 on both circles and the region is empty (O4 outside a ball) at L = 1.64.
- H3 (derived from H2). The declared second pod state L = sqrt2 is reachable: O4 inside the region, bar length positive on both circles.
- H4. Axis bar length is monotone decreasing over L in {1.0, 1.1, 1.2, 1.3, 1.4, sqrt2, 1.5, 1.6}.
- H5a. Vertex circle, L = 1 and L = sqrt2: l(phi) monotone on phi in [0, 90 deg] (as in 3D and ring).
- H5b. Side circle, L = 1: NOT monotone (peak before 90 deg), by analogy with the 3D and ring side circles. Weak prediction, about 50/50.
- H6 (four cases: L = 1, sqrt2 times vertex, side). Null expected: end-speed ratio is NOT within 2% of 4. I have no derivation for any value. If any case lands within 2% of 4, that is a notable result and gets a separate flag.

- R1 (derived). Ring closing: cos(r) = sqrt((1 + 3cos(alpha))/4) with r = 36 deg gives alpha = 57.37 deg, L = 1.5936. Predicted within 1e-3 of that, about 2.4% below the flat 1.6330.
- R2 (derived). At L = 1 the axis bar is 36.000 deg (same reason as H1: D sits on the boundary of the A, B, C caps).
- R3 (four cases). Null expected: ring end-speed ratio not within 2% of 4 at L = 1, sqrt2, vertex and side.
- R4. Ring axis bar (in units of 36 deg) is <= flat axis bar at every L in {1.1, 1.2, 1.3, sqrt2, 1.5}. Counted as one claim.

## Part 2. True 4D antipodal bar

Declaration (mine, needs Chris's confirmation, and this is the weak part of the declaration): the bar is the chord of S^3 from ring vertex V_k to V_{k+15} = -V_k, through the origin of R^4. Its ends sit on the ring. It "turns" as k steps along the ring. No boundary surface is declared, because none was given.

- G1 (derived, already known). V_k + V_{k+15} = 0 within 1e-12 for all 30 values of k.
- G2 (computed, flagged as arithmetic). Half-ring arc length from summed geodesic steps = 540.000 deg (15 steps of 36 deg); whole ring 1080 deg. This is 15 x 36, not independent support for John's 540 degrees, and will not be counted as support whatever it shows.
- G3 (derived from the 600-cell inner-product spectrum). If the ring vertices are 600-cell vertices, all 105 angles between the 15 lines (folded to <= 90 deg) lie in {36, 60, 72, 90} deg within 1e-9. This tests whether the ring really sits inside a 600-cell.
- G4 (derived). No point of the five-cap region has its antipode in the region, since the region's angular diameter is below 180 deg (bound 2 x (30 + 36) = 132 deg). So a bar centred at the origin of R^4 cannot have both ends on that region's boundary. Sample the boundary, expect max pair angle below 132 deg.
- G5 (two cases, Lineage B arithmetic). Relative advance per Disc turn, taking Disc as one of the two ring pieces (3-fold piece 120 deg/step, 5-fold piece 144 deg/step) and Bar as the other. John needs 180 deg relative advance per Disc turn. Expected: neither case is within 1% of 180 (values 72 deg and -120 deg by arithmetic).

## Counting
Part 1: H1, H2, H3, H4, H5a, H5b, H6 x4 = 10; R1, R2, R3 x4, R4 = 7. Part 2: G1, G2, G3, G4, G5 x2 = 6. Total 23 comparisons counted. G2 is arithmetic and will be listed but not used as support.

## Not run
Four-ball variant with the bar through the face centroid G (shown empty at L > 1.2247 by H2's reasoning). A boundary for the antipodal bar. The in-plane AB bar. John's proton pattern.

---

# RESULTS (15 Dec 2026)

Code: /home/claude/fourball.py, fb2.py (scratch, not in the project). Score: 21 of 23 as predicted, 2 misses (H5a, G3 as first run). 23 counted.

## Part 1, flat four-ball (computed)

| L | axis bar | vertex circle: range, speed ratio | side circle: range, speed ratio |
|---|---|---|---|
| 1.0 | 1.000000 | 0.871 to 1.0249, 1.93 | 0.871 to 1.000, 1.85 |
| 1.2 | 0.7413 | 0.611 to 0.7515, 2.49 | 0.611 to 0.7413, 2.34 |
| 1.4 | 0.4457 | 0.338 to 0.4457, 3.61 | 0.338 to 0.4457, 3.30 |
| sqrt2 | 0.4227 | 0.318 to 0.4227, 3.73 | 0.318 to 0.4227, 3.41 |
| 1.5 | 0.2753 | 0.196 to 0.2753, 4.76 | 0.196 to 0.2753, 4.29 |
| 1.62 | 0.0311 | 0.019 to 0.0311, 8.22 | 0.019 to 0.0311, 7.26 |
| 1.64 | region empty | | |

- H1 pass: axis bar 1.000000 at L = 1.
- H2 pass: positive at 1.62 on both circles, empty at 1.64, closing L = 1.632993.
- H3 pass: at L = sqrt2, O4 is inside the region (R = 0.866) and the bar is 0.318 to 0.423 long. So with Z dropped, the declared second pod state is reachable. This is the answer to the open pod-squeeze question for the flat model.
- H4 pass: axis bar 1.000, 0.874, 0.741, 0.599, 0.446, 0.423, 0.275, 0.077, strictly decreasing.
- H5a MISS: vertex-circle l(phi) is not monotone on 0 to 90 deg at L = 1 or sqrt2. At L = 1 it goes 1.000, falls to 0.953 near 20 to 30 deg, rises to a peak of 1.0249 at 54.74 deg, falls to 0.953 near 80 deg and ends at 0.9545 at 90 deg. Recorded, not retuned.
- H5b pass (hit on the weak prediction): the side circle is also non-monotone (ripple, peak near 60 deg at L = 1, 0.9456, after a dip to 0.893). So both circles ripple, with 3-fold structure.
- H6 pass, all four: speed ratios 1.93, 1.85 (L = 1) and 3.73, 3.41 (L = sqrt2). None within 2% of 4. Closest is 3.73, 6.7% below.

Computed observation: for L up to 1.3 the longest bar on the vertex circle is at 54.74 deg, not along the 3-fold axis (L = 1: 1.0249 against 1.0000). 54.74 deg = arccos(1/sqrt3), which is the angle between a 3-fold and a 2-fold axis of a tetrahedron, so I read this as the bar passing through a 2-fold direction. For L of 1.4 and above the axis is the longest.

## Part 1, ring four-cap (computed)

- R1 pass: closing alpha = 57.361 deg, L = 1.59336 (predicted 1.5936, difference 2.4e-4), 2.4% below flat 1.6330. Region empty at L = 1.60.
- R2 pass: axis bar 36.0000 deg at L = 1 (35.999999999999844).
- R3 pass, all four: speed ratios 2.01, 1.92 (L = 1) and 4.217 (vertex), 3.824 (side) at L = sqrt2. None within 2% of 4: 5.4% above and 4.4% below.
- R4 pass: ring axis bar / 36 deg against flat axis bar, 0.8700 vs 0.8743 (1.1), 0.7303 vs 0.7413 (1.2), 0.5784 vs 0.5994 (1.3), 0.3846 vs 0.4227 (sqrt2), 0.2178 vs 0.2753 (1.5). Curved is shorter every time, and the gap grows with L (0.5% to 21%).
- Ring axis bar at L = sqrt2: 13.844 deg. Ring bar range at sqrt2: 10.12 to 13.84 deg.

Post hoc (not counted, not a hit): the speed ratio reaches 4 at L = 1.4418 (flat vertex), 1.4771 (flat side), 1.3951 (ring vertex), 1.4309 (ring side). This is guaranteed by continuity, since the ratio rises from about 1.9 at L = 1 to infinity at closure, so a crossing of 4 exists for any such family. Only a declared state could carry information, and at sqrt2 the two ring circles bracket 4 (4.217 and 3.824), neither equals it. The choice of circle moves the answer by about 10%, so no single "4x" is shown by this model.

## Part 2, antipodal bar (computed)

- G1 pass: max |V_k + V_{k+15}| = 2.7e-15.
- G2 pass, arithmetic only, not support: half-ring arc 540.000 deg, whole ring 1080.000 deg, from exact 36 deg steps. This is 15 x 36 and 30 x 36. It is not independent of John's 540, and I am not counting it for him.
- G3 MISS as first run, pass on the claim. With the 6-digit ring coordinates stored in the project (r1 = 0.320426, r2 = 0.947274, norm error 4e-7) the largest deviation from {36, 60, 72, 90} is 7.2e-5 deg, over the 1e-9 tolerance I set. That is a precision effect, and my tolerance was wrong for those inputs. With r1, r2 solved exactly from the 36 deg step condition (r1 = 0.3204259100854938, r2 = 0.9472735804116375) the deviation is 6.4e-14. Recorded as a miss on the stated tolerance. The claim itself holds: the 105 line-pair angles among the 15 antipodal lines are exactly 36 deg x 45, 60 deg x 30, 72 deg x 15, 90 deg x 15. So the 15 lines are consistent with a subset of 600-cell diagonals.
- G4 pass: the sampled region boundary has a maximum pair angle of 35.92 deg (3000 random directions, so a lower bound, about 36 deg), far below the 132 deg bound and far below 180 deg. Largest angle from G is 20.46 deg. The antipodal bar cannot have both ends on this region's boundary.
- G5 pass, both cases: relative advance per Disc turn is 72 deg (5-fold bar, 3-fold disc) and -120 deg (3-fold bar, 5-fold disc). Neither is 180 deg.

## Reading it (Lineage B, mine)

1. The four-ball pod is the only variant tried so far that lets the pod reach L = sqrt2 with a bar through its centre. Dropping Z therefore matters for the declared squeeze. It does not produce John's 4x at the declared states; the ratio is 3.4 to 4.2 depending on circle and flat or curved.
2. The antipodal bar is a different object from the bar-on-centroid. Its centre is the origin of R^4, its ends are ring vertices, and the region it would have to span is about 36 deg wide against 180 deg between ends. They cannot be the same bar. Which one is meant is Chris's declaration.
3. Along the ring the antipodal bar swaps ends after 15 steps and returns oriented after 30. This is arithmetic from the ring closing at 30, not a new 3:2.

## Open
Which bar Chris means (centroid chord or antipodal diameter, or something else). What boundary the antipodal bar's ends should sit on, if any. Whether the four-ball pod (no Z) is the declared pod. Whether the ripple in l(phi) matters to him. The in-plane AB bar. John's proton pattern when it arrives.
