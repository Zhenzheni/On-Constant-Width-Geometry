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

---
# RESULTS (appended 25 Dec 2026). Scripts: sims/chain_rupture.py (main run), sims/chain_rupture_control.py (amended control)

## Scores
- C1 (rest control at D = 2.5): **miss, and a flaw in my preregistration.** A bath ball reaches the central chain once the axis spacing falls below about 3.0 (ball radii add to 2, plus the helix radius 0.52 on each side), so at D = 2.5 the central chain is already in contact and loaded: radii 0.94 to 0.96, fifth spheres 0.333 to 0.339. Amended control, same code: at D = 3.5 and 3.1 nothing moves, all radii are 1 and all six fifth spheres are 0.3876; at D = 3.0 the chain starts to feel the bath (displacement 0.03, fifth spheres still 0.3876). The amended control passes; the stated one is recorded as a miss.
- C2 (no intact escape): **miss.** Once five balls (1, 2, 3, 6, 7) have ruptured, the intact survivors (0, 4, 5, 8) are no longer connected by struts, and at D = 0.95 and below they are pushed more than 3 units from their start; they stay displaced when the bath is reopened. Rupture stops the chain escaping as a whole, but its fragments do leave.
- C3 (coalescence before rupture): **pass.** Four central-bath coalescences at D = 1.45, one more at D = 1.3; five ruptures at D = 1.3 (balls 1, 2, 3, 6, 7).
- C4 (rupture is local): **miss, by the stated condition.** All six fifth spheres had already vanished by D = 1.6, before any coalescence or rupture, because the radii of the central balls shrink steadily with the load from the bath (0.96 at D = 2.5 to 0.55 at D = 1.5, fifth spheres reaching zero at D about 1.65). So there was no intact fifth sphere left to be preserved at the first rupture; locality could not be assessed.
- C5 (reversibility): **half tested.** After rupture the lost fifth spheres stay lost when the bath is reopened to D = 2.5 (pass for that half); the survivors' radii return to 1, the coalesced and ruptured sets stay as they were. The first half (a reversible range before any coalescence) was not tested separately; the reopening started after rupture.
Tally: 1 pass (C3), 1 half-pass (C5), 3 misses (C1 as stated, C2, C4).

## Reading
- The main new finding is that, with the radius-loading rule of the Sphere Lab, the bath removes the fifth spheres by compression alone, before anything coalesces or ruptures. Earlier in the day (run B, no radius change) squeezing made the fifth spheres grow; with radii shrinking under load the effect reverses and dominates. So the fate of the fifth sphere depends on whether the balls themselves are compressible, which is a placeholder (stiffness 0.15) not a derived quantity.
- Coalescence and rupture do occur in the order the rules say, and rupture is permanent and removes whole parents' worth of structure.
- Everything here rests on placeholders (thresholds 0.6 and 0.8, stiffness 0.15, bath of six fixed chains, one start, soft contacts); the numbers are exploration. Not retuned.
