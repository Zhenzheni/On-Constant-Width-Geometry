# Prereg: frustration pressure against the proton's measured internal pressure (10 Dec 2026)

Status: preregistered before the run. Card rows used: scale k, s, second state, fork d, pressure law (Section 1). Lineage B reading, not Lineage A.

## Declared (all by Chris, 10 Dec, except where marked)
- k = hbar c / s = 234.5 MeV; s = 0.8414 fm [Chris, 10 and 6 Dec]. Pressure unit k/s^3 = 234.5 MeV / (0.8414 fm)^3.
- Second state of the pod: L = sqrt2 s, read as "the same proton under pressure" [Chris, 10 Dec].
- Fork distance d = L [Chris, 10 Dec]. So the pressure state has d = L.
- Rest state L = 1 [assumed by me; Chris did not answer; unconfirmed].
- Pressure law: P(d)/k = [1/sqrt(1 - d^2/4)] / [(1/2) d^2 sin(theta)], theta = 2pi/3 - 2 asin(d/2), with no area floor (eps = 0).
- Unit conversion: 1 MeV/fm^3 = 1.602e32 Pa.

## Target
Central pressure of the free proton, "approximately 10^35 Pa" (Burkert et al., Nature 2018, as quoted in Shanahan and Detmold, arXiv 1810.07589). No uncertainty is quoted there; it is an order-of-magnitude statement. Lattice QCD numbers are shown graphically only and are not used.

## Assignment [assumed]
The measured number belongs to the free proton, so it is compared with the REST state d = L = 1. The squeezed state d = sqrt2 has no measured number in this prereg; its value is reported as a model statement only.

## Tolerance (declared before computing)
Within a factor of 2 of 10^35 Pa, i.e. 0.5e35 to 2e35 Pa.

## Power note (written before the run)
P/k over the middle of the range runs only from 2.40 (soft point) to about 7 (d = 1.63), so |P| in Pa runs from about 1.5e35 to 4.5e35. A factor-2 band catches most of that range. A pass is weak evidence: any proton-sized pressure built from hbar c and s lands near 1e35 by dimensional analysis. A miss would be informative.

## Predictions
- P1: pressure at d = 1 is 2.667 k/s^3, about 1.7e35 Pa, inside the band. (Value taken from the frustration note; the conversion is the new step.)
- P2: pressure at d = sqrt2 is about 6% above the d = 1 value (model statement, no data to compare).
- P3: sign. The law is positive everywhere in (0, sqrt3); the measured profile changes sign (core outward, outer region inward) and integrates to zero. The law cannot reproduce that. Recorded as a qualitative miss, not a number.

## Counting
One comparison on a new target (internal pressure). The earlier proton-mass-radius and proton-f counts are unchanged.

## Rules
Misses recorded, not retuned. No edits to existing docs.

## Results (run 10 Dec 2026, script /home/claude/cf/pp.py)
Disclosure: the 6% in P2 and the rough 1.7e35 in P1 were worked out by hand before this file was written, so they are not blind predictions.

Pressure unit k/s^3 = 393.7 MeV/fm^3 = 6.31e34 Pa.

| d | P/k | Pa | ratio to 1e35 |
|---|---|---|---|
| 1 (rest, L = 1) | 2.667 | 1.68e35 | 1.68 |
| 1.2003 (soft point) | 2.403 | 1.52e35 | 1.52 |
| 1.4142 (squeezed, L = sqrt2) | 2.828 | 1.78e35 | 1.78 |
| 1.63 | 6.917 | 4.36e35 | 4.36 |

- P1: PASS. 1.68e35 Pa is inside the factor-2 band, ratio 1.68.
- P2: HOLD. P(sqrt2)/P(1) = 1.0607, so the squeezed state is 6.1% higher.
- P3: MISS (qualitative). No sign change in the law.

## Reading [labelled]
- [computed] The only non-trivial content of P1 is the factor 1.68; the pass is weak because a factor-2 band covers d from about 1 to 1.65, and dimensional analysis already puts the unit at 6e34 Pa. The tolerance was set before running and not changed.
- [computed] Between d = 1 and d = sqrt2 the pressure is nearly flat (2.667 down to 2.403 at the soft point, then up to 2.828). So the model says squeezing the proton from L = 1 to sqrt2 barely changes its central pressure, about +6%. That is a model statement with no measured counterpart here.
- [assumed] The rest state L = 1 and the assignment of the measured free-proton pressure to it are mine, unconfirmed.
- Counts: 1 new comparison on this target.
