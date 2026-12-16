# Prereg: bar slides through the ABC centroids, 2D and 3D, 16 Dec 2026

Status: RUN. Prereg written before the run; results at the bottom. Misses are recorded, not retuned.
Lineage B (Chris's declared picture). Nothing goes into Lineage A. No Meissner rounding (Chris's instruction).

Trigger (Chris, 16 Dec): "no meissner, let the bar slide through the three centroids created by ABC as well, the circle centers, 2d and 3d".

## Reading of the request (mine, needs Chris's confirmation)
"The three centroids created by ABC" = the centroids of the three pairwise lenses A-B, B-C, C-A (each lens = intersection of the two unit discs/balls). By symmetry each lens centroid is the midpoint of its edge: M_AB, M_BC, M_CA. Together with the triangle centroid G these are the four sliding positions in 2D. The disc centres A, B, C themselves are boundary points of the region, so a chord "through" them is degenerate and is not run. In 3D the positions are O4 (tetrahedron centroid, from earlier), G (centroid of ABC), and M_AB, M_BC, M_CA.
"Slide" = the bar is a chord through a chosen centre c with both ends on the boundary, any direction u; the centre moves, the bar need not be centred on c. Chord l(c,u) = rho_c(u) + rho_c(-u). Also a slide path c(s) = G + s(M_AB - G), s in [0,1].

## Setups
2D: K(L) = intersection of three unit discs centred on an equilateral triangle of side L. A = (-L/2, 0), B = (L/2, 0), C = (0, L*sqrt3/2). At L = 1 this is the Reuleaux triangle (constant width 1). Run at L = 1 and L = sqrt2.
3D: K4(L) = intersection of four unit balls on a regular tetrahedron of edge L (Reuleaux tetrahedron at L = 1). Run at L = 1 and L = sqrt2.
Reach from c along u in the ball centred P: t = -u.d + sqrt((u.d)^2 + 1 - |d|^2), d = c - P; rho_c(u) = min over centres. A centre is valid only if it is inside every ball.

## Predictions
- T1 (derived, 2D L = 1, four centres). Max over u of l(c,u) = 1.0000 at G and at each M, within 1e-6. Reason: through any point of the Reuleaux triangle there is a line from a vertex to the opposite arc, a double normal of length equal to the constant width.
- T2 (derived, 2D L = 1, four centres). Number of distinct lines achieving l = 1 within 1e-7: 3 at G (the three vertex axes), 2 at each M (the vertex axis through the opposite vertex, and the edge line AB itself, a chord of length 1 between two vertices).
- T3 (computed earlier). 2D L = 1, G: min over u of l = 0.9149 within 1e-3.
- T4 (derived). Sliding G to M_AB along the axis at 2D L = 1, the axis-direction chord stays 1.0000 at every s tested (s = 0, 0.25, 0.5, 0.75, 1). It is the same double normal.
- T5. Along the same slide at 2D L = 1, the minimum chord over u decreases monotonically with s.
- T6 (derived by distance, 2D). M_AB leaves the region at L = 2/sqrt3 = 1.1547 (it is L*sqrt3/2 from C); G stays inside to L = sqrt3. Check validity at L = 1.15 and 1.16 for M, and 1.7 and 1.74 for G.
- U1 (derived, 3D L = 1, four centres O4, M_AB, M_BC, M_CA). Max over S2 of l(c,u) = 1.0249440 (within 1e-5): the Reuleaux-tetrahedron diameter between opposite edge midpoints, whose line passes through O4 and through each M (each M is on a 2-fold axis).
- U2 (3D L = 1). At G, max over S2 of l is below 1.0249440 by more than 1e-3, since G is not on a 2-fold axis.
- U3 (derived by distance, 3D, two cases). M_AB leaves K4 at L = 2/sqrt3 = 1.1547 (distance L*sqrt3/2 to D). G leaves at L = sqrt(3/2) = 1.2247 (height L*sqrt(2/3) above G to D). Check validity at 1.15 vs 1.16 and 1.22 vs 1.23.
- U4 (derived, restates U3). At 3D L = sqrt2 only O4 is a valid centre among the five.
- S7 (descriptive, not counted). 2D and 3D: along the slide G to M_AB report max and min chord over directions at L = 1.

## Counting
T1 x4, T2 x4, T3, T4, T5, T6 (two parts: M exit and G exit), U1 x4, U2, U3 x2, U4 = 4+4+1+1+1+2+4+1+2+1 = 21 counted. S7 not counted.

## Not run
Disc/ball centres A, B, C as bar centres (degenerate). Five-ball (Z) version. 4D ring version. A bar whose centre is constrained to a curve other than the G to M slide. Any "ubiquitous property" claim.

---

# RESULTS (16 Dec 2026)

Code: /home/claude/slide.py (scratch). Score: 20 of 21 as predicted, 1 miss (U1 at M_BC, an optimiser artifact, see below).

## 2D (computed)
- T1 pass, all four: max chord 1.000000000 at G, M_AB, M_BC, M_CA (L = 1).
- T2 pass, all four: lines of length 1: 3 at G, 2 at each M.
- T3 pass: G min chord 0.91485.
- T4 pass: axis chord 1.000000000 at s = 0, 0.25, 0.5, 0.75, 1.
- T5 pass: min chord along the slide 0.9149, 0.8901, 0.8579, 0.8148, 0.7552 (strictly decreasing).
- T6 pass, both parts: M valid at L = 1.15, invalid at 1.16; G valid at 1.7, invalid at 1.74.
- At L = sqrt2: only G is a valid centre (chord 0.412 to 0.482); the three M are outside the region.
- Lens centres M (L = 1) have min chord 0.7552, and G has 0.9149.

## 3D (computed)
- U1 as run: O4, M_AB, M_CA pass at 1.0249440. M_BC as first run gave 1.0248402, 1.0e-4 off and outside the 1e-5 tolerance: MISS as run. Cause: the local optimiser under-converged on that centre. Evaluating the chord along the exact 2-fold line gives 1.0249440264 for all three M, and a 40-start search at M_BC gives 1.0249440264. So the claim holds; recorded as a miss on the run as specified.
- U2 pass: at G, max chord is 1.010213, below 1.024944 by 0.0147.
- U3 pass, both: M leaves between L = 1.15 and 1.16; G leaves between 1.22 and 1.23.
- U4 pass: at L = sqrt2 only O4 is valid; chord range 0.31784 to 0.42265 (as in earlier runs).

## S7, descriptive (not counted)
- 3D slide G to M_AB at L = 1: max chord 1.0102 (s = 0), 1.0170 (0.5), 1.0249 (1); min chord (sampled) 0.7417, 0.6076, 0.4142.
- At M the sampled minimum chord is about 0.4142 (sample resolution about 1e-5), close to sqrt2 - 1 = 0.41421. I did not test that identification.

## Reading it (Lineage B, mine)
1. At L = 1 in 2D the bar can slide anywhere and always has chords of exactly the width. That is the constant-width property seen from inside: every interior point lies on a double normal.
2. The shortest chord falls as the centre moves toward an edge midpoint (0.915 at G, 0.755 at M in 2D). The centre of the pod is the point where the bar is most freely rotatable.
3. In 3D the edge midpoints M and the centroid O4 share the same longest chord, the 1.0249 line between opposite edge midpoints. That line is a symmetry axis of the tetrahedron and shows up at every centre on it.
4. The lens centres and G are only reachable while the pod is short. In both 2D and 3D, M leaves the region at L = 1.1547 and G at sqrt3 (2D) or 1.2247 (3D). At the declared second state L = sqrt2 only the centre G (2D) or O4 (3D) is left. So "slide through the three centroids" does not survive the squeeze to sqrt2, unless the discs/balls are allowed to be larger than 1.

## Open
Which centres Chris means (lens centroids, as read here, or something else). Whether ball radius should grow with L so M stays inside. The five-ball (Z) version. The sqrt2 - 1 identification at M.
