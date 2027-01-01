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
