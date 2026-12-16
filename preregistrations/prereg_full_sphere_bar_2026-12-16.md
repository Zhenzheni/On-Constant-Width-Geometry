# Prereg: bar turning through ALL directions (full sphere), 16 Dec 2026

Status: RUN. Prereg written before the run; results at the bottom. Misses are recorded, not retuned.
Lineage B (Chris's declared picture: the bar need not stay in one plane). Nothing goes into Lineage A.

Trigger (Chris, 16 Dec): maybe the bar rotates through the whole shape, not one plane, and that is how things are confined in general; the shape should share some near-ubiquitous property.

## Objects (flat, 3D)
- K4(L): intersection of four unit balls centred on a regular tetrahedron A,B,C,D of edge L. At L = 1 this is the Reuleaux tetrahedron (ball radius = edge). Centre O4 = centroid of the four points.
- Bar through O4 in direction u (u over the whole sphere S2, Fibonacci sample N = 40000, symmetrised by u -> -u). Chord l(u) = rho(u) + rho(-u), ends on the boundary.
- Width w(u) = h(u) + h(-u), h the support function, computed from a dense boundary sample (200000 directions). Used only to compare chord against width.
- Tumble bound m(L) = min over u of l(u): the longest rigid bar centred at O4 that can spin through every direction.
- Inradius about O4 = 1 - R, R = L*sqrt(3/8).

## Predictions
- S1 (derived/stated from earlier runs). Global max of l(u) at L = 1 is at least 1.0249 (the vertex-circle peak already seen at 54.74 deg), and its argmax directions are the 2-fold (edge-midpoint) directions of the tetrahedron (6 directions), within 0.5 deg.
- S2. Global min of l(u) at L = 1 equals the side-circle value at 90 deg, 0.8708, within 1e-3. (Weak: the side-circle plane is not a mirror plane, so the true minimum could sit off the two circles. If the min is lower than 0.8708 by more than 1e-3, that is a miss.)
- S3 (literature, cited in the results). The width w(u) of K4(1) is NOT constant (Reuleaux tetrahedron is not constant width). Predict max w = 1.0000 within 1e-3 and min w < 0.99.
- S4. At L = sqrt2 the full-sphere range of l(u) is wider than the vertex-circle range 0.3178 to 0.4227 (sphere min below 0.3178 or max above 0.4227 by more than 1e-3).
- S5 (derived by arithmetic). The tumble bound m(L) exceeds the insphere diameter 2(1-R) at L = 1 (0.8708 vs 0.7753) and at L = sqrt2 (0.3178 vs 0.2679), i.e. a rigid bar longer than the inscribed sphere's diameter can still tumble about the centre.
- S6. Bar length statistics over the sphere: report the mean of l(u) and the ratio max/min at L = 1 and sqrt2. No prediction; descriptive only, not counted.

## Counting
S1, S2, S3, S4, S5 (two cases at L = 1 and sqrt2) = 6 counted comparisons. S6 not counted.

## Not run
Five-ball (with Z) full-sphere sweep. Any 4D full sweep (tangent space of S^3 at the centroid is 3D, so the 3D sweep already covers all directions there). Any claim about a "ubiquitous" property: nothing here tests that.

---

# RESULTS (16 Dec 2026)

Code: /home/claude/sphere.py (scratch). Score: 4 of 6 as predicted, 2 misses (S3, S4). Width boundary sample was 60000 points, not the 200000 I preregistered (memory limit killed the first run), which makes widths slightly low (support function from a finite sample); it does not change the conclusions below.

Literature (cited): the Reuleaux tetrahedron is the intersection of four balls of radius s centred at the vertices of a regular tetrahedron of side s (Wikipedia, MathWorld). It is not a body of constant width (MathWorld, Wikipedia). Meissner and Schilling modified it by rounding edges to get constant-width bodies (Wikipedia).

- S1 pass. Global max chord at L = 1 is 1.024944026 (optimiser, 30 starts), equal to the chord along the 2-fold edge-midpoint direction to 16 digits. Sampled top directions sit within 2.9 deg of the six 2-fold directions (sampling is coarse there because the peak is sharp).
- S2 pass. Global min chord at L = 1 is 0.870830 over the sphere, equal to the side-circle 90 deg value. So the full-sphere minimum already lies on one of the two circles.
- S3 MISS, both halves. Width at L = 1 is not constant (as cited), but max w = 1.0247 (sample; exact value equals the 2-fold chord, 1.02494) not 1.0000, and min w = 0.9969 (sample, a slight underestimate), not below 0.99. My prediction that the diameter equals the edge length was wrong. The width spread is about 2.8%.
- S4 MISS. At L = sqrt2 the full-sphere range is 0.31784 to 0.42218 (sampled; the exact axis value is 0.42265), the same as the two-circle range 0.3178 to 0.4227. The circles already hold both extremes. Predicted wider, not found.
- S5 pass, both cases. Tumble bound 0.8708 vs insphere diameter 0.7753 at L = 1; 0.3178 vs 0.2679 at L = sqrt2.
- S6 (not counted). L = 1: mean chord 0.9205, max/min 1.175. L = sqrt2: mean 0.3508, max/min 1.328. Directions of the shortest chords sit 33.8 to 35.3 deg from the nearest 3-fold axis and up to 45 deg from the nearest 2-fold axis.

## Reading it (Lineage B, mine)
1. At L = 1 the four-ball pod is the Reuleaux tetrahedron. The "ripple" found in the bar length is the known reason that shape is not constant width: the 2-fold edge-midpoint chord, 1.0249, is longer than the edge, 1.
2. Over the whole sphere the chord varies by 17.5% at L = 1 and 33% at L = sqrt2. So the shape is nearly round in this sense at L = 1 and gets less round as the pod squeezes.
3. A rigid bar can tumble freely through every direction about the centre up to 0.8708 at L = 1, 12% longer than the inscribed sphere's diameter.
4. Nothing here tests a "ubiquitous in nature" property. The closest established fact is the rolling behaviour of constant-width bodies, and this shape is only almost one.

## Open
Whether the bar slides (centre free) rather than staying on the centroid. The five-ball (Z) sweep. Whether Chris wants the Meissner-rounded version, which is exactly constant width, as the pod shell. What "confined" should mean as a measurable quantity.
