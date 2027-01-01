# Preregistration: bulk rolling raft with a longer drive (1 Jan 2027)

Declared before the run. Follow-up to `prereg_bulk_raft_2026-12-31.md` (P1 miss 2 of 4, P2 miss 0 of 4), whose caveat was that at d = 1.0 most force peaks sat at the end of the window, so the first yield was not reached and yield forces were not fairly compared.

## Model
Identical to `sims/bulk_raft.py` (8 rows of 6 parents, 36 free, placeholder stiffness, periodic in x, breathing d sets the pressure at a fixed box) with: fresh seeds 5, 6, 7, 8 (the first set, 1 to 4, is not reused), u from 0 to 4.4 in steps of 0.05 (two lattice periods), d = 1.2003 and d = 1.0. Script `sims/bulk_raft_long.py`.

## Definitions (declared now)
- Yield event: the first u at which the force F(u) = dE/du falls below 70% of the largest force reached so far (F(u) < 0.7 max F up to that step).
- Yield force: that running maximum at the yield event.

## Definition amendment (made after the first run printed a degenerate event, before any judged result)
The first run of the script above reported a yield event at u = 0 for both d at seed 5: F(0) is a small negative number (about -0.002 to -0.01), the running maximum is that same small number, and F falls below 70% of a negative number immediately. The definition as written is degenerate for near-zero forces. Amendment: a yield event additionally requires the running maximum to be at least 0.05 (about a fifth of the peak forces seen in the first set, 0.24 to 0.42; that value was chosen knowing those numbers). Nothing else changed. The seed 5 line from the unamended run is not used.

## Predictions (declared)
- P1 (yield reached): at d = 1.0 a yield event occurs within the window in at least 3 of the 4 seeds.
- P2 (pressure raises the yield): in the seeds where both d values show a yield event, the yield force at d = 1.2003 is larger than at d = 1.0 in at least 3 of those seeds. If fewer than 3 seeds have yield events at both d, P2 is not judged.

Counted comparisons: 2. A miss is "not supported by this model". Reported without judging: the u at which yield occurs, the slip interface at the first yield, and the number of yield events in the window.

## Not claimed
The prediction in P2 repeats the one that missed 0 of 4 in the first set, because it is the claim of the breathing-pressure model; it is not a prediction from the earlier data. No energy law; placeholder stiffness; one layer.

## Result (1 Jan 2027)
`python3 sims/bulk_raft_long.py <d> <seed>`, seeds 5 to 8, u to 4.4, amended yield definition.
| seed | d = 1.2003: yield u, yield force | d = 1.0: yield u, yield force |
|---|---|---|
| 5 | 1.75, 0.224 | 2.15, 0.373 |
| 6 | 1.90, 0.281 | 2.20, 0.398 |
| 7 | 1.55, 0.225 | 2.05, 0.390 |
| 8 | 2.45, 0.329 | 2.45, 0.451 |

- P1 (yield reached at d = 1.0 in at least 3 of 4 seeds): 4 of 4. **Met.** The longer drive does reach the first yield at d = 1.0 (u of 2.05 to 2.45).
- P2 (yield force larger at d = 1.2003 than at d = 1.0 in at least 3 seeds): 0 of 4 (all four seeds have yields at both d). **Miss.** The yield force is 27 to 42% lower at d = 1.2003 in every seed (ratio 0.60, 0.71, 0.58, 0.73).
- Unscored: the yield comes earlier at d = 1.2003 in three seeds and at the same u in the fourth. In the final state the largest-jump interface carries 100% in two runs (seed 5 at the bottom wall, seed 8 at d = 1.2003 at interface 5) and 50 to 58% in the others, so the strain is often shared between two interfaces rather than localised.
- Reading: **not supported by this model.** With a fair comparison of first-yield forces, more breathing pressure lowers the yield in 8 of 8 seed-pairs counted across both sets (4 earlier peaks and 4 here), so in this model breathing weakens the raft. This is the opposite of the declared model claim (pressure raises the yield). The stiffness is a placeholder, the layer is single, and only one contact law was used; a friction-type law or a cohesion term would be a new declaration. This closes the raft question for now under this model.
