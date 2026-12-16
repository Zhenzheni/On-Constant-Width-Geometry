# Prereg: finite-area regularisation of the frustration pressure (10 Dec 2026)

Status: preregistered BEFORE running. Exploration of Chris's principle (10 Dec): nothing reduces to zero except as an observer's instant. No measured quantity is compared, so no entry is added to the comparison count (stays 83 on the proton f target).

## Question
The pressure law P(d)/k = F(d)/A(d), with F = 1/sqrt(1 - d^2/4) and A = (1/2) d^2 sin(theta), theta = 2pi/3 - 2 asin(d/2) (s = 1), diverges at d -> 0 and d -> sqrt(3) only because A -> 0. What happens if A has a floor?

## Declared definition [assumed]
A_eps(d) = (1/2) d^2 sin(theta) + eps, eps > 0, in units of s^2. The floor is a single free parameter. No value is selected by this test.

## Candidate eps values, fixed now from existing project lengths [assumed, chosen before the run]
- eps1 = 0.184^2 = 0.0339 (lift bulge 0.184 s, squared)
- eps2 = (sqrt(2)/10)^2 = 0.0200 (inner-path radius s*sqrt(2)/10, squared)
Sensitivity grid: eps in {0.001, 0.003, 0.01, 0.02, 0.0339, 0.05, 0.1}.

## Quantities
Soft point d*(eps) = interior minimiser of |P| on (0, sqrt(3)); |P|min; P(0) = 1/eps; P(sqrt(3)) = 2/eps.

## Predictions (written before running)
- P1: P is finite on [0, sqrt(3)] for every eps in the grid, with P(0) = 1/eps and P(sqrt(3)) = 2/eps exactly (closed form, so this is a check of the code, not a finding).
- P2: |P| still has a single interior minimum for every eps in the grid up to 0.0339.
- P3: for eps1 and eps2 the soft point moves by less than 0.05 in d (from 1.2003) and |P|min changes by less than 10%.
- P4: the eps needed to move d* by 1% or more is reported, not predicted.

## Rules
Results appended below; misses recorded, not retuned. This does not choose eps and does not replace the area A = (1/2) d^2 sin(theta) in the project notes. No edits to existing docs.

## Results (run 10 Dec 2026, script /home/claude/cf/fa.py, grid of 400,001 points)
Baseline eps = 0 reproduces d* = 1.20030, |P|min = 2.4030.

| eps | d* | shift | |P|min | change | P(0) | P(sqrt3) | interior minima |
|---|---|---|---|---|---|---|---|
| 0.001 | 1.2001 | -0.0002 | 2.3984 | -0.19% | 1000 | 2000 | 1 |
| 0.003 | 1.1998 | -0.0005 | 2.3892 | -0.57% | 333.3 | 666.7 | 1 |
| 0.01 | 1.1987 | -0.0016 | 2.3576 | -1.89% | 100 | 200 | 1 |
| 0.02 (eps2) | 1.1972 | -0.0031 | 2.3139 | -3.71% | 50 | 100 | 1 |
| 0.0339 (eps1) | 1.1950 | -0.0053 | 2.2558 | -6.13% | 29.5 | 59.0 | 1 |
| 0.05 | 1.1925 | -0.0078 | 2.1919 | -8.78% | 20 | 40 | 1 |
| 0.1 | 1.1847 | -0.0156 | 2.0144 | -16.17% | 10 | 20 | 1 |

- P1: HOLD (code check; closed-form end values reproduced).
- P2: HOLD (one interior minimum at every eps tested).
- P3: HOLD. eps1 and eps2 shift d* by 0.0053 and 0.0031 (limit 0.05) and |P|min by 6.1% and 3.7% (limit 10%).
- P4: d* moves by 1% (about 0.012) at eps of roughly 0.08, by linear interpolation between the 0.05 and 0.1 rows. The shift is downward, so the soft point drifts toward the tetrahedron point d = 1, never past 1.2003 upward.

## Reading [labelled]
- [derived] A floor on the area removes both divergences and leaves the interior structure almost unchanged: a single soft point near 1.20, with only the ends capped.
- [assumed] eps is still free. The two candidates were chosen from existing lengths and are not derived. The soft point is insensitive to eps, so eps does not matter for the soft point, but it sets the whole end-value (P(0) = 1/eps, P(sqrt3) = 2/eps), so any test that uses the ends is entirely eps-dependent.
- Not tested: the proton-f depths from the 8 Dec pressure test were not recomputed with the floor.
