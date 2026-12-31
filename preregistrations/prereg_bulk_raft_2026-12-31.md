# Preregistration: bulk rolling raft, several seeds (31 Dec 2026)

Declared before the run. Follows the two-free-row rolling raft (`prereg_rolling_raft_2026-12-31.md`: P1 miss, P3 miss, P2 not meaningful), whose caveats were one seed, two free rows and a displacement equal to one lattice period.

## Model [placeholder stiffness, not derived]
As in `sims/rolling_raft_flow.py`, with: 8 rows of 6 parents (48 bodies; 36 free in 6 interior rows, bottom row fixed, top row driven in x with free orientations), chain spacing 2.2 s, periodic in x (width 13.2 s), z = 0. Breathing d sets the pressure at fixed box: d = 1.2003 (judged) and d = 1.0 (baseline for P2). Four random orientation seeds: 1, 2, 3, 4. u from 0 to 2.2 in steps of 0.05, quasi-static relaxation from the previous step, exact gradients (jax).

## Predictions (declared)
- P1 (bulk slip): at d = 1.2003 and u = 2.2, the interface with the largest jump is neither the bottom wall interface (0) nor the top wall interface (6) in at least 3 of the 4 seeds.
- P2 (pressure raises the yield): the peak of the force F(u) = dE/du over 0 <= u <= 2.2 is larger at d = 1.2003 than at d = 1.0 in at least 3 of the 4 seeds.

Counted comparisons: 2. A miss is "not supported by this model". Reported without judging: the force curves, the number of stick-slip events, and the mean peak force.

## Not claimed
No energy law and no real-raft comparison; one layer; stiffness is a placeholder; the periodic width and the driven displacement are chosen, not derived.

## Result (31 Dec)
`python3 sims/bulk_raft.py <d> <seed>`, 8 runs (d = 1.2003 and 1.0, seeds 1 to 4). Stored energy at u = 0: 12.8 to 13.0 at d = 1.2003 against 9.0 to 9.1 at d = 1.0.

| seed | d = 1.2003: peak F (u), slip interface, largest share, drops | d = 1.0: peak F (u), slip interface, largest share, drops |
|---|---|---|
| 1 | 0.274 (2.00), 1, 25%, 0 | 0.420 (2.20), 1, 20%, 0 |
| 2 | 0.243 (1.75), 4, 97%, 1 | 0.425 (2.20), 5, 18%, 0 |
| 3 | 0.281 (2.05), 0, 20%, 0 | 0.406 (2.10), 0, 101%, 1 |
| 4 | 0.254 (1.85), 6, 99%, 1 | 0.425 (2.20), 6, 16%, 0 |

- P1 (largest jump not at a wall interface in at least 3 of 4 seeds at d = 1.2003): 2 of 4 (seeds 1 and 2). **Miss.** Note that in seed 1 the largest interface carries only 25%, so the strain is spread; only seed 2 shows a localised bulk slip (97% at interface 4).
- P2 (peak force larger at d = 1.2003 than at d = 1.0 in at least 3 of 4 seeds): 0 of 4. **Miss.** The peak is lower at d = 1.2003 in every seed.
- Undeclared observations (not judged): at d = 1.0 most peaks sit at the end of the window (u of about 2.2), so the first yield is not reached there; at d = 1.2003 three seeds drop within the window (u of 1.75 to 2.05). More breathing pressure stores about 43% more energy and yields sooner at a lower peak force, and the slip localises at a wall interface in 2 of 4 seeds at d = 1.2003 and 1 of 4 at d = 1.0. Seed-to-seed variation is large.
- Reading: not supported by this model. Bulk slip appears in 1 of 4 seeds at d = 1.2003 (a localised band away from the walls) and the other seeds spread the strain or slip at a wall. No sign that breathing pressure stiffens the raft; in this model it weakens it. The window ends before the first yield at d = 1.0, so a longer drive would be needed to compare yield forces fairly; that would be a new preregistration. Placeholder stiffness, one layer, chosen periodic width.
