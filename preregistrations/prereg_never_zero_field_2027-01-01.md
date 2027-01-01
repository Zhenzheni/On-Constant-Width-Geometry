# Preregistration: does the field stay above zero inside a connected group? (1 Jan 2027)

Declared before the run.

## Claim being tested (Chris, 29 Dec)
A single parent's EM extent ends at its membrane, so the field is zero at the edge; with many parents the extents overlap and the field never reaches zero inside a connected group.

## Field model [falloff shape is MY DEFAULT, not declared by Chris]
- One parent = four consecutive unit balls of the BC helix (screw 131.81 deg, radius 3 sqrt(3)/10 s, rise s/sqrt(10), edge s = 1). Along any ray from the parent's centroid the heart ends at r_h (first exit from any of the four balls) and the membrane ends at r_m (last exit).
- Field of one parent at a point at distance t from the centroid along that ray: f = 1 for t <= r_h (heart to skin: strong nuclear), falling linearly to 0 at t = r_m (skin to membrane edge: EM), and 0 beyond. Chris said the field falls off from the skin and ends at the membrane edge; linear is the default I offered and he has not chosen a shape. Coulomb 1/r^2 is not run.
- Group field F(p) = sum of f over the parents of a chain of N parents (N + 3 balls).

## Measurement
For N = 1, 3, 6, 10: a cylinder around the helix axis, radius rho, over the middle third of the rise of the chain (for N = 1 over the parent's own rise), sampled on a dense grid. rho* = the smallest rho on a grid of step 0.05 s (0.05 to 2.0) at which min F over the cylinder falls below 0.05 (5% of the core value of one parent).

## Predictions (declared)
- P1: for N = 3, 6 and 10, min F over the cylinder of radius 0.8 s is above 0.05 (the field does not reach zero inside the group).
- P2: rho*(N = 6) exceeds rho*(N = 1) by at least 0.05 s (the overlap of many parents keeps the field up farther out).

Counted comparisons: 2 (P1 counted once for the three N). A miss is "not supported by this definition/test".

## Not claimed
The falloff shape is a default, so any result is about linear falloff only. No energy law. Field is a scalar weight, not a physical field strength.

## Result (1 Jan)
`python3 sims/never_zero_field.py` (linear falloff default).
| N | min F in cylinder rho = 0.8 | rho* (first rho with min F < 0.05) | min F at rho = 1.0 |
|---|---|---|---|
| 1 | 0.357 | 1.05 | 0.088 |
| 3 | 1.175 | 1.10 | 0.360 |
| 6 | 1.865 | 1.10 | 0.559 |
| 10 | 2.149 | 1.10 | 0.607 |

- P1 (min F above 0.05 at rho = 0.8 for N = 3, 6, 10): **met** (1.18, 1.87, 2.15).
- P2 (rho*(6) at least 0.05 above rho*(1)): **met**, but only by one grid step (1.10 against 1.05), which is the resolution of the test.
- Reading, with the weakness stated: P1 does not separate the group from a single parent, because N = 1 is also above 0.05 at rho = 0.8 (0.357). Inside the union the linear field is positive for one parent as well. What grows with N is the field level inside (about 0.36, 1.2, 1.9, 2.1 at rho = 0.8 and 0.09, 0.36, 0.56, 0.61 at rho = 1.0), and the field at the group's edge still goes to zero at about the same radius (1.05 to 1.10 s from the axis for every N): adding parents extends the group along the axis but not outward, so the group has a definite edge at the union of the membranes. So the statement "never zero inside a connected group" holds here, but it holds inside one parent too; what differs with many parents is that the field is larger and smoother inside, not that the zero at the outside disappears. Under linear falloff only; Coulomb falloff would not reach zero anywhere and would make the claim empty. Not a test of nature.
