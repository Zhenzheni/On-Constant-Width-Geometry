# Is the order-5 overlap sphere equal to the bulge by accident? (21 December 2026)

Script: `sims/order5_check.py` (exact smallest enclosing sphere over every subset of a nine-ball chain, six parents).

Result: the largest ball inside the overlap of five balls (five consecutive chain balls, every such window gives the same value) has radius 0.1835034190722..., and the bulge, (1 - sqrt6/4) - sqrt6/12, is 0.1835034190722...; they agree to about 1e-15.

Why: the five-ball sphere is 1 - R5, where R5 is the smallest enclosing radius of five consecutive centres, and R5 = sqrt(6)/3 = sqrt(2/3). The bulge is the fifth-sphere radius (1 - sqrt6/4) minus the tetrahedron hollow (sqrt6/12), and sqrt6/4 + sqrt6/12 = sqrt6/3. So the two are the same number written two ways: an exact identity, not a numerical accident. What it does not show is that the two are the same object; the five-ball sphere is centred at the centre of the smallest sphere enclosing five centres, the bulge is a gap between layers of one parent. Whether that link means anything physical is not tested here.

Also found: the order-6 value 0.13397 is 1 - sqrt3/2 exactly (R6 = sqrt3/2). Orders 4, 5, 6 give 1 - sqrt6/4, 1 - sqrt6/3, 1 - sqrt3/2 (0.3876, 0.1835, 0.1340); no order above 6 exists for a six-parent chain.
