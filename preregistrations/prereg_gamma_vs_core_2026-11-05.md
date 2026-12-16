# Gamma polynomial vs core volumes: declarations (before any computation)
5 Nov 2026. Labels: cited, computed, assumed.
- Coefficients [cited from project memory, the corrections memo on the July Lineage-B drafts; I do not have the source PDF here]: c1..c5 = pi, pi/3, pi/4, pi/6, pi/36.
- Targets [computed earlier]: core volumes V2=0.7045, V3=0.4211, V4=0.2285 (unit-edge simplex, delta=0).
- Indexings [assumed, both declared]: A: dimension n uses c_n (c2,c3,c4 = pi/3, pi/4, pi/6). B: dimension n uses c_(n+1) (pi/4, pi/6, pi/36).
- Criteria: (1) direct: |c - V|/V < 2% for all three n; (2) proportional: c/V equal across the three n within 5%.
- Comparisons counted: 4 (2 indexings x 2 criteria). Prediction: all fail. Pass would be a lead, not a derivation, since neither side states a mechanism linking them.
- Also computed for context, no pass/fail: ratio V_n / (unit n-ball volume).

## Result (appended after the run)
All 4 comparisons fail, as predicted. Direct errors: A 49%, 87%, 129%; B 12%, 24%, 62%. c/V spread: A 54%, B 226% (needed under 5%). Null; kept. Limits: coefficients are from memory notes, not the source; only core volumes at delta=0 were tested, not chain volumes.
