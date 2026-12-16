# Membrane field as shell overlap: design declarations (written before any run)
8 Nov 2026. Labels: stated (Chris), assumed, computed, open.

## Roles [stated by Chris, 8 Nov]
- The membrane is an EM-like field effect outside the heart and skin; finite extent; directly coupled to and controlled by the heart.
- Two readings: a single shell is the control; adding more shells creates overlap, which changes the effect.

## Design [assumed reading]
- Shell = unit ball (radius s = 1) centred on a heart/lift point. Control: n = 1. Test: n = 2, 3, 4 balls on the vertices of a unit-edge simplex (2 points, triangle, tetrahedron).
- Field value at a point = overlap count N(x) (number of balls containing x). Effect of overlap = N - 1 where N >= 1 (so the control has zero effect by construction; the single-shell field itself is the baseline).

## Measures, declared now [computed]
- V(N >= k) for k = 1..n; excess I(n) = integral of (N-1)+ dV = n V_ball - V_union, with V_ball = 4 pi / 3 = 4.18879.
- Exact checks: I(2) = lens volume 5 pi / 12 = 1.30900; V(N = 4) for n = 4 equals the core volume 0.4211 (earlier run).
- Prediction: I(n) increases with n; fraction of union with N >= 2 increases with n. No other predictions.
- No physical number is compared (role for the target is not declared). 0 comparisons against nature.

## Result (appended after the run; Monte Carlo, 6e6 points, error about 0.01 to 0.02 in volumes)
| n | V_union | V(N>=2) | V(N>=3) | V(N=4) | excess I(n) = sum of V(N>=k), k>=2 | share of union with N>=2 | mean N in union |
|---|---|---|---|---|---|---|---|
| 1 (control) | 4.19 | 0 | 0 | 0 | 0 | 0% | 1.00 |
| 2 | 7.09 | 1.312 | 0 | 0 | 1.31 | 18.5% | 1.19 |
| 3 | 9.31 | 2.583 | 0.675 | 0 | 3.26 | 27.7% | 1.35 |
| 4 | 11.14 | 3.737 | 1.416 | 0.424 | 5.58 | 33.5% | 1.50 |
Checks: n = 2 lens 1.312 against exact 1.309; core volume V(N=4) 0.424 against earlier 0.4211 (agree within MC error). The direct n V_ball - V_union estimate is noisier (1.29 for n = 2) because it is a difference of large numbers; the sums above are used instead.
Predictions held, but both are trivially true (adding a ball adds overlap). The non-trivial computed observation: the marginal excess per added shell grows, 1.31, 1.95, 2.32 (the second and third shell add more than the first pair).
Not done: no functional form beyond N - 1, and no physical target. 0 comparisons against nature.

## Addendum (8 Nov): bubble-raft reading, declared before the run
- Chris: "like bubble rafting". Reading [assumed]: each heart point is a bubble centre; bubbles of diameter s touch when centres are s apart (the unit-edge construction); the shell of radius s around each centre is the finite-range field. The overlap count N is the number of shells covering a point.
- Test (2D, pure geometry): hex clusters of n = 1, 3, 7, 19, 37, 61, 91, 127 centres at spacing 1, shells radius 1. Excess per site e(n) = (n*pi - union area)/n.
- Bulk value [derived]: e(inf) = pi - sqrt3/2 = 2.2756 (union area per site is the hex cell area, sqrt3/2; mean N = 2 pi / sqrt3 = 3.628).
- Predictions: e(n) increases monotonically toward 2.2756 from below; the deficit 2.2756 - e(n) scales like the perimeter-to-area ratio, i.e. approximately linear in 1/sqrt(n) (check: correlation of deficit with 1/sqrt(n) above 0.99 for n >= 7). Not compared with nature.

## Addendum result
Both predictions held. e(n): 0, 0.994 (n=3), 1.502 (7), 1.825 (19), 1.959 (37), 2.032 (61), 2.078 (91), 2.109 (127); monotonic, approaching the derived bulk 2.2756 from below. Deficit against 1/sqrt(n) for n >= 7: correlation 0.9998, slope 2.10 (about the perimeter-to-area scaling of a hex cluster). This is ordinary surface-versus-bulk geometry: it holds for any set of overlapping discs, so it supports the reading's bookkeeping, not the framework. 0 comparisons against nature. Not done: defects (vacancies, dislocations, grain boundaries), 3D foam, the pair interaction.
