# Session note: Reuleaux n-gon family and the scaling frontier
Three-Mode Substrate · 20 October 2026 · all numbers computed in this session (scripts: ngon.py, scal.py). Labels: [derived] exact, [computed] numerical, [analogical], [open].

## 1. The fork-angle formula for regular Reuleaux n-gons (width s)  [derived, numerically verified n=3,5,7,9,15]
- Corner (tangent) angle = 180°(1 − 1/n): 120°, 144°, 154.29°, 160°, 168° for n = 3, 5, 7, 9, 15. The recorded "fork angle = 360/n" is NOT the corner angle for n > 3.
- Fork law generalises exactly: θ_n(d) = π(1 − 1/n) − 2·arcsin(d/2s) on the retained full circles. θ_n(0) = corner. θ_n = 0 at d = 2s·cos(π/2n) (√3 s, 1.902 s, 1.950 s ...; → 2s, the diameter, as n→∞). Verified numerically against the constructed arcs wherever the arc exists (d ≤ side length).
- Where 360/n does come from [derived]: two corners meeting at a vertex leave a residual wedge 2π − 2·π(1−1/n) = 2π/n = 360/n. That reproduces the recorded values 72°, 51.43°, 40° exactly. So the old number was the residual vertex gap, not the fork/corner angle.

## 2. Join analogue (2D, vertex level)  [derived; analogical to the 3D void/join]
- n = 3 is the only member where the residual wedge (120°) equals one corner (120°): three corners close 360° exactly. This is the 2D shadow of "four bodies close 4π at a vertex".
- n ≥ 5: residual 360/n is smaller than a corner (144°, 154° ...). A third unit can never dock; every vertex keeps a permanent unjoined wedge in any assembly. k = 2n/(n−1) corners per full turn is an integer only for n = 3.
- Corner closure is angular only: the arcs bulge outward, so curvilinear gaps remain along the edges even for n = 3.
- The 3D lift exists for every n: apex at height h_n = s·√(1 − R_n²) with R_n = s/(2cos(π/2n)) (R_n < s, so the Crux, no point on all n circles in the plane, persists). h_n = 0.8165, 0.8507, 0.8585, 0.8615 s for n = 3, 5, 7, 9 (→ 0.866 s). Only n = 3 gives a regular simplex (all edges s); for n ≥ 5 the base edges are shorter than the apex edges, so "tetrahedron at d = s" is specific to n = 3.

## 3. Other family behaviour  [derived / computed]
- Rolling-centre bob: amplitude (sec(π/2n) − 1)·s, n bobs per revolution: 0.1547, 0.0515, 0.0257 s for n = 3, 5, 7. n = 3 matches the ledger values (floor s(1−1/√3), ceiling s/√3, midpoint s/2). Floor = s − R, ceiling = R for all n.
- Circle-intersection shells: n circles give n(n−1) points; n = 3: 6 points on 2 shells (the hexagram, ratio 2:1); n = 5: 20 points on 4 shells (0.526, 0.704, 1.028, 1.376 s); n = 7: 42 points on 6 shells. Shell count = n − 1.
- Translative packing, exact: for constant width s the difference body P − P is the disc of radius s, so translates overlap iff |v| < s, and the best translative lattice is hexagonal at spacing s. Void = 1 − A_n/(√3/2·s²): n=3 18.6%, n=5 12.4%, n=7 10.9%, n=9 10.2%, disc 9.3%. Noted only: 18.6% is close to the project's 19% single-unit figure; 2D vs 3D and different definitions, so treat as coincidence unless a link is derived.

## 4. Frontier of the self-similar scaling  [computed; exact counting]
Setup: hex 7-cluster nested g times, leaf spacing u, level-k ring radius = ratio^(k−1)·u. Sites are Σ ratio^k·d_k with digits d in {0, six hex unit vectors}. "Joined" = all 6 hex neighbour slots occupied; "open slots" = unoccupied neighbour slots / 6.
- Ratio 2 (V2 stated scaling; the simulation's Stage 7): nominal 7^g units but distinct sites only 7, 37, 169, 721, 2977, 12097 (centred hexagonal numbers, a solid hexagon of side 2^g − 1). From g = 2 child bundles coincide; multiplicity grows like (7/4)^g (9.7 at g = 6). Reason: similarity dimension log7/log2 = 2.81 > 2 cannot be disjoint in a 2D cross-section. The join is exact only at g = 1; the ratio-2 construction is a filled hexagon with multiplicity, not a disjoint packing. Open slots fall as ~2^−g because the frontier is just the outline of a hexagon.
- Ratio 3 (exactly tangent bundles; enclosing radius = 1.5 × ring): all 7^g sites distinct, but joined fraction stays 1/7 and open slots → 1/3. A constant 6/7 of units are partial at every generation; the frontier never thins.
- Ratio √7 with twist (arg ≈ 19.1° per level, base 2−ω): digits {0, six units} are a complete residue system mod the norm-7 prime, so all 7^g sites are distinct and the region is Gosper-like; open slots fall ~(3/7)^g (0.6% at g = 6). The frontier has boundary dimension log3/log√7 ≈ 1.129.
- [analogical, not tested] The √7 case needs a rotation per level, which is reminiscent of the "per-level sign / propeller coupling" thread. No claim.
- Caveat: this is the in-plane cross-section only; the helices' axial structure and any interdigitation of overlapping strands are not modelled.

## 5. Combined reading  [analogical]
n = 3 can close its vertex joins in the bulk, so unjoined units are only an outer frontier (void survives only at the frontier, as on the ledger). n ≥ 5 cannot: the 360/n wedge is a bulk, permanent unjoined residue at every vertex. Whether a 3D analogue (Reuleaux polyhedra for n ≥ 5) behaves the same is [open].

## Open
- 3D void/join for n = 5, 7 needs a defined 3D body; the 19% single-unit definition is not recorded.
- Whether the V2 level-2 packing relies on interdigitated strands (then ratio 2 may still be physical) is untested.
- Double-lattice (rotated-copy) packings could beat the translative void figures above; not computed.
