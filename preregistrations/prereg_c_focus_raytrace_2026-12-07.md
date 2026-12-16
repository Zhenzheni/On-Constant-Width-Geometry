# Prereg: does C act as a ray focus once roles are included? (7 Dec 2026)

Status: RUN 7 Dec 2026, results at the end. Lineage: B (physical reading). Labels: assumed / computed / open.

## Question
In a 3D ray trace through the pod, with A, B, C given Chris's roles, does C differ from A and B as a focus (ray convergence) or an exit, and does the face opposing C behave as a diffraction mode?

## Set-up (assumed)
- Geometry: regular tetrahedron of side s = 1 with centres A, B, C (base) and D (apex); Z is the mirror apex.
- Roles (Chris, 6 Dec; confirmed 7 Dec): A = +, B = -, C = neutral. C, D and Z carry no bending term of their own.
- Measurement: for each of A, B, C, count rays whose exit direction lies within 15 degrees of the direction centroid -> vertex. Also record the angular spread of exit directions on the face opposing C.
- Control run: kappa = 0 (roles off). Under that run A, B, C must be equal by symmetry; this checks the code.

## Predictions (count = 4 comparisons)
- P1 (control): at kappa = 0, the three vertex counts agree within 3 percent.
- P2: with roles on, C's capture count differs from A's and B's by more than 10 percent.
- P3 (Chris's hypothesis): C's capture count at kappa > 0 exceeds its own kappa = 0 count by more than 10 percent.
- P4: the face opposing C shows larger exit-angle spread than the faces opposing A and B. Pass if more than 10 percent larger.

## Rules
- Misses recorded, not retuned. kappa scanned over 0, 0.5, 1, 1.5, 2; all reported; scored at kappa = 1.
- No tuned class thresholds: only counts and angles.
- Honest limit: with C neutral the model builds in no special bending at C, so a P3 pass would be a result of the A/B terms, not of C "being" a focus. A P3 miss would not refute the idea, only this model of it.

## Amendment 1 (7 Dec 2026, before any run): concrete definitions
- Index: n(x) = 1 + 0.05 * sum_i sigmoid((1 - |x - P_i|)/0.05) over the four tetrahedron vertices A, B, C, D + kappa * (a - b), with a, b = Gaussian bumps exp(-|x - P|^2 / (2 * 0.3^2)) at A and B. No terms at C, D, Z. (Z is omitted from the sphere sum to keep the four-sphere body; stated here.)
- Rays: 100,000 Fibonacci directions from the centroid G of triangle ABC (the D-Z midpoint). Ray equation d(n t)/ds = grad n, step 0.01, exit when |x - G| > 2.5.
- Capture of vertex V in {A, B, C}: exit direction within 15 degrees of the direction G -> V.
- P4 spread: for the face opposite each of A, B, C (the face through D and the other two base vertices), take rays launched within 30 degrees of the direction G -> face centre; spread = RMS angle between launch and exit direction.
- Scored at kappa = 1 for P2, P3, P4.

## Results (computed, 7 Dec 2026)
Capture counts (of 100,000 rays) and P4 spread (RMS deflection, degrees):

| kappa | capture A | capture B | capture C | spread, face opp. A | face opp. B | face opp. C |
|---|---|---|---|---|---|---|
| 0 | 1615 | 1612 | 1615 | 1.88 | 1.88 | 1.88 |
| 0.5 | 20635 | 48 | 1656 | 18.1 | 21.7 | 32.1 |
| 1 | 10668 | 0 | 1801 | 32.5 | 53.0 | 73.4 |
| 1.5 | 5468 | 4 | 3215 | 46.7 | 94.1 | 119.6 |
| 2 | 3959 | 557 | 3262 | 64.1 | 141.8 | 141.7 |

Scores at kappa = 1:
- P1 pass (counts within 0.2 percent at kappa = 0).
- P2 pass (C 1801 vs A 10668 and B 0).
- P3 pass, narrowly: 1801 vs 1615 is +11.5 percent against a 10 percent threshold. Across kappa the change is +2.5, +11.5, +99, +102 percent.
- P4 pass: face opposite C spreads 73.4 degrees vs 32.5 (A) and 53.0 (B).
- Score 4 of 4.

## Reading (what the passes do and do not mean)
- C carries no term, so all four passes are consequences of the A and B terms. A attracts rays strongly (high index), B repels them. The rays B pushes away pile up in the region away from B, which includes C's direction. That is why C's capture rises at larger kappa.
- C is therefore not shown to be special. It is where rays go when one corner attracts and one repels. Swapping the roles of A and C would presumably move the pile-up to the new neutral corner; that swap was not run.
- At kappa >= 1 deflections are tens to over a hundred degrees, so the trace is strongly non-perturbative. The kappa values were set without a physical calibration.
- The P3 margin at kappa = 1 is thin; a different scored kappa would change the verdict (kappa = 0.5 would have missed).
- Not checked: whether any rays remain trapped (those would be counted by their final direction); one geometry, one launch point; the Z sphere omitted.

## Not claimed
Nothing about nature. This tests one declared model of C's role, and it does not show that C is a focus or that the face opposing C is a diffraction mode.

## Suggested follow-ups (not run)
- Role swap: put the neutral role on A, then on B, and check whether the pile-up follows the neutral corner. If it does, "C special" reduces to "the neutral corner".
- Lower kappa (0.1 to 0.5) with a trapped-ray count.
- Give C its own term only if Chris specifies what it should do.
