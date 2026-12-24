# Pre-registration: rupture and coalescence added to the chain relaxation (written before the run)
25 Dec 2026. New document. Follows preregistrations/prereg_chain_relaxation_2026-12-25.md and notes/bubble_mode_rules_2026-12-20.md. Labels: assumed, computed, null.

## Setup (declared by the author on 25 Dec 2026: bath of other pods, overdamped relaxation; rupture, coalescence and rebound as declared on 20 and 21 Dec)
- Same chain and bath as the previous run (central chain 9 balls, six fixed neighbour chains of 41 balls, spacing D). Bath balls keep radius 1.
- Strain of a contact: eps = 1 - d / (ri + rj). Between central and bath balls: rebound if eps < 0.6, coalescence if 0.6 <= eps < 0.8, rupture if eps >= 0.8 (lab defaults). Contacts inside the central chain (|i - j| <= 3) carry a rest strain 0.5.
- Radii: ri = 1 - 0.15 x sum over contacts of max(0, eps - rest strain), damped, as in the Sphere Lab; every contact loads both balls, coalesced or not.
- A coalesced central-bath pair stops repelling and stays coalesced (assumed here: a merged film does not re-form). A ruptured ball is removed for good (no forces, its parents lose their fifth spheres). Bath balls neither coalesce with each other nor rupture.
- Protocol: lower D from 2.5 to 0.9 in steps of 0.05, relaxing after each step and then updating radii, coalescence and rupture until nothing changes; then raise D back to 2.5 in the same steps keeping the coalesced and ruptured sets.
- Fifth sphere of a parent with unequal radii: largest ball inside the intersection of its four balls (minimax solver).

## Predictions (judged)
- C1 (rest control): with the bath far away (D = 2.5) nothing coalesces or ruptures, all radii are 1, all six fifth spheres are 0.3876 within 0.001.
- C2 (no intact escape): at no D in the run is there an intact (unruptured) central ball displaced more than 3 units from its starting position. This is the escape seen in the soft-contact run without rupture; the prediction is that rupture or coalescence stops it.
- C3 (order of events): the first coalescence occurs at a larger D than the first rupture is NOT required; the prediction is the opposite way: at the first D where any central ball ruptures, at least one central-bath coalescence has already happened at a larger D. If no ball ruptures anywhere in the run, C3 and C4 are not scored.
- C4 (locality): when a central ball ruptures, the fifth spheres lost are exactly those of the parents containing it (at most four), and every other parent keeps a fifth sphere larger than 0.01.
- C5 (reversibility): reopening from a state in which nothing has coalesced or ruptured (the largest D range before the first coalescence) restores all six fifth spheres to 0.3876 within 0.002; reopening after any rupture does not restore the lost fifth spheres.

## Not tested
Whether thresholds and stiffness are right (placeholders); hard-core contacts; rate dependence; random starts (one starting configuration); any comparison with data.

## Comparison count
5 judged (C1 to C5). A miss or a not-scored item is reported as it is; no retuning.
