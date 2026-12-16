# Prereg (Lineage A geometry, Lineage B reading): bar on the centroid, great circle through D and Z, on the 600-cell ring (S3) (15 Dec 2026)

Status: RUN 15 Dec 2026, results at the end. Follows claude/prereg_bar_centroid_3d_2026-12-15.md (flat five-ball pod). Labels: derived / computed / assumed / open.

## Idea (Chris, 15 Dec)
Do the bar-on-the-centroid experiment on the ring. Great circle through D and Z.

## Declared reading (mine; Chris to correct)
- Pod on the ring: five consecutive ring vertices V_k..V_{k+4} on the unit S3 (edge angle 36 degrees, as derived for the 30-ring). D = V_k, A, B, C = V_{k+1}, V_{k+2}, V_{k+3}, Z = V_{k+4}. Two successive cells of the 600-cell share the face ABC and their far vertices D, Z are mirror images across the hyperplane through the origin and ABC.
- Construction for general pod length (used for the sweep): A, B, C unit vectors in R4 with pairwise dot cos(alpha); c = (A+B+C)/|A+B+C|; n a unit vector perpendicular to A, B, C; D = p c + q n, Z = p c - q n with p = cos(alpha) sqrt(3/(1 + 2 cos alpha)), q = sqrt(1 - p^2). The pod length is the edge angle alpha = 36 degrees x L, so L = 1 is the ring itself.
- Centroid G = c (on S3). D, G, Z lie on one great circle, so "a great circle through D and Z" is literal.
- Region R(alpha) = intersection of the five geodesic caps of angular radius 36 degrees (the rest edge, held fixed, as the unit balls were held fixed in the flat case) centred at A, B, C, D, Z.
- Bar = geodesic segment through G with both ends on the boundary of R. Direction u(phi) = cos(phi) d-hat + sin(phi) e(psi) in the tangent space at G (d-hat toward D, e(psi) horizontal), turning uniformly in the plane through D, G, Z. Length l = rho(u) + rho(-u) in degrees along the geodesic.
- Same two circles as the flat run: vertex circle (plane through A) and side circle (parallel to AB).
- Honest scope: the tangent space of S3 at G is 3-dimensional, so the set of Bar directions is the same sphere as in the flat 3D run. The only new ingredient is curvature (and the ring). A genuinely four-dimensional turning (a Bar through the origin of R4, ends the antipodal pair 15 steps apart) is not run.

## Checks (9 comparisons)
- E1 (1, derived): the ring vertices k..k+4 reproduce the mirror construction: D.Z = p^2 - q^2 = 1/2 (angle 60 degrees) and angle(G, D) = angle(G, Z) = 30 degrees exactly, at alpha = 36 degrees. Pass within 1e-6.
- E2 (1, derived): at alpha = 36 degrees the Bar along the D to Z axis is exactly 12 degrees long, 2 x (36 - 30). Flat analogue scaled to the same edge: 0.3670 x 36 = 13.2 degrees; so the curved value is 0.909 of the flat one. Pass within 1e-6 degrees.
- E3 (2): at L = 1 the horizontal-plane Bar lengths are within 10 percent of the flat values scaled to the same edge: 36.0 degrees on the vertex circle and 32.9 degrees on the side circle.
- E4 (2): at L = 1 the pattern of the flat run holds: vertex circle l(phi) monotone from axis to horizontal plane; side circle NOT monotone (maximum before the horizontal plane).
- E5 (1): the L at which the five-cap region closes (p = cos 36 degrees, so D and Z caps meet at G) is within 5 percent of the flat limit sqrt(3/2) = 1.2247 (equivalently alpha within 5 percent of 44.1 degrees).
- E6 (2): at L = 1 the end-speed ratio (fastest over slowest end speed at constant turning rate) is within 20 percent of the flat values 5.45 (vertex circle) and 4.24 (side circle).

## Rules
- Misses recorded, not retuned. L grid fixed now: 1.0, 1.1, 1.2 (reported; scored only where stated above); 1.15 as context.
- No change of cap radius (36 degrees) after the run.
- Honest limits: E1 and E2 are derived on paper before the run (p = sqrt(3)/2 follows from cos 36 = phi/2); the run checks the arithmetic. One reading of "the ring"; not a four-dimensional turning.

## Results (computed, 15 Dec 2026)
Lengths in degrees of arc (rest edge = 36 degrees). Flat values scaled to the same edge in brackets.

| L | circle | l on the D-Z axis | l in the horizontal plane | max l | end-speed ratio |
|---|---|---|---|---|---|
| 1.0 | vertex | 12.000 [13.2] | 36.000 [36.0] | 36.000 | 6.52 [5.45] |
| 1.0 | side | 12.000 [13.2] | 32.779 [32.9] | 32.984 | 5.03 [4.24] |
| 1.1 | vertex | 5.694 | 27.887 | 27.887 | 14.1 |
| 1.1 | side | 5.694 | 28.420 | 28.423 | 13.5 |
| 1.15 | both | 2.504 | 20.135 | 20.135 | 32.7 |
| 1.2 | (empty) | - | - | - | - |

- E1 PASS: on the ring vertices k..k+4, D.Z = 0.5000005 and angle(G, D) = angle(G, Z) = 29.99996 degrees (the 4e-7 residual is the rounding of the radii 0.320426 and 0.947274); the mirror construction gives exactly 0.5 and 30 degrees.
- E2 PASS: axis length 12.000000000 degrees (= 1/30 of a full circle). Curved/flat = 0.909.
- E3 PASS (2 of 2): 36.000 against 36.0 (0 percent); 32.779 against 32.936 (0.5 percent).
- E4 PASS (2 of 2): vertex circle monotone; side circle not monotone, maximum 32.984 at 81.3 degrees from the axis (flat: 80.7).
- E5 PASS: the five-cap region closes at alpha = 42.80 degrees, L = 1.1890, which is 2.9 percent below the flat 1.2247 (inside the 5 percent window).
- E6 PASS, narrowly: 6.52 against 5.45 is +19.6 percent; 5.03 against 4.24 is +18.7 percent (window 20 percent).
- Score 9 of 9 as declared. Counted comparisons: 9 scored, plus the grid points 1.1, 1.15 and 1.2 reported. The informative ones are E3 to E6; E1 and E2 were derived on paper first.
- The grid point L = 1.2 is invalid in the curved case: G lies 36.36 degrees from D and Z, outside the 36-degree caps, so the region is empty (the flat region still exists at 1.2). Recorded as empty, not scored.

## Reading (Lineage B, tentative)
- Curvature barely changes the picture at the ring's own pod length: lengths within 1 percent of the flat ones on the horizontal circle, the axis Bar 9 percent shorter (12 against 13.2 degrees), the same non-monotone side circle, and the closing length 3 percent earlier (1.189 against 1.225).
- The vertex-circle horizontal Bar is exactly 36 degrees = the cap radius, as in flat space the width equals the ball radius (the vertex sits on the boundary and the far end is on its own cap). Derived, not new.
- The axis Bar of exactly 12 degrees equals the ring's b-step (12 degrees per step) and 360/30. I have not tested whether this is more than a coincidence of numbers: the arithmetic is 2(36 - 30) with 30 = arccos(sqrt(3)/2).
- The end-speed ratio is 5 to 6.5 at the ring's pod length, not 4. John's 4x is not reproduced in flat 2D (limit only), flat 3D, or the ring.
- The second declared pod state L = sqrt(2) is out of reach in both flat 3D (limit 1.2247) and the ring (limit 1.189) with five caps.

## Not claimed
- Nothing about a genuinely four-dimensional turning of the Bar, or about the antipodal pair as the Bar (not run). No claim about John's model or the proton.

## Open
- Whether the pod's squeeze to sqrt(2) uses four balls (A, B, C, D) instead of five.
- A true 4D Bar: the antipodal pair (V_k, V_{k+15}) through the origin of R4, with ends on some declared boundary.
- Whether 12 degrees (the axis Bar) means anything in the ring beyond the arithmetic.
