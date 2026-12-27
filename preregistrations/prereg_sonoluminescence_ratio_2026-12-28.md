# Pre-registration: nested-overlap collapse ratio against single-bubble sonoluminescence (28 Dec 2026)
New document; nothing existing changed. Labels: declared, computed, cited, null.

## Declaration (author chose mapping A, 28 Dec 2026)
- Mapping A, a structural rule: R_max = the ball radius (1 s); R_min = the largest sphere inside the overlap of the most consecutive helix balls for which an overlap still exists. Orders 4 to 7 exist (radii 0.3876, 0.1835, 0.1340, 0.00464 s); order 8 and beyond are empty.
- The mapping was fixed before choosing between mappings B and C, which were set aside because their end points are free choices made after seeing the real values.
- Model ratio R_max/R_min = 1/0.00464 = about 216 [computed, sims/sl_nested_ratio.py].

## Judged data
Typical single-bubble sonoluminescence: ambient radius about 4.5 micrometres, R_max about 45 micrometres, R_min about 0.5 micrometres, so R_max/R_min about 90 [cited: arXiv quant-ph/9904008]. Ambient radii of 4.5 to 6 micrometres are quoted in other sources, so the real ratio is itself only good to tens of percent.
Tolerance 20% (window 72 to 108).

## Prediction
- S1: the model's R_max/R_min lies within 20% of about 90.
- Stated before scoring: the value computed above (216) is known to be outside the window, so S1 is expected to be a miss. The test is recorded so that the near-matches under mappings B (7.5 against 9) and C (84 against 90), which depend on end points chosen after the fact, cannot later be reported as passes.

## Comparison count
1 judged (S1). B and C: not judged, reported as observations only.

## Result
S1: not supported by this definition/test (miss). The model collapses about 2.4 times further than a real bubble (216 against about 90), and the last step, order 6 to order 7 (0.1340 to 0.00464, a factor 29), is where it overshoots; the first three steps combine to a factor 7.5. Not retuned.
