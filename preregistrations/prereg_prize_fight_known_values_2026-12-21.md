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

---
# RESULTS (appended 21 Dec 2026; model numbers, tolerances and rules unchanged). Literature found by web search; values are as reported in the sources, not re-derived.

## Published values found [cited]
- Mass (gravitational) rms radius of the proton, from J/psi threshold photoproduction: 0.55 +/- 0.03 fm (Kharzeev, arXiv 2102.00110, dipole fit to GlueX data); GlueX at three photon energies: 0.619 +/- 0.094, 0.464 +/- 0.024 and 0.521 +/- 0.020 fm (quoted in arXiv 2401.10954); Duran et al. (arXiv 2207.05212) report model-dependent radii, smaller than the charge radius. A mechanical radius of 0.518 +/- 0.062 (fit) +/- 0.126 (sys) fm comes from Freese and Miller (arXiv 2104.03213), a different quantity.
- Pressure sign change: "strong repulsive pressure near the centre (up to 0.6 fm), binding pressure at greater distances" (Burkert, Elouadrhiri, Girod, Nature 2018); repulsive below 0.43 +/- 0.12 fm (Freese and Miller reanalysis of the CLAS data); tangential forces change sign near 0.4 fm (Burkert et al., Rev. Mod. Phys. 2023, colloquium); model results 0.3 to 0.5 fm (improved holographic QCD), about 0.2 fm (a GPD analysis), tangential pressure negative beyond 0.55 fm (a light-front model).
- Central pressure: average peak about 1e35 Pa (Burkert et al., Nature 2018).

## Scoring
- F1, mass radius, **miss**. Mid-range of the GlueX-based values (0.464 to 0.619 fm) is 0.54 fm; the model's 0.437 fm is 19% below it, outside the 15% tolerance (window 0.37 to 0.50 fm). The 0.55 fm value gives the same verdict. A definition caveat that I should have written into the preregistration: the published numbers are root-mean-square radii, and the heart edge is an edge, not an rms radius. For a uniform ball the rms is about 0.775 of the edge, which would make the model's rms smaller still, about 0.34 fm. Recorded as a miss for the declared role "mass extent = heart edge".
- F2, pressure sign change, **pass, weakly**. Published values run from about 0.2 to 0.6 fm; the mid-range of the data-based values (0.4 to 0.6 fm) is 0.5 fm, and 0.437 fm is 13% below it, inside the 15% window; the same holds with the 0.43 fm reanalysis and the 0.4 fm review figure. But the published range is wide, so a pass here carries little weight: a window of 0.37 to 0.50 fm covers about a third of the 0.2 to 0.6 fm range.
- F3, return to zero of the negative pressure at the skin edge 0.5915 fm: **not scored**. No published value for where the binding pressure ends was found.
- F4, central pressure scale, **pass, weakly**. The model unit 6.3e34 Pa is within a factor of 3 of the published 1e35 Pa. No order-one coefficient was declared, so this says only that the unit has the right order of magnitude.

## Tally and reading
3 judged: 1 miss, 2 weak passes. Nothing here supports a claim that the model reproduces the measured proton; the one comparison with a clear verdict (the mass radius) is a miss, and the two passes are low-power. Not retuned.

## Post-hoc remark, not scored
The mid-range mass radius, 0.54 fm, is close to the model's skin edge, 0.5915 fm (9% apart). The skin edge was not the declared mass extent, several lengths could have been compared, and this is exactly the pattern the comparison count guards against; it would count as an additional comparison if used, and is recorded as a lead only if the author declares the role in advance of any further data.
