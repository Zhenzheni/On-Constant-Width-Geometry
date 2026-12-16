# Shell splitting vs register numbers: declarations (written before any comparison)
8 Nov 2026. Labels: computed, cited (project), assumed, null, open.

## Premise check [computed earlier, td_splitting_predictions.md section 5-6]
The original pair "8.34 and 8.60, gap 0.26" does not reproduce from the direct computation (outer shell gives a cubic split 2.4x larger; the core is not excluded but not shown). So the question "does the 0.26 gap encode 5.69 or 0.19 deg" cannot be asked of those numbers. It is asked instead of the directly computed l = 8 splittings.

## Measured numbers (fixed now, from the project note, not recomputed)
- M1: outer shell, l = 8 spread of lambda = omega^2 over lambda0 = 72: 0.155 (uncertainty about 10%).
- M2: core surface, l = 8 spread over lambda0: 0.089 (uncertainty about 10%, from slow convergence).

## Candidates (register side, fixed now) [assumed role: a dimensionless closure error]
Modulus 120 deg (project correction). C1 = 11.810/120, C2 = 1.897/120, C3 = 0.429/120 (n = 1, 10, 61); C4 = 5.69/120 (n = 30); C5 = 0.190/120 (screw residual); C6 = 1.897/11.810; C7 = 0.429/1.897 (successive ratios).

## Rule
A comparison counts as a hit if the candidate is within 10% (relative) of the measured value. 7 candidates x 2 measured = 14 comparisons, all counted. Chance estimate: values span about 2.2 decades, so p per comparison is about 2(0.1)/(2.2 ln 10) = 0.04; expected chance hits about 0.57. Prediction: no hits beyond chance. Two or more hits would be a lead; one hit is not.
No role is declared for why a closure error should set a shell splitting, so even a hit is a lead, not a derivation.

## Result (appended after the run)
1 hit of 14 (expected by chance about 0.57): C6 = 1.897/11.810 = 0.1606 against M1 = 0.155 (+3.6%). One borderline near-miss: C1 = 0.0984 against M2 = 0.089 (+10.6%, just outside the 10% rule). Under the declared rule one hit is not a lead; it is within chance (P of at least one hit in 14 at p = 0.04 is about 44%). C6 is a ratio of two register errors and has no declared role as a shell quantity. Null. Not pursued unless the shell spread is first derived with a stated uncertainty and the role declared.
Limits: M1 and M2 come from the project note with roughly 10% uncertainty; no new shell computation was run.
