# Prereg (Lineage A geometry, Lineage B reading): bar on the centroid in 3D, turning on a great circle through D and Z (15 Dec 2026)

Status: RUN 15 Dec 2026, results at the end. Follows claude/prereg_bar_centroid_2d_2026-12-15.md. 4D not started. Labels: derived / computed / assumed / open.

## Idea (Chris, 15 Dec)
Bar centred on the centroid, using only the curved boundaries to rotate, pod length varying; in 3D the Bar follows a great circle through D and Z.

## Declared reading (mine; Chris to correct)
- Points: A, B, C in the plane z = 0 with side L, centroid G at the origin; D = (0, 0, +h) and Z = (0, 0, -h) with h = L sqrt(2/3) (regular tetrahedron ABCD with edge L, and its mirror Z). G is both the centroid of ABC and the D to Z midpoint.
- Region R(L) = intersection of the five unit balls centred at A, B, C, D, Z. The curved boundary = the ball surfaces.
- Bar = segment through G with both ends on the boundary of R(L). Direction u(phi) = cos(phi) z-hat + sin(phi) e(psi), e(psi) = (cos psi, sin psi, 0), phi measured from the D direction. The Bar therefore turns in a vertical plane that contains the D to Z axis (a great circle of directions through D and Z), starting along D, passing through the horizontal, and arriving along Z. Uniform turning rate.
- Two inequivalent great circles through D and Z, both run: psi = vertex circle (plane contains A, or equivalently the vertex-to-arc axis of the 2D triangle) and psi = side circle (plane perpendicular to that, parallel to a side).
- Length l(phi) = rho(phi) + rho(phi + pi), rho = distance from G to the boundary along u.

## Checks (7 comparisons)
- D1 (derived): at L = 1 the Bar along the D to Z axis has length 2(1 - sqrt(2/3)) = 0.3670 (each end on the far ball: ball Z reaches 1 - 0.8165 = 0.1835 above G). Pass within 0.1 percent. Note: 0.1835 is the same number as the project's face bulge 0.184 s; same arithmetic, not a new finding.
- D2 (2 comparisons): at L = 1 the Bar lying in the plane z = 0 has the 2D lengths: 1.0000 on the vertex circle and 0.9149 on the side circle. Pass within 0.1 percent each.
- D3 (2 comparisons, one per circle): at L = 1, l(phi) has a single minimum at the D to Z axis (phi = 0 and pi) and a single maximum in the horizontal plane (phi = 90 deg), monotone in between. Pass if true on a 1-degree grid.
- D4 (derived, 1 comparison): the axis length 2(1 - L sqrt(2/3)) reaches zero at L = sqrt(3/2) = 1.2247, so the region R(L) is empty beyond that and the declared second pod state L = sqrt(2) is not reachable with five unit balls. Pass if the computed emptiness limit is within 0.5 percent of 1.2247.
- D5 (1 comparison): the ratio of fastest to slowest end speed at constant turning rate (speed = omega sqrt(rho^2 + rho'^2)) stays below 4 for L in {1.0, 1.1, 1.2} on both circles. Context: Sefton's relayed 4x.

## Rules
- Misses recorded, not retuned. L grid fixed now: 1.0, 1.1, 1.2 (scored); 1.15 and 1.22 reported as context.
- Also reported, not scored: which ball (A/B/C or D/Z) each end rides along the circle.
- Honest limits: D1, D2 and D4 are close to analytic. One great-circle family only; the path is Chris's to choose and this is one reading.

## Results (computed, 15 Dec 2026)
Bar length l and end-speed ratio (fastest / slowest end speed over the circle):

| L | circle | l on the D-Z axis | l in the horizontal plane | max l | end-speed ratio |
|---|---|---|---|---|---|
| 1.0 | vertex | 0.3670 | 1.0000 | 1.0000 | 5.45 |
| 1.0 | side | 0.3670 | 0.9149 | 0.9211 | 4.24 |
| 1.1 | vertex | 0.2037 | 0.8046 | 0.8046 | 9.81 |
| 1.1 | side | 0.2037 | 0.7965 | 0.7970 | 8.85 |
| 1.15 | vertex | 0.1221 | 0.6800 | 0.6800 | 16.4 |
| 1.15 | side | 0.1221 | 0.6880 | 0.6880 | 16.4 |
| 1.2 | both | 0.0404 | 0.4000 | 0.4000 | 49.5 |
| 1.22 | both | 0.0077 | 0.1759 | 0.1759 | 258 |

- D1 PASS: 0.3670 against 0.36701.
- D2 PASS (2 of 2): 1.0000 on the vertex circle, 0.9149 on the side circle.
- D3: vertex circle PASS (single minimum on the axis, single maximum in the horizontal plane, monotone between). Side circle MISS: the maximum is 0.9211 at phi = 80.7 degrees, not 90, so l is not monotone (the horizontal value is 0.9149).
- D4 PASS: the axis length reaches zero at L = 1.224744 (target 1.224745). The five-ball region is empty beyond 1.2247, so L = sqrt(2) is not reachable in this reading.
- D5 MISS: the end-speed ratio is 5.45 (vertex) and 4.24 (side) already at L = 1, and rises sharply with L (9.8, 49.5 at 1.2). It is not close to 4 at any scored L.
- Score 5 of 7. Counted comparisons: 7 scored, plus 1.15 and 1.22 as context values (not scored, counted as looks).

Which ball the first end rides at L = 1 (not scored): on the vertex circle it rides the Z ball from phi = 0 to 90 degrees, then ball A (the 2D arcs); the other end rides D then B/C, so the Bar uses the D and Z caps near the axis and the A/B/C arcs near the horizontal plane. On the side circle the switch from the Z ball to ball A happens at 80.7 degrees.

Post hoc (not scored): from about L = 1.15 to 1.2 the A, B, C balls stop binding and the region is the lens made by the D and Z balls alone (half-length 1 - h on the axis, radius sqrt(1 - h^2) in the plane); the two circles then give identical lengths (0.4000 at L = 1.2).

## Reading (Lineage B, tentative)
- On the declared great circle the Bar breathes strongly: 0.37 to 1.0 at L = 1, much more than in 2D (0.915 to 1.0). The ends ride the D and Z caps near the axis and the three arcs near the plane.
- The end-speed ratio is 4.2 to 5.4 at L = 1, not 4. Together with the 2D result, John's 4x is not reproduced by either dimension at the declared rest length; the 2D limit L = sqrt(3) gave exactly 4 only as a degenerate case.
- The five-ball region closes at L = 1.2247 = sqrt(3/2), where the D and Z balls touch at G. The second declared state L = sqrt(2) lies beyond it. With four balls (no Z) the region exists to sqrt(8/3) = 1.633; that variant is not run.

## Not claimed
- Nothing about 4D or about John's model. The path is one reading of "a great circle through D and Z".

## Open
- Whether the Bar should include Z in the ball set (five balls) or whether the pod's squeeze to L = sqrt(2) uses four.
- 4D analogue (the 5-cell, or a neighbourhood of the 600-cell ring).
