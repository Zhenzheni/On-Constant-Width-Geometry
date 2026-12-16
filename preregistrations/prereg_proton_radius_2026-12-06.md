# Proton radius as the scale: declarations (written before any comparison)
6 Dec 2026. New document; nothing existing changed. Labels: stated, assumed, derived, computed, open. Follows claude/preregistration_roles_and_numbers.md and claude/must_reproduce_2026-11-08.md.

## Decision
235 MeV is dropped as an anchor (Chris, 6 Dec; origin not found, possibly an old Higgs-packing attempt). The scale is now set by a declared role, not by an energy.

## Role [stated by Chris, 6 Dec; my reading assumed]
Chris: the charge radius is "the length of the strut intersections at A, B, C, so the tet is like an actual seed pod".
Reading [assumed]: the length of the struts joining A, B and C (the tetrahedron edge s, equal to the sphere radius in the construction) is the proton charge radius. If Chris meant a different length, this document is redone.
Scale [derived from the role]: s = 0.8414 fm (CODATA 2018, quoted in arXiv 2211.05419; the 2022 dispersion value 0.840 fm differs by 0.2%).

## Consequences stated now
- This uses up the charge radius: it is the scale, not a test.
- hbar c / s = 197.327 / 0.8414 = 234.5 MeV [computed]. So 235 MeV comes back as an output of the role, not an input. It matches m_p/4 because r_p is about 4 reduced Compton wavelengths of the proton, a known near-coincidence. Not derived here, and not evidence.

## Prediction target [assumed by Claude: Chris did not choose]
Mass radius / charge radius = 0.75 / 0.8414 = 0.89 (0.75 fm is loosely pinned, no stated uncertainty).
- Known before declaring [disclosed]: the nine geometry lengths in s tabulated on 29 Oct are 0.154, 0.204, 0.388, 0.46, 0.577, 0.612, 1.0, 1.37, 1.61. None is within 10% of 0.89; the nearest, 1.0, is 12% off. So with the role above, this target is already a miss, not a blind test.
- To make it a real test a length for the mass radius must be declared first by Chris. Not declared.

## Amendment 1 (6 Dec, after Chris's answer; written before any new number was computed)
Chris [stated]: the mass is the pod itself, the three layers, with the mass being the heart: the combination of tets and the lengths from the centroid out to A, B, C. The centroid is D and Z (the two apexes of the pod), not the off-centre centroids of each sphere. The lengths can change with the pressure of other pods. D and Z are where the first nucleation happens, and the ejection point for anything created. Mass radius = D and Z to A, B, C, "the centroid radiating out".

Two readings of the length [assumed, both stated now]:
- R-a: apex to base vertex, |DA| = 1 (the strut). Ratio to charge radius 1.000.
- R-b: apex to the base plane (centre of ABC), h(L) = sqrt(1 - L^2/3), L the base side. Ratio h(L).

Known before declaring [disclosed]: the 0.89 target and the earlier null. Apex height 0.8165 s was NOT among the nine lengths tabulated on 29 Oct. This reading was chosen after the target was known, so it counts as a new comparison (11 in total on this target).

Results of the arithmetic [derived]:
- R-a: ratio 1.000, 12.4% above 0.89. Miss by the 10% rule.
- R-b at L = 1 (regular tetrahedron, no outside pressure): h = 0.8165, mass radius 0.687 fm, 8.3% below 0.89. Inside 10%.
- R-b at L = sqrt2 (the pressure-energy minimum of 3 Dec): h = 0.577, 0.485 fm, 35% below. Miss.
- With L free (pressure from other pods), h runs from 0 to 1, so the ratio can take any value up to 1 and a pass means nothing. A test needs L fixed by a stated rule.

Rule declared now: an isolated proton has no outside pressure, so L = 1. Under this rule R-b gives a pass at 8.3% and R-a a miss. Weight: one pass among 11 comparisons, chosen post hoc, against a mass radius with no stated uncertainty (the quantity is a gravitational form-factor radius, a distribution, not an edge). Chance estimate: with ratios spread over about one decade at 10% tolerance, one comparison matches by chance about 9%, so about 1 hit in 11 is expected. Recorded as a lead at most, not support.

Names (Chris asked what to call them) [suggestion only]: D and Z as the seed points; the ejection point as the vent. Not adopted unless Chris says so.

## Not claimed
Nothing here shows the geometry is the proton. Open: whether L = 1 is the right isolated state, which part of the pod is "the mass" if the proton has none of its own, a second target not already known, and the energy law.
