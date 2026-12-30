# Closed ring vs open helix (30 balls each), 30 Dec 2026

Script: `sims/closed_ring_depth.py` (needs `sims/ring_data.json`).

## Exact facts used (600-cell)
- Ring 0 of the 20 Boerdijk-Coxeter rings: 30 vertices, edge 1 (radius phi = 1.618 on S^3).
- Each vertex has 6 in-ring neighbours (steps 1, 2, 3 each way); every 4 consecutive vertices form one tetrahedron cell. Cyclic order recovered and checked.
- Step distances: 1 (steps 1-3), 1.618 (steps 4-5), 1.902 (6), 2.288 (7-8), 2.618 (9), 2.803 (10-11), 3.078 (12-14), 3.236 (15 = antipodal).

## Modelling choice (mine, not derived)
Balls = chordal radius 1 (= edge) around each vertex, depth = number of balls holding a point; heart = 4 consecutive balls; order-5 = 5 consecutive.

## Result (Monte-Carlo, 2e6 / 3e6 points)
| | open helix (R^3, 30 balls) | closed ring (S^3, 30 balls) |
|---|---|---|
| depth >=2 | 56.9% | 72.6% |
| depth >=4 | 16.0% | 24.1% |
| depth >=5 | 6.3% | 8.7% |
| depth >=6 | 1.9% | 2.3% |
| depth >=7 | 0 | 0 |
| heart (4 consecutive) | 11.7% | 16.4% |
| 5 consecutive | 5.6% | 7.7% |
| union | 59.4 s^3 | 58.6% of S^3 |

- Max depth is 6 in both. Order 7 and above does not occur for the 30-balls, in either.
- In the closed ring part of the depth>=4 volume is NOT a consecutive window: balls from across the loop (steps 4, 5, ...) also overlap, since step-4 distance is 1.618 on S^3 vs 1.633 in the flat helix. That is the one structural difference: closing the helix creates extra overlaps between non-neighbours (a wrap-around mesh), which the open helix cannot have.
- Closure itself: flat screw 131.81 deg vs ring step eigen-angles 12 and 132 deg (from the 600-cell). Open helix is the local, flat limit.

Not a preregistered test; no claim.
