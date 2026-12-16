# Prereg: can pod volume and surface give f = 4.00 for the proton? (8 Dec 2026)

Status: preregistration written BEFORE any computation; results section added after. New document; nothing existing changed. Labels: stated, assumed, derived, computed, open. Follows claude/prereg_proton_radius_2026-12-06.md and claude/must_reproduce_2026-11-08.md.

## Chris's choices (stated, 8 Dec)
- Output first: the proton mass as f x 234.5 MeV.
- Ingredients allowed: volume and surface only (no fork-law pressure, no quark lengths).

## Setup
- Scale [stated 6 Dec]: s = 0.8414 fm is the proton charge radius; hbar c / s = 234.5 MeV [computed].
- Target [computed]: f = 938.272 / 234.52 = 4.0008. Uncertainty from s (0.8414 +- 0.0019) is about 0.23%.
- Pod [derived earlier]: base side L, apex edge 1. V(L) = (sqrt3/6) L^2 sqrt(1 - L^2/3); surface A(L) = 3 L sqrt(1 - L^2/4). Valid 0 < L < sqrt3.
- No free constants: the only energy per area is hbar c / s^3 and per volume hbar c / s^4, so energy = (a A + b V) x hbar c / s with A, V in units of s. The only freedom left is small multipliers a, b.

## Grammar (fixed now)
f = a A(L) + b V(L), with a, b each in {0, 1/3, 1/2, 1, 2, 3}, not both zero: 35 combinations.

## L rule (fixed now)
Primary: L = 1, the isolated pod with no outside pressure (declared 6 Dec). 35 comparisons.
Secondary, flagged exploratory: L = sqrt2 (the pressure-energy and volume maximum from 3 Dec). 35 more comparisons. At L = sqrt2, A = 3 and V = 1/3 exactly, both rational, so integer multipliers give integer values easily; a hit there is a property of the grammar, not evidence.

## Tolerance and null
- Match: f within 0.5% of 4.0008 (window 3.981 to 4.021).
- Null: draw L uniform in [sqrt3/2, sqrt3] (the domain where both fork readings are defined), 20,000 trials; count matches over the same 35 combinations. This gives the expected hits for one L at random.

## Predictions (declared)
- P1: at L = 1 the number of matches is zero or inside the null's central 95%. Any match must come with a physical reading of a and b before it counts for anything.
- P2: at L = sqrt2 a hit appears among the 35 (because A = 3, V = 1/3 are rational), and it carries no weight.

## Count
70 comparisons if both L values run, added to the 11 already counted on the proton-radius target.

## Not claimed
Nothing about the proton. This asks only whether the proposed ingredients can reach 4 without tuning.

## Results (8 Dec 2026, script fvs.py, seed 1, 20,000 null trials) [computed]
- L = 1: V = 0.2357, A = 2.5981. Hits among the 35: none.
- L = sqrt2: V = 1/3, A = 3. One hit: a = 1, b = 3, f = A + 3V = 3 + 1 = 4.000 (0.02% from the target).
- Null (random L in [0.866, 1.732]): mean 0.133 hits per L, P(at least one) = 0.133, maximum 1.

Scoring: P1 met (zero hits at the declared L = 1; that is a null for the declared rule). P2 met (the hit at sqrt2 appeared, as predicted, because A and V are rational there).

Reading: under the declared rule (isolated pod, L = 1) volume and surface with small multipliers do not reach 4. The only hit is at the exploratory L = sqrt2, where the exact 4 comes from A = 3 and V = 1/3 being integers and fractions; the multiplier 3 on V has no physical reading, and L = sqrt2 is the pod under maximum squeeze, not an isolated proton. Recorded as a null for the declared rule and a flagged coincidence at sqrt2. Not retuned.
