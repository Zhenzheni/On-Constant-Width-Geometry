# Pre-registration: round one against known proton measurements (written before the literature values are looked up)
21 Dec 2026. New document; nothing existing changed. Labels: derived, computed, cited, assumed, null, open. Follows claude/must_reproduce_2026-11-08.md (Part B/D rules) and claude/model_card_2026-12-09.md.

## Rules of the fight
- Only roles the author has already declared are compared. Model numbers below are fixed now, from declarations and exact geometry, before any literature value is fetched. Tolerances are fixed now.
- Literature values are taken from primary sources (journal or arXiv), with their uncertainty and their definition of the quantity; where a quantity has several published values, all that I find are listed and the best-matching one is NOT chosen afterwards: the judged number is the middle of the range of published values for that definition.
- Every comparison is counted. A miss is a null for that declared role, not retuned. Not tested: any role the author has not declared (alpha, string tension, hierarchy).

## Model numbers (s = 0.8414 fm, k = hbar c / s = 234.5 MeV, pressure unit k/s^3 = 6.3e34 Pa) [declared, derived]
- Anchor (not judged): charge radius = s = 0.8414 fm.
- Heart edge (helix radius 3 sqrt3 / 10 s, declared 19 Dec) = 0.5196 s = 0.437 fm.
- Skin edge (heart edge + bulge 0.1835 s) = 0.703 s = 0.5915 fm.
- Pressure law (declared 10 Dec): heart positive, skin negative, membrane zero; sign change at the heart edge.

## Predictions (judged)
- F1, mass (energy-density) radius: the author's mass extent is the heart edge, 0.437 fm. Tolerance 15% (0.37 to 0.50 fm) against the mid-range of published mass or gravitational radii of the proton.
- F2, pressure sign change: the radius where the proton's pressure distribution changes from positive to negative is the heart edge, 0.437 fm. Tolerance 15% against the mid-range of published values.
- F3, pressure extent: the negative-pressure region ends at the skin edge, 0.5915 fm; checked only if a published pressure profile gives a radius where it returns to zero. Tolerance 15%.
- F4, central pressure scale: the pressure unit 6.3e34 Pa lies within a factor of 3 of published central pressures (order-of-magnitude only; no order-one coefficient has been declared, so this is a weak test and is counted as one).

## Not tested
Any quantity with an undeclared role; the shape of the pressure profile beyond the sign change; whether the published values depend on model assumptions of their own (they do; this will be reported, not corrected).

## Comparison count
4 judged: F1 to F4. Chance-match illustration with a length spread over a factor of two and tolerance 15%: roughly 40% of a random length lands inside any one window, so one hit means little and two or three agreeing hits, defined before looking, mean more.
