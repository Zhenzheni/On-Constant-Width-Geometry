# Preregistration and results: packed core threshold (13 Dec 2026)
New doc; no existing doc changed. Labels: computed / null / open.

## Question
In the seven-chain assembly the sim's core mesh is not reproduced by the single-chain rule "ball count >= 6". Which rule reproduces the sim's own packed meshes?

## Preregistered (before the run)
Candidates: R1 absolute count over all 112 unit balls, N = 6..19 (14 comparisons); R2 central chain's own count >= 6 (1 comparison). Metric: IoU against the voxelised packed core mesh, pass at 0.80. P1: R2 passes. P2: no absolute N passes. Observation noted before the run: packed core volume 0.429 looked like one chain's core (not blind).

## Result 1: the preregistered metric was invalid (my mistake, recorded)
The packed core mesh is an open surface (a ring-shaped outline in every slice, bbox x -1.46..1.48, outer radius about 1.4 s), not a closed solid. Ray-parity voxelisation therefore gives meaningless volumes (6.57 s^3 on the grid). The IoU numbers as run: R2 0.0, best R1 0.257 at N = 8. These cannot be read as pass or miss; P1 and P2 are NOT evaluated. The 0.429 volume in shell_stats.json is not the packed core's volume. This repeats the open-mesh mistake already recorded in the density rebuild.

## Result 2: iso-level of each mesh (amended metric, post hoc, computed)
At every mesh vertex, count unit balls (all vertices of the relevant chains) at the point nudged 0.02 s along six axes. The level is where the count steps from n-1 (outside) to n (inside).

| Layer | Single chain | Packed (7 chains) |
| --- | --- | --- |
| skin | >= 2 (1 to 2) | >= 2 (1 to 2) |
| mid | >= 4 (3 to 4) | >= 5 (4 to 5) |
| core | >= 6 (5 to 6) | >= 8 (7 to 8) |

Shifts: skin +0, mid +1, core +2. Most vertices straddle the stated step; a minority sit one level off, so the meshes are close to, not exactly, count iso-surfaces. The earlier line "mid about >= 4 in the packed assembly" is corrected to >= 5.

## Result 3: neighbour hypothesis (post hoc) is a null
Idea: the packed shift is the extra count the six neighbour chains add at each layer. Neighbour-only count at the single-chain surface vertices: core mean 9.3, mid 8.7, skin 7.8. That is about 8 to 9 everywhere, not +2, +1, +0. Hypothesis fails.

## Also seen
Packed max count is 19 against 7 for one chain. Fractions of the maximum do not match either: single 6/7, 4/7, 2/7 = 0.86, 0.57, 0.29; packed 8/19, 5/19, 2/19 = 0.42, 0.26, 0.11.

## Comparisons counted
15 (preregistered, invalid metric) + 3 layers x 2 for iso-levels (descriptive) + 1 neighbour hypothesis.

## Status
The packed thresholds 8 / 5 / 2 are observed values of the sim, with no derivation. The sim file stores only precomputed meshes, so the rule that produced them is not in its source. Open: ask the sim's authors how the packed levels were chosen.

## Not claimed
Nothing here is about physics; it only fixes what the existing packed meshes are.
