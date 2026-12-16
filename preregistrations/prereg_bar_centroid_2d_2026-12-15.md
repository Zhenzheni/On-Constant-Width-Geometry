# Prereg (Lineage A geometry, Lineage B reading): a bar centred on the centroid, ends on the curved boundary, pod length varying (2D first) (15 Dec 2026)

Status: RUN 15 Dec 2026 (2D only), results at the end. 3D and 4D not started. Labels: derived / computed / assumed / open.

## Idea (Chris, 15 Dec)
Put the centre of the Bar at the centroid; it may only rotate by using the curved Reuleaux boundaries; the pod lengthens and shortens too; the Bar follows the most logical path through those dimensions. Look in 2D, then 3D, then maybe 4D.

## Declared reading (mine; Chris to correct)
- Pod length L = side of triangle A, B, C, swept from 1 to sqrt(2) (the two declared pod states). Spheres/discs keep radius s = 1.
- Region K(L) = intersection of the three unit discs centred at A, B, C. At L = 1 this is exactly the Reuleaux triangle; for L > 1 it shrinks and stops being constant width; it exists up to L = sqrt(3) (fork closure).
- Curved boundary = the three arcs of K(L).
- Bar = a segment through the centroid G of ABC with both ends on the boundary of K(L). Its direction phi rotates uniformly. Its length is l(phi) = rho(phi) + rho(phi + pi), where rho is the distance from G to the boundary. So the Bar breathes as it turns. Both ends follow the arcs; nothing else is allowed.
- "Most logical path" = uniform rotation of phi with the ends forced onto the boundary. This is the simplest reading; other readings (fixed length, moving centre) are not run.

## Checks (5 comparisons)
- C1 (derived): at L = 1, rho_max / rho_min = (sqrt3 + 1)/2 = 1.3660 (vertex distance 1/sqrt3 over arc-midpoint distance 1 - 1/sqrt3). Pass if within 0.1 percent.
- C2: at L = 1, the maximum Bar length is exactly 1 (the width; a constant-width body has no longer chord), reached along the three vertex-to-arc axes, and the minimum is between 0.9 and 1.
- C3: l(phi) repeats every 60 degrees at every L (three-fold symmetry plus the Bar having two ends), so the Bar breathes 6 times per full turn.
- C4: the ratio rho_max / rho_min, and the ratio of fastest to slowest end speed at constant turning rate (speed = omega sqrt(rho^2 + rho'^2)), stay below 4 for every L in [1, sqrt2]. Context: John Sefton's "about 4x speed through the centre" (relayed, 29 Nov).
- C5: the mean Bar length decreases steadily as L goes from 1 to sqrt2.

## Rules
- Misses recorded, not retuned. L grid fixed now: 1, 1.1, 1.2, 1.3, sqrt2. No other values scored.
- Honest limit: C1, C3 and C5 are close to analytic; the run gives the numbers and a picture, not a surprise.

## Results (computed, 15 Dec 2026)
| L | rho min | rho max | rho ratio | Bar length min | max | mean | end-speed ratio |
|---|---|---|---|---|---|---|---|
| 1.0 | 0.4226 | 0.5774 | 1.366 | 0.9149 | 1.0000 | 0.9429 | 1.577 |
| 1.1 | 0.3649 | 0.5176 | 1.419 | 0.7965 | 0.8825 | 0.8247 | 1.698 |
| 1.2 | 0.3072 | 0.4536 | 1.477 | 0.6762 | 0.7608 | 0.7038 | 1.846 |
| 1.3 | 0.2494 | 0.3847 | 1.542 | 0.5538 | 0.6341 | 0.5798 | 2.029 |
| sqrt2 | 0.1835 | 0.2989 | 1.629 | 0.4115 | 0.4824 | 0.4342 | 2.303 |

- C1 PASS: 1.3660 against 1.36603.
- C2 PASS: maximum 1.0000 along the three vertex-to-arc axes (30, 90, 150 degrees); minimum 0.9149.
- C3 PASS: 60-degree repeat error 7e-16 at every L. My first check used the wrong sample shift (30 degrees, error 0.085) and was discarded; the 30-degree repeat does not hold. The Bar breathes 6 times per turn.
- C4 PASS: largest rho ratio 1.629 and largest end-speed ratio 2.303 on [1, sqrt2], both under 4.
- C5 PASS: mean length 0.943, 0.825, 0.704, 0.580, 0.434, decreasing.
- Score 5 of 5. Counted comparisons: 5 scored.

Post hoc, not scored, counted as extra looks (7 further values of L, 1.5 to 1.732): the end-speed ratio keeps rising: 2.577 at 1.5, 3.019 at 1.6, 3.696 at 1.7, 3.878 at 1.72, 3.978 at 1.73, 3.998 at 1.732. The rho ratio tends to 2.
- Derived explanation (after the run): as L goes to sqrt(3) the region shrinks to a point and its boundary tends to a straight-sided equilateral triangle centred on G. For a straight side rho = e / cos(theta), end speed = omega e / cos^2(theta), and theta runs to 60 degrees at the corners, so the speed ratio is 1 / cos^2(60) = 4 and rho ratio is 2 (circumradius over inradius).
- So a factor of exactly 4 does appear, but only in the limit L = sqrt(3) (D and Z merge, Bar length tends to 0), and it is the corner-to-side-middle speed ratio of ANY equilateral triangle that a chord rides round, not something specific to URF. At the declared pod states it is 1.58 (L = 1) and 2.30 (L = sqrt2).

## Reading (Lineage B, tentative)
- The Bar breathes by about 8 percent per cycle at L = 1 (0.915 to 1.000), 6 times per turn, and more strongly (ratio 1.6 in rho) as the pod lengthens.
- John's "4x speed" is not reproduced at either declared pod state. It matches only the degenerate limit, and the mapping from his "speed through the centre" to the end-speed here is my reading, not his statement. Do not count this as support.

## Not claimed
- Nothing about 3D or 4D. No claim about John's model or the proton.

## Open
- Whether this is the intended reading of "uses the curved boundaries to rotate".
- 3D: ends on the boundary of the intersection of four unit balls (edge L); the path of the Bar on the sphere of directions must be declared (candidates: a great circle through the D to Z axis; a path through the vertex and edge-midpoint directions). Bar length is then a function on the whole sphere.
- 4D: the 5-cell (or the 600-cell ring neighbourhood) analogue.
