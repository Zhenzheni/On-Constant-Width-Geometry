# Preregistration: never-zero field with the depth profile "C" (1 Jan 2027)

Declared before the run. Follow-up to `prereg_never_zero_field_2027-01-01.md` (linear profile, both predictions met, but a single parent also passed P1).

## Profile C (offered by me, chosen by Chris: "try C")
Field of one parent at a point = (number of that parent's four unit balls containing the point) / 4. No free parameter. Along the symmetry axes this is 1.0 to the heart edge, then 0.25 (vertex), 0.5 (edge) or 0.75 (face) out to the membrane, then 0. Group field F = sum over the N parents of a BC chain (N + 3 balls, parent i uses balls i to i + 3). Same geometry, cylinder and sampling as `sims/never_zero_field.py`; script `sims/never_zero_field_C.py`.

## Predictions (declared)
- P1: for N = 3, 6, 10, the minimum of F over the cylinder of radius 0.8 s (middle third of the rise) is above 0.05.
- P2: rho*(N = 6) exceeds rho*(N = 1) by at least 0.05 s, where rho* is the first cylinder radius (grid 0.05 to 2.0 in steps of 0.05) at which min F falls below 0.05.
- P3: for N = 1, the minimum of F over the cylinder of radius 0.8 s is at least 0.25 (every point there lies inside at least one of the parent's balls).

Counted comparisons: 3. Misses are "not supported by this definition/test". Reported without judging: the field level profile along rho for each N.

## Not claimed
This is a scalar weight built from overlap depth, not a field strength; no energy law; the profile is one of several candidates (linear was the other).

## Result (1 Jan)
`python3 sims/never_zero_field_C.py`.
| N | min F at rho = 0.8 | rho* | min F at rho = 1.0 | min F at rho = 1.2 |
|---|---|---|---|---|
| 1 | 0.250 | 1.10 | 0.250 | 0.000 |
| 3 | 0.750 | 1.10 | 0.500 | 0.000 |
| 6 | 1.000 | 1.10 | 0.750 | 0.000 |
| 10 | 1.000 | 1.10 | 1.000 | 0.000 |

Mean field by radial band (0 to 1.4 s, bands of 0.2 s): N = 1: 1.00, 0.98, 0.77, 0.55, 0.42, 0.31, 0.19; N = 6: 4.52, 4.25, 3.35, 2.42, 1.82, 1.27, 0.71.
- P1 (min F above 0.05 at rho = 0.8 for N = 3, 6, 10): **met** (0.75, 1.0, 1.0).
- P2 (rho*(6) at least 0.05 above rho*(1)): **miss** (1.10 and 1.10). The zero stays at the same radius for every N.
- P3 (N = 1 min F at rho = 0.8 at least 0.25): **met** (exactly 0.250).
- Reading: with profile C the single parent's field floor is the 0.25 tail, the group's floor rises with the chain (0.25, 0.75, 1.0 at rho = 0.8 for N = 1, 3, 6, and at rho = 1.0 it is 0.25, 0.5, 0.75, 1.0 for N = 1, 3, 6, 10): overlap of the tails lifts the field in steps, and the field is above zero everywhere inside the union of membranes for every N, including one parent. What many parents do not do is move the zero outward: the outer edge of the field is still at about 1.1 to 1.2 s from the axis for every N, so the group has a definite edge just as a single parent does. So "never zero" holds inside the union for one parent too under both profiles; the difference many parents make is a higher floor, not the disappearance of the outside zero. Scalar weight from overlap depth, not a field strength; the profile is one of several candidates.
