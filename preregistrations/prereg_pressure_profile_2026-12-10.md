# Prereg: pressure profile P(r) with a computed sign change and the von Laue check (10 Dec 2026)

Status: preregistered before the run. Lineage B reading. Card rows used: k, s, d = L, other pods push inward, outer radius, pressure law, finite-area floor.

## Declared by Chris (10 Dec)
- k = hbar c / s; s = 0.8414 fm; d = L; inward pressure comes from other pods.
- Radius: "r measured from the helix axis" (his words). He did not say how d maps onto r.
- Outer radius R = sqrt3 s (fork closure).

## My reading, to confirm [assumed]
- r = d (the distance from the axis, in units of s). This is the only map consistent with both of his answers: d runs from 0 to sqrt3 and R = sqrt3.
- Other pods act as one uniform inward pressure P_ext (units k/s^3). A uniform value is my modelling choice, not his.
- The profile is p(r) = P(r) - P_ext, with P(r) from the law with the area floor A_eps = (1/2) r^2 sin(theta) + eps.
- Von Laue condition: the integral of r^2 p(r) from 0 to R is zero. This fixes P_ext = 3 (integral of r^2 P dr) / R^3, so P_ext is computed, not fitted.
- The unfloored law has a logarithmically divergent integral at r -> sqrt3, so the floor is required. Floors declared earlier (10 Dec): eps = 0.0339 and eps = 0.0200 (both computed).

## Target
Zero-crossing radius near 0.6 fm (primary, Burkert et al. 2018); 10% band 0.54 to 0.66 fm. Secondary, post hoc, not a pass: near 0.4 fm (2021 analysis), band 0.36 to 0.44 fm. The measured profile has a positive core and a negative tail, one sign change.

## Predictions (written before the run)
- P1: p(r) has more than one sign change (I expect positive, negative, positive), because P(r) rises again toward closure. A single sign change would be a hit.
- P2: first crossing r1 lies between about 0.4 and 0.6 fm. I estimated about 0.5 fm by hand before this file was written, so it is not a blind prediction.
- P3: r1 inside the primary band 0.54 to 0.66 fm: not predicted either way.

## Counting
Two comparisons on the zero-crossing target (two eps values). Reported with the earlier lobe-tip comparison on this target.

## Rules
Misses recorded, not retuned. The uniform P_ext and r = d are my assumptions and are labelled as such; if Chris corrects either, the test is rerun and counted again.

## Results (run 10 Dec 2026, script /home/claude/cf/prof.py)
| eps | P_ext (k/s^3) | P_ext (Pa) | crossings r (s) | crossings (fm) | signs | von Laue residual |
|---|---|---|---|---|---|---|
| 0.0339 | 5.325 | 3.36e35 | 0.570, 1.612 | 0.479, 1.356 | +, -, + | 2.7e-14 |
| 0.0200 | 6.034 | 3.81e35 | 0.552, 1.623 | 0.465, 1.365 | +, -, + | 4.7e-15 |

- P1: HOLD as predicted: two sign changes, pattern +, -, +. This is a miss against the data, which has one sign change and a negative tail.
- P2: HOLD. First crossing 0.479 and 0.465 fm, between 0.4 and 0.6 fm. My hand estimate was about 0.5 fm.
- P3: MISS. Neither first crossing is inside the primary band 0.54 to 0.66 fm (0.479 is 20% below 0.6 fm; 0.465 is 22% below). Neither is inside the secondary 0.36 to 0.44 fm band either.
- The von Laue condition holds by construction (P_ext was solved to make it hold), so it is a check of the code, not a result.

## Reading [labelled]
- [computed] The model gives a positive core, a negative middle and a positive rim, with the second crossing at about 1.36 fm. The real profile has only the first crossing. The positive rim comes from the area collapsing near closure (floored), and is the same feature the area floor was meant to tame; with a floor it is finite but still large.
- [computed] P_ext comes out at 3.4e35 to 3.8e35 Pa, larger than the central pressure of the rest state (1.7e35 Pa) and than the measured peak (about 1e35 Pa), because the divergent ends carry most of the weight.
- [assumed] The result depends on three choices that are mine: r = d, uniform P_ext, and the floor values. A different inward-pressure shape (for example, concentrated at the rim) could change the crossing count. Chris's declared fact is only "other pods push inward".
- Counts: 2 new comparisons on the zero-crossing target (both miss the primary band); with the lobe-tip comparison earlier that is 3 on this target.
