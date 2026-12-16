# Pre-registration: parent as vortex core in a raft (written before running)
12 Nov 2026. New document; nothing existing changed. Labels: derived, computed, assumed, analogical, null, open.

## Role declared by Chris (12 Nov): option 3 - each parent is the vortex core; its membrane shells set a finite interaction range. Vortex signs not stated, so both cases are run.

## Model [assumed]
- 2D. Each parent = unit disc (radius 1, hard core at centre-distance d < 1, overlap shells reach d = 2).
- Pair energy: U(d) = -A(d) + 1000 (1-d)^2 [d<1] + g s_i s_j (-ln d), with A(d) = 2 acos(d/2) - (d/2) sqrt(4-d^2) (lens area of two unit discs, the 2D overlap measure used for the shells), s_i = +/-1 circulation sign, g in units of the overlap strength. Same sign repels, opposite attracts (point-vortex form [cited, recalled]).
- Search: basin hopping, N = 3..13, g in {0, 0.5, 1, 1.5, 2} (same sign); neutral mixed-sign sets at g = 0.5 and 1 (best over sign assignments).
- Control: g = 0 must give the hard-disc maximum contact count floor(3N - sqrt(12N-3)) [derived, Harborth].

## Predictions
- P1 [derived, control]: g = 0 contacts equal 3, 5, 7, 9, 12, 14, 16, 19, 21, 24, 26 for N = 3..13. Pass: all 11.
- P2 [derived]: a same-sign pair has a bound equilibrium only while g^2 = d^2(4 - d^2) has a solution, i.e. g < 2; its separation exceeds 1 once g > sqrt3 = 1.732. Pass: dimer separation = 1.000 for g <= 1.7, > 1 above, no bound dimer at g = 2.
- P3 [assumed, qualitative]: same-sign clusters lose contacts as g rises (fewer contacts at g = 1.5 than g = 0 for N >= 4), and opposite-sign (neutral) sets keep at least the g = 0 contact count.
- No prediction for energies.

Comparison count: 11 + 3 + 2 = 16 (P1 11, P2 3, P3 2). Failure: a miss is recorded as a null, not retuned.

## Amendment 1 (made after the first dimer check, before any cluster result)
- The log interaction has no zero of energy: same-sign pairs lower their energy by flying apart (-g ln d -> -infinity), so an unconfined energy search is meaningless for g > 0. This was found in the dimer check (a global minimum chose separation ~ 2e5). Fixes: (a) P2 is judged on the local minimum started at d = 1 (a force statement: overlap attraction sqrt(4-d^2) against repulsion g/d), with g in {0, 1, 1.7, 1.8, 1.9, 1.99, 2.0, 2.2}; (b) clusters get a harmonic confinement 0.5 k |x|^2 per parent about a fixed origin, k = 0.02 [assumed; stands in for container or rotation, the physical source is not declared]. The P1 control is re-run with the trap on. Comparison count unchanged.

## Results (scripts: scratchpad/vr/vr.py, main.py; basin hopping, 8 starts x 30 hops per case, trap k = 0.02, 2 cores)
- P1 control (g = 0, trap on): contacts 3, 5, 7, 9, 12, 14, 16, 19, 21, 24, 26 for N = 3..13. 11 of 11. PASS (N = 11..13 also match, so the optimizer is adequate at the reduced budget).
- P2, force statement [computed from the pair formula; the optimizer overshot for g >= 1.8, a numerical failure and not a result, so the equilibrium separation was found by scanning the force]: separation 1.000 for g <= 1.7; 1.0158 at 1.75, 1.0622 at 1.8, 1.1728 at 1.9, 1.3417 at 1.99; no stable bound pair at g = 2.0 and 2.2. 3 of 3 PASS.
- P3a: same-sign contacts at g = 1.5 are below g = 0 for 10 of 10 (N = 4..13). PASS, but see the reading: the fall is abrupt, not gradual.
- P3b: neutral mixed-sign sets keep the g = 0 contact count (4, 6, 8, 10, 12 give 5, 9, 14, 19, 24) at g = 0.5 and 1: 5 of 5 PASS. Note the count cannot exceed the hard-disc maximum, so this only shows the opposite signs do not break the raft.
- Same-sign contacts, g = 0 / 0.5 / 1 / 1.5 / 2: N = 7: 12 / 4 / 0 / 0 / 0; N = 13: 26 / 4 / 0 / 0 / 0. Already at g = 0.5 the contact networks are broken; at g >= 1 the global minimum is fully dispersed (0 contacts).

## Reading
- [computed] All 16 comparisons hold, but P3a is partly an artifact of the model: the log term has no energy floor, so the global minimum of a same-sign cluster is set by the trap alone. Estimate for an equilateral triple at g = 1: dispersed energy about -6.0 against contact energy about -3.7. The contact raft survives only as a metastable state (the force check in P2 says each contact pair is individually held for g < sqrt3).
- [derived, within the model] Same-sign vortex cores do NOT form a bubble raft by overlap attraction alone. They need confinement, and then the spacing is set by the confinement rather than by the shells. This is the break I flagged in my reply of 12 Nov, now shown numerically.
- [computed] Neutral (mixed-sign) sets keep the raft: opposite-sign attraction adds cohesion, so a raft of vortex-antivortex cores keeps the contact structure of the g = 0 series.
- [open] The trap k = 0.02 is assumed; the physical confinement is not declared. The result for same-sign depends on it. Also open: signs of the vortices in the real structure, whether the 2D lens overlap is the right 3D shell overlap, and dynamics (vortex-antivortex pairs move, they do not sit still).
