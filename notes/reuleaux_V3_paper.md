# Reuleaux fork to S³ closure: a revised paper (V3)

Oct 19, 2026

Chris Peterson · Version 3, October 2026 · Section 6 revised 18 December 2026 · Section 3.4 added 20 December 2026, extended 21 December 2026

## Abstract

Keeping the three generating circles of the Reuleaux triangle gives a one-parameter fork at each vertex, with opening angle θ(d) = 2π/3 − 2·arcsin(d/2s). Lifting the circles to spheres gives a regular tetrahedron, a body that bulges 0.184s past its faces, and, by chaining, the Boerdijk–Coxeter (BC) helix with screw arccos(−2/3) ≈ 131.81°. All of this is exact geometry from one assumption, and the key numbers were recomputed for this version.

This revision changes the claims about closure. The 600-cell contains 240 BC rings of 30 tetrahedra. Computed from its coordinates, the closed ring is not the trefoil that Version 2 stated: its spine is an unknot, each of its three strands is an unknot, and the strands form a T(3,3)-type link, as three Hopf fibres should. An exact calculation now shows that the three strands lie on distinct fibres of one Hopf fibration, from which the link type follows; the geometry appears to be already known, and no topologist has checked this write-up. The relation 30 = 3×10 is restated as an arithmetic consequence of the continued fraction of the screw angle, and the claim that one conserved property, a deficit of exactly one, runs through the whole chain is relabelled as an analogy. A control run shows that the packing result of Version 2, a void falling to 0.0% at hexagonal spacing, holds for every spacing from 0.6s to 2.0s and so is not specific to close packing.

Each result carries a label: derived, computed, conditional, cited, analogical, speculative, null or open. Physical readings are kept out of the claims.

**Keywords:** Reuleaux triangle · Boerdijk–Coxeter helix · 600-cell · Hopf fibration · torus link · geometric frustration · tetrahedral packing

## 1. Scope, the assumption, and how results are labelled

The paper makes one assumption and follows it: **retain the three generating circles of the Reuleaux triangle** rather than discarding them after the arcs are drawn. Everything below is geometry that follows from that choice, except where a section says otherwise.

The assumption is a choice of what to include, not a mathematical necessity. It is also symmetric under reflection, which matters in Section 8: it cannot select a handedness.

Every result carries one of these labels.

| Label | Meaning |
| --- | --- |
| derived | Follows from the assumption by standard Euclidean geometry or algebra, with no added input |
| computed | Obtained by explicit numerical computation from exact coordinates; reproducible, not a proof |
| conditional | Needs one further stated assumption |
| cited | Taken from external work |
| analogical | A resemblance between different objects; not a derivation |
| speculative | A physical or interpretive reading with no mechanism or testable prediction |
| null | A tested negative, kept as a result |
| open | Not yet resolved |

Two labels are new in V3. "Computed" separates numerical results from derivations. "Analogical" replaces V2's claim that one conserved property underlies the whole chain (Section 2.4). Geometry supplies structure, not substance: nothing here is a claim about physics unless Section 9 says so, and Section 9 says it is speculative.

## 2. The fork and the Crux

The three retained circles give a one-parameter fork at each vertex, whose opening angle is θ(d) = 2π/3 − 2·arcsin(d/2s). This section derives it, records the hexagram it sits in, and separates what the "Crux" actually establishes from what V2 claimed for it.

### 2.1 The fork law \[derived\]

Take A = (0,0), B = (s,0), C = (s/2, s√3/2) and three circles K\_A, K\_B, K\_C of radius s centred at the vertices. K\_B and K\_C both pass through A. From A, a chord of length d in a circle of radius s makes angle α = arcsin(d/2s) with the tangent at A.

The tangent to K\_B at A points at 90°; the tangent to K\_C at A points at 150° (equivalently −30°). The two chords that face each other across the triangle therefore point at 90° − α and −30° + α, and the angle between them is

> **θ(d) = 2π/3 − 2·arcsin(d / 2s),  0 ≤ d ≤ s√3**

Three values mark the range: θ(0) = 120°, θ(s) = 60° (the arms reach B and C exactly), and θ(s√3) = 0 (the arms meet at the external point P\_BC). The slope at d = s is dθ/dd = −2/(s√3), not −1/(s√3) as V2 stated; this was checked numerically.

The value 120° is the corner angle of the Reuleaux triangle itself: the angle between the two arc tangents at A. The fork reaches it only in the tangent limit d → 0.

&#91;image: Figure 1. The fork law θ(d). Marked points: the tangent limit (120°), d = s (60°), the BC connector length (10.5°) and fork closure (0°).\]

*Figure 1. The fork law θ(d). Marked points: the tangent limit (120°), d = s (60°), the BC connector length (10.5°) and fork closure (0°).*

### 2.2 The six intersection points and the hexagram \[derived\]

The three circles meet pairwise in six points: the vertices A, B, C and the external points P\_AB, P\_AC, P\_BC. Each external point is the reflection of the opposite vertex across the side, for example P\_AB = (s/2, −s√3/2).

From the centroid G = (s/2, s√3/6), the vertices lie at distance s/√3 and the external points at 2s/√3. The ratio is exactly 2. The external points form an equilateral triangle of side 2s with the same centroid, so the six points make a regular hexagram with A, B, C as the midpoints of the outer triangle's edges.

&#91;image: Figure 2. The three retained circles, the six intersection points and the hexagram. Arms of the fork at A are drawn for d = 0.6s and d = s.\]

*Figure 2. The three retained circles, the six intersection points and the hexagram. Arms of the fork at A are drawn for d = 0.6s and d = s.*

### 2.3 The third arm \[derived\]

The construction forces a fourth point D = (s/2, s√3/6, s√(2/3)) above the centroid, at distance s from A, B and C. The segment AD is a third arm. It projects onto the base plane as the segment A→G of length s/√3, and rises at arctan(√2) = 54.74° from horizontal (the complement, 35.26°, is the angle from vertical).

V2 said the third arm went unremarked for 150 years because a drawing convention hid it. That is a historical claim with no evidence in the record, and V3 drops it. A regular tetrahedron standing on an equilateral triangle is not an obscure object.

### 2.4 What the Crux establishes \[derived\]

At each of the six intersection points exactly two of the three circles are present, so the arc-count is 2/3. No point lies on all three circles, because the circumradius s/√3 is smaller than s. This is the whole content of the Crux theorem, and it is elementary.

V2 went further and said the same "deficit of exactly one" recurs at every level and is one conserved property. The three cases it cited are different kinds of fact:

| Level | What fails to close | Kind of fact | Label |
| --- | --- | --- | --- |
| Plane | No point on all three circles; chord angle θ(d) < 120° for every d > 0 | Incidence plus a monotone function | derived |
| Flat helix | Screw arccos(−2/3) is an irrational multiple of π, so the helix never repeats | Niven's theorem (cos θ rational, θ/π rational only for 0, ±1/2, ±1) | derived, cited theorem |
| Stacking | Writhe series 33.71°·(1 + ½ + ¼ + …) approaches a limit it never reaches at finite depth | Convergent geometric series, assuming the halving rule | conditional |

These share the word "never" and nothing measurable. One is the boundary of a parameter range, one an irrationality, one a convergent series, and none has units in common with the others. "One element short" is a description of the pattern, not a quantity that is conserved. V3 therefore labels the unifying claim **analogical**: a useful way to organise the chain, not a derived property of it. Each of the three facts in the table stays derived on its own terms.

## 3. The 3D lift and the real body

Replacing the three circles with four spheres of radius s gives a regular tetrahedron and a body that bulges 0.184s past its faces. The exact numbers are built from √6, and they check out numerically.

### 3.1 The tetrahedron as the d = s state \[derived\]

At d = s the fork arms reach B and C and θ = 60°. No point in the plane is at distance s from all of A, B and C, since the circumradius is s/√3. Off the plane there are exactly two such points, mirror images of each other, at height s√(2/3). Choosing one gives the regular tetrahedron ABCD of edge s. Four mutually equidistant points in ℝ³ cannot be coplanar, so this completion is unique up to reflection.

V2 called the lift "forced" by the Crux. The planar construction does not force anything: the lift is a step the construction takes by replacing circles with spheres. What is derived is that the result of that step is unique.

### 3.2 The real body \[derived\]

The smooth tetrahedron is a normalisation. The body made by the four spheres has two surfaces, and both bulge past the flat solid:

- **Core**: the intersection of the four balls (a Reuleaux tetrahedron). Its radius from the centroid runs from 1 − √6/4 = 0.388s toward face centres to √6/4 = 0.612s at the vertices.
- **Union**: the union of the four balls. Its radius runs from about 1.02s up to 1 + √6/4 = 1.612s toward the vertices.

The membrane is the region inside some but not all four balls. Sampling 400,000 directions confirms the figures below.

| Quantity | Value | Check |
| --- | --- | --- |
| Centroid to vertex | √6/4 = 0.6124s | exact |
| Flat centroid to face | 1/√24 = 0.2041s | exact |
| Face bulge past the flat tetrahedron | 1 − √6/4 − 1/√24 = 0.1835s | exact; the same at all four faces |
| Smallest core radius | 1 − √6/4 = 0.3876s | sampled: 0.3876 |
| Largest union radius | 1 + √6/4 = 1.6124s | sampled: 1.6124 |
| Difference of those two extremes | √6/2 = 1.2247s | exact |
| Mean core / mean union radius | 0.460s / 1.372s | sampled: 0.4603 / 1.3724 |

V2 described the 0.388 and 1.612 values as radii "along the vertex direction". That is imprecise: 0.388 occurs toward face centres and 1.612 toward vertices, so √6/2 is a difference of extremes in different directions, not a thickness along one ray. The mean radii 0.46s and 1.37s in V2 were correct. The shell is not a sphere, and both pairs of numbers describe it.

&#91;image: Figure 3. Radial extent of the real body in the plane through two vertices. The core (red) and the union (blue) bound the membrane; the dotted lines mark the exact extremes.\]

*Figure 3. Radial extent of the real body in the plane through two vertices. The core (red) and the union (blue) bound the membrane; the dotted lines mark the exact extremes.*

### 3.3 What this section does not show

A single body's interior is graded: overlap depth (how many of the four balls cover a point) is highest at the centre and falls toward the skin, and the densest region is a three-lobed core. V2 reported this from marching-cubes renders (Figures C.2, C.3, H.3, H.4, retained in the project as interior\_architecture.png and structure\_in\_space.png). Those are renderings of the overlap field and V3 does not restate them as new results. They are \[derived\] in the sense that the field is defined by the geometry, and nothing about them depends on a physical reading.

&#91;image: Figure 4. Interior of a single body (V2 Figure H.3): overlap depth in cross-section (left), where the interior is empty (centre), and the densest core (right).\]

*Figure 4. Interior of a single body (V2 Figure H.3): overlap depth in cross-section (left), where the interior is empty (centre), and the densest core (right).*

### 3.4 Layers and spheres inside a single body \[derived\] \[computed\]

*Added 20 December 2026. The layer definitions are the author's, declared on 19 December 2026. The figures are in the repository folder figures/ (index figures/INDEX.md); the scripts are sims/spheres\_in\_parent.py, fifth\_sphere.py, skin\_membrane\_area.py and soap\_angles.py.*

**Definitions.** For one body (four unit balls on a regular tetrahedron of edge s): the *membrane* is the exposed part of the four ball surfaces, the outer edge of their union. The *skin* is the buried part of each ball's surface, the points on one ball's surface that lie inside at least one other ball; crossing one skin sheet changes the overlap depth by one. The *heart* is the overlap of all four balls (depth 4), and its boundary is made of skin sheets. The *skeleton* is the flat tetrahedron ABCD. Sampled areas (Monte Carlo, about 1%): membrane 25.87 s² (51.5%), skin 24.39 s² (48.5%), of which 2.98 s² bounds the heart. Sampled volumes: heart 0.42 s³, union 11.2 s³ \[computed\].

**The fifth sphere \[derived\].** The largest ball inside the heart is centred on the centroid, with radius (1 − √6/4) s = 0.3876 s, and it touches all four balls from inside, in the four face directions. The face bulge of Section 3.2 is this radius minus the inscribed sphere of the flat tetrahedron (0.2041 s): 0.3876 − 0.2041 = 0.1835 s. For the n = 5, 7, 9 units of open problem 7 the radius is s(1 − 1/(2h)) with h the apex height: 0.4122, 0.4176, 0.4196 s, with limit 1 − 1/√3 = 0.4226 s \[computed\]. In general the largest ball inside the overlap of any m of the balls has radius 1 − R, where R is the smallest enclosing radius of their centres \[derived\].

**Concentric spheres and reach \[derived\], checked by sampling to about 1e-3.** About the centroid: 0.2041 s (faces of the flat tetrahedron), 0.3536 s (edges, closed form only), 0.3876 s (fifth sphere), 0.5125 s = √3/2 − √2/4 (midpoints of the heart's six edge arcs), 0.6124 s (vertices), 1.0206 s = 5√6/12 (largest sphere inside the union, face directions). The heart reaches 0.3876, 0.5125 and 0.6124 s along face, edge and vertex directions, and the union reaches 1.0206, 1.2196 and 1.6124 s. Inside the flat tetrahedron and the heart, only the inscribed sphere touches four of the eight bounding surfaces; inside the heart alone the largest inscribed sphere is unique \[computed\].

**Soap-bubble angles \[derived\].** Two unit balls with centres s apart cross at 60°; the empty wedge outside both, and the lens corner, are 120°; a flat wall on the bisector plane meets each cap at 120°, the equal double bubble; and the four borders meet at the centroid at 109.47°. At spacing √2 s the wedge is 90° and at √3 s it is 60°, so the 120° holds only at spacing s. This is standard froth geometry (Plateau); no literature search was done for prior use of the construction.

**Along the helix \[computed\].** With a unit ball on every vertex of the BC chain, the high-overlap core has its tips at the helix vertices, so its exact reach from the axis is the helix radius 3√3/10 s = 0.5196 s (scripts sims/helix\_core\_by\_depth.py, helix\_core\_tip.py). The 0.512 s measured on the mesh of the volumetric page is read as this value seen through the mesh grid (sims/volumetric\_core\_check.py); the match with the single-body 0.5125 s above is treated as a coincidence. The author declared the heart edge to be 0.5196 s on 19 December 2026. The volumetric page's text said the core is where four or more bodies overlap, but the surface it draws sits at depth 5 to 6.

**Spheres inside overlaps along the helix \[computed\], exploratory.** For six parents (nine balls) the enumeration of sims/sphere\_lab.html finds spheres of order 2 (radius 0.5 s, 21 of them), order 3 (0.4226 s, 19), order 4 (0.3876 s, 10), order 5 (0.1835 s, 5) and order 6 (0.134 s, 4), and none above order 6. Order 4 has more spheres than the six parents' own fifth spheres, so some come from non-consecutive balls. Exactly, orders 4, 5 and 6 are 1 − √6/4, 1 − √6/3 and 1 − √3/2 (0.3876, 0.1835 and 0.1340 s), from smallest enclosing radii √6/4, √6/3 and √3/2 (sims/order5\_check.py, exact over every subset of the nine balls) \[computed\]. The order-5 value equals the face bulge above exactly, because √6/4 + √6/12 = √6/3; this is an algebraic identity between two constructions, and whether it reflects one common object is untested. Nothing here was preregistered, and no physical reading rests on it.

**Contact rules between bodies, author's declaration \[speculative\].** On 20 and 21 December 2026 the author declared that the parent, each ball and each fifth sphere behave as nested bubbles, with bubble-raft and bubble-packing rules between neighbouring bodies. A contact has three outcomes: rebound (non-coalescing contact), coalescence, and rupture. Rupture is triggered by compressive strain, compression comes from every contact (coalesced or intact, within a parent or between parents), and every part influences the others. The Sphere Lab implements a toy version (strain 1 − d/(r\_i + r\_j) from current radii, iterated to a fixed point, with adjustable thresholds); its numbers are exploration only, are not derived, and were not preregistered (notes/bubble\_mode\_rules\_2026-12-20.md).

## 4. The Boerdijk–Coxeter helix

Chaining the tetrahedron face to face under equal edges gives the Boerdijk–Coxeter (BC) helix. This is a classical object (Boerdijk 1952, Coxeter 1974) \[cited\]; what this paper adds is the explicit derivation from the fork, the connector, and the inner path.

### 4.1 Derivation and parameters \[derived\]

Put the vertices on a cylinder with one screw per step: v\_n = (R cos nθ, R sin nθ, nH). Requiring the edges v\_n v\_{n+1}, v\_n v\_{n+2} and v\_n v\_{n+3} all to have length s gives three equations,

> **|vₙ − vₙ₊ₖ|² = 2R²(1 − cos kθ) + k²H² = s²,  k = 1, 2, 3**

A numerical search from 4,000 random starts finds exactly one solution with R², H² > 0, and it is the BC helix. The sign of θ is free, which gives the two mirror-image helices.

| Quantity | Exact value | Numeric |
| --- | --- | --- |
| cos θ | −2/3 |  |
| Screw angle per tetrahedron | arccos(−2/3) = 2·arctan√5 | 131.8103° |
| Rise per tetrahedron H | s/√10 | 0.3162s |
| Strand radius R | 3s√3/10 | 0.5196s |
| Centroid-path radius | s√2/10 | 0.1414s |
| Centroid-path / strand radius | √6/9 | 0.27217 |

The uniqueness is conditional on the ansatz of one constant screw per vertex. It does not say that BC stacking is the only way to chain tetrahedra, and V2's phrase "uniquely yields" should be read that way.

The earlier identity arccos(−2/3) = π − 2·arctan√2 appeared in a V2 draft and is false (70.53° ≠ 131.81°). The correct closed form is 2·arctan√5. The edge verification, for the record: with R² = 27s²/100 and H² = s²/10, the three squared edges are 9/10 + 1/10, 3/5 + 2/5 and 1/10 + 9/10, each equal to s².

&#91;image: Figure 5. The BC helix: three strands, tetrahedron edges and the centroid path. The black curve is the inner helix of radius s√2/10.\]

*Figure 5. The BC helix: three strands, tetrahedron edges and the centroid path. The black curve is the inner helix of radius s√2/10.*

### 4.2 The helix never closes in flat space \[derived\]

The helix would close only if the screw were a rational multiple of 2π. By Niven's theorem, if θ/π is rational and cos θ is rational, then cos θ is 0, ±1/2 or ±1. Here cos θ = −2/3 is not on that list, so θ/π is irrational. V2 said "almost certainly irrational"; it is a theorem.

### 4.3 The connector \[derived\]

The distance from v\_n to v\_{n+4} is s√(8/3) = 1.633s, inside the fork's range \[0, s√3\]. Both v\_n and v\_{n+4} are at distance s from v\_{n+1}, and the angle they subtend there is arccos(−1/3) = 109.47°, the tetrahedral angle. That equals the angular deficit 2·arcsin(d/2s) at d = s√(8/3), so the connector corresponds exactly to the fork parameter at which the deficit is the tetrahedral angle.

This is an exact relation, but it is weaker than V2 made it. V2 said the parameter d "produces in strict sequence" the Crux, the tetrahedron, the BC connector and the fork closure. Two of those thresholds are structural (d = s and d = s√3). The connector length is one distance among those inside the range, and the relation above is the only thing tying it to the fork. V3 keeps the relation and drops the word "strict".

### 4.4 The inner path and self-similarity \[derived\]

The trail of tetrahedron centroids is a helix on the same axis, with the same screw and rise, at radius s√2/10. Its ratio to the strand radius is exactly √6/9, and three times that ratio is the apex height:

> **3 · (√6/9) = √6/3 = √(2/3) = 0.8165**

The identity is exact algebra. It says the apex height of the tetrahedron is three times the ratio of the inner to the outer radius. The factor 3 matches the three-fold symmetry of the construction, but no argument here shows why it should, so the connection to C₃ is a remark rather than a result. The centroid path is not a second copy of the construction. V2's phrase "self-similar along its own axis" means only that two coaxial helices share a screw and a rise and differ in radius by this ratio.

## 5. Closure on the 3-sphere and the register ladder

The flat BC helix never closes, but the 600-cell contains closed rings of 30 tetrahedra. This section states what is known about that closure, separates it from the flat helix, and restates the "30 = 3×10" relation in its correct form, which is an arithmetic consequence of a continued fraction.

### 5.1 The ring in the 600-cell \[cited\] \[computed\]

The 600-cell has 600 tetrahedral cells on the 3-sphere. Coxeter showed they partition into 20 disjoint closed rings of 30 face-to-face tetrahedra each, and 20 × 30 = 600 (Coxeter 1974; Sadoc and Mosseri 1999). We rebuilt the 600-cell from its 120 vertices, found an exact-cover partition into 20 rings of 30, and traced one ring through its vertices.

The ring is the 3-sphere relative of the BC helix, not the flat helix itself. Along the ring each step advances by 12° in one plane and 132° in the orthogonal plane, so 30 steps give 360° and 3960° = 11 × 360°. The flat screw is 131.8103°. The 0.1897° difference per step is what curvature changes.

### 5.2 The register ladder \[derived\]

Measure the flat screw against the three-fold angle 120°. The ratio is

> **θ\_BC / (2π/3) = 1.098419… = \[1; 10, 6, 4, 2, 2, …\]**

The convergents of this continued fraction are 1/1, 11/10, 67/61, so the best approximations come at n = 1, 10, 61. These are the near-closures V2 found by a blind sweep of n = 1 to 199.

| n | Nearest multiple of 120° | Error n·θ − that multiple |
| --- | --- | --- |
| 1 | 120° | +11.810° |
| 10 | 1320° | −1.897° |
| 61 | 8040° | +0.429° |

V2 left it open whether this ladder is special to θ\_BC. It is not: for any irrational ratio the best approximations are the continued-fraction convergents. What is specific to θ\_BC is the actual list of partial quotients, 1, 10, 6, 4, …

&#91;image: Figure 6. The register ladder: error of n·θ against the nearest multiple of 120° for n = 1 to 199. New record lows occur at n = 1, 10 and 61.\]

*Figure 6. The register ladder: error of n·θ against the nearest multiple of 120° for n = 1 to 199. New record lows occur at n = 1, 10 and 61.*

### 5.3 30 = 3 × 10, restated \[derived\]

The 600-cell ring has screw exactly 132° = 1.1 × 120°, so its ratio is exactly 11/10. The flat ratio 1.0984 is within 0.0016 of 11/10, which is why 11/10 is the second convergent.

Ten steps at 132° give 1320° = 11 × 120°, a return to the three-fold register but not to a full turn. Closing a full turn needs a multiple of 360°, which is three times 120°, so the period triples: 30 = 3 × 10, and 3960° = 11 turns.

V2 stated this as "the gap 0.190° is exactly the n = 10 register error". The two numbers differ by a factor of 10, and the exact statement is:

> **10 (132° − θ\_BC) = 1320° − 10 θ\_BC = 1.8969°**

That is an identity, not independent evidence: ten steps accumulate ten times the per-step gap. The content of the relation is the arithmetic above. What is not derived here is why the 600-cell realises exactly 11/10. That is Coxeter's decomposition, and V3 cites it.

The n = 30 residual of the flat helix is 5.6906°, three times the n = 10 residual, for the same reason.

## 6. Knot and link structure of the closed ring

V2 said the closed ring is the (2,3) trefoil. Computed from the 600-cell's own coordinates, it is not. The spine is an unknot, each strand is an unknot, and the three strands form a link of the T(3,3) type: every pair is linked once. The rail result now rests on an exact calculation (6.2); the numerical results in 6.1 agree with it. None of this has been checked by a topologist.

### 6.1 Results \[computed\]

| Object | Result | How obtained |
| --- | --- | --- |
| Spine (closed curve through the 30 steps) | Unknot: a (1,11) curve on a torus of radii 0.947274 and 0.320426 | Step angles 12° and 132° give windings 360° and 3960° = 11 × 360° over 30 steps |
| One rail (vertices 3k + r, 10 per rail) | Unknot | Traced from 600-cell coordinates |
| Two rails of one ring | Hopf link, Lk = ±1 | Gauss linking integral |
| All three rails | Consistent with T(3,3): 3 components, simplified from 8 crossings to 6, every pairwise linking number −1 | SnapPy; compared with the closure of the braid (σ₁σ₂)³ on crossing count and linking matrix only |

The sign of each linking number depends on the orientation chosen for each curve and on the chirality of the ring, so only the magnitude is meaningful. The sign −1 matches the mirror image of the reference braid.

&#91;image: Figure 7. The three rails of one BC ring in the 600-cell (stereographic projection to 3D), with the spine in grey. Each rail is an unknotted decagon; each pair is linked once. This replaces V2's trefoil figure.\]

*Figure 7. The three rails of one BC ring in the 600-cell (stereographic projection to 3D), with the spine in grey. Each rail is an unknotted decagon; each pair is linked once. This replaces V2's trefoil figure.*

### 6.2 Why the rails link as they do \[derived\] \[cited\]

Write the 120 vertices of the 600-cell as unit quaternions. An exact calculation in Q(√5), over every ring in both directions of travel, shows three things (script: sims/hopf\_check.py):

1. The step-by-3 map is multiplication on one side, left or right according to the chirality of the ring, by a unit quaternion with real part cos 36°.
2. The ten vertices of each rail lie in one plane through the centre, so on one great circle.
3. The three great circles of a ring are distinct.

Orbits of one-sided multiplication by such a one-parameter subgroup are fibres of a Hopf fibration (Hopf 1931). Define each rail as the closed path of minor great-circle arcs through its ten vertices. The three rails are then three distinct fibres of one fibration. Each is therefore an unknot, and three fibres form the torus link T(3,3). This argument does not use SnapPy.

The geometry appears to be already known: the rings of the 600-cell are described elsewhere as a discrete Hopf fibration (Wikipedia, "Boerdijk–Coxeter helix"). V3 claims a check of it, not a new result.

The argument in V2 does not hold. It said that a period of 30 and three-fold symmetry force winding numbers 2 and 3, and that gcd(2,3) = 1 then gives the trefoil. Nothing in that argument fixes the windings, and the computed windings are 1 and 11 for the spine.

### 6.3 All 240 rings and the links between them \[computed\]

The 600-cell contains 240 BC rings. Every ring has the same torus radii as above, and each ring lies on its own torus: no two rings share one, and the tori are not nested.

The rings share vertices (each vertex lies in 5 rings), and linking is defined only for disjoint curves. Within one partition of the 600-cell into 20 rings:

- 34 spine pairs have no shared vertex, and every one has |Lk| = 1.
- 1,326 rail pairs have no shared vertex, and every one has |Lk| = 1.
- 156 spine pairs and 384 rail pairs share vertices and were skipped.

The result for disjoint pairs is what the Hopf-fibre picture predicts. For rails the skipped pairs are explained: each rail is one of the 72 great decagons of the 600-cell (checked exactly, sims/decagon\_rails\_check.py). Two distinct great circles of the 3-sphere are disjoint exactly when their planes meet only at the origin, and disjoint great circles always link once (standard). Of the 2,556 pairs of distinct decagons, 1,656 are disjoint and so link once, and 900 intersect, so linking is undefined for them, not merely skipped. This does not cover the spines, which are not great circles.

### 6.4 What would settle it

The SnapPy comparison in 6.1 used only crossing count and linking matrix and does not identify the link by itself; the identification rests on 6.2. What remains is a topologist's reading of that argument and a proper literature reference for it. The spine's step angles of 12° and 132° are also confirmed exactly (sims/spine\_check.py, all 480 directed rings); that the 30-gon through them is a (1,11) curve on a torus, hence an unknot, then follows from the standard fact that a torus curve winding once in either direction is unknotted.

## 7. Packing and the void

V2 reported that bundles of BC helices pack at spacing 2R and that the three-fold void of a single unit drops to 0.0% when seven bundles meet. The packing geometry is sound. The void result is not yet well enough defined to carry the headline V2 gave it, and this section says what is missing.

### 7.1 Hexagonal packing of strands \[derived\]

A BC helix fits inside a cylinder of radius R = 3s√3/10. The densest packing of equal cylinders is hexagonal, at centre spacing 2R = 1.039s: six helices around one. In that arrangement an outer strand is tangent to the inner cylinder, since 2R − R = R. V2 called the seven-bundle a BC helix at scale 2s, with the same 1:2 ratio as the dual compound. That claim has no derivation in V2. A bundle has a six-fold cross-section and a BC helix a three-fold one, so V3 treats the 1:2 rule as a construction for building the next level, not a theorem.

### 7.2 The writhe series \[conditional\]

The writhe per tetrahedron of the BC helix is Wr = Hθ/ℓ = 33.71°, where ℓ = √(R²θ² + H²) is the arc length per step. If each stacking level adds half the writhe of the one before, the total approaches

> **T\_eff = θ (1 + 2H/ℓ) = 199.23°**

The arithmetic is checked: 131.81° + 2 × 33.71° = 199.23°. The halving rule is an input, so V2's label "derived" becomes **conditional**. The limit is never reached at finite depth because every partial sum of a geometric series with ratio ½ is below it. No closed form for 199.23° is known.

### 7.3 The void of a single unit \[open\]

V2 reports that a single isolated unit is about 19% void, that the void lies entirely on the skin (radius above 1.0s), that it comes in three openings 120° apart, and that the interior is solid to the core. The project's June 29 summary gives a different number, 16.9%, for a reverse ray trace from the caustic. These may be different quantities, but no document says so.

The definition of "void" is missing from the record: the region it is measured in, the length of helix, and the sampling rule. V3 therefore tested one explicit definition \[computed\]. Take 80 BC vertices, each carrying a ball of radius s. Sample points uniformly in a cylinder about the axis, over the middle 30% of the helix, and call a point void if it is farther than s from every vertex.

| Region around the axis | Void fraction |
| --- | --- |
| Radius 0 to 1.0s | 0.0% |
| Radius 1.0s to 1.3s | 7.6% |
| Radius 1.3s to 1.612s | 74.5% |
| Whole cylinder out to 1.4s | 8.5% |
| Whole cylinder out to 1.612s | 28.1% |

This reproduces V2's qualitative picture: the interior is solid and the void lies on the skin. The headline figure depends on the cutoff radius. V2's plot (Figure 8) runs out to 1.5s, and at that cutoff this definition gives 17.1%. That is close to the 16.9% in the June 29 notes and a little below V2's 19%, so the definition may be near the original, but it is not confirmed. V3 therefore restates none of the three figures as a result.

&#91;image: Figure 8. The void of a single unit (V2 Figure H.2): cross-section down the axis (left), void fraction against radius (centre), and void by angle (right). The radial axis stops at 1.5s.\]

*Figure 8. The void of a single unit (V2 Figure H.2): cross-section down the axis (left), void fraction against radius (centre), and void by angle (right). The radial axis stops at 1.5s.*

### 7.4 "The void is the join" \[open\]

V2 packed seven bundles at spacing 2R = 1.039s and found the central unit's void falling to 0.0%, with neighbours filling every gap. Two things make that headline weaker than it reads.

- **Overlap is built in.** The body is a union of balls of radius s. Helix axes 1.039s apart carry vertices on cylinders of radius 0.52s, so many vertices of adjacent helices are closer than 2s and their balls overlap. A union that covers its own gaps may come from overlap alone. The result is a statement about covering, not about tiling or exact docking.
- **A control shows 0.0% is not special to 2R.** Using the definition in 7.3, V3 placed one helix at the centre and six around it at a common spacing, and measured the void in the central cylinder out to 1.612s \[computed\]. The void is 0.0% at every spacing tested from 0.6s to 2.0s, which includes 2R = 1.039s. It is 0.02% at 2.1s, 0.26% at 2.2s, 8.4% at 2.6s and 26.9% at 3.0s (Figure 9).

Under this definition any neighbour within about 2s covers the central gaps, because a ball of radius s covers every point within s of its centre. The result at 2R lies well inside that range and is not evidence that hexagonal close packing is the point where the void closes.

&#91;image: Figure 9. Void in the central cylinder (radius 1.612s) for one helix (left, by distance from the axis) and for seven helices as the spacing varies (right). The dashed red line is 2R = 1.039s; the dotted line is 2s.\]

*Figure 9. Void in the central cylinder (radius 1.612s) for one helix (left, by distance from the axis) and for seven helices as the spacing varies (right). The dashed red line is 2R = 1.039s; the dotted line is 2s.*

The viewer built in this project (Skeleton Skin) shows docked copies and the openings they fill, which is a good picture of the idea. A picture is not the control.

&#91;image: Figure 10. Seven bundles at spacing 2R (V2 Figure H.5): overlap depth, bright where dense. Green crosses mark the bundle axes.\]

*Figure 10. Seven bundles at spacing 2R (V2 Figure H.5): overlap depth, bright where dense. Green crosses mark the bundle axes.*

**What survives.** The void of a single unit lies on its skin, and neighbours placed within about 2s cover it. That follows from the construction, but V3 has not tested whether it differs from a generic helix of overlapping balls, and has not tested the three-fold angular structure of the openings. Both are open.

## 8. Frustration pressure and chirality

This section holds the one conditional response law and the one result about handedness. The law is a geometric curve with an assumed scale. The chirality result says the assumption cannot choose a hand.

### 8.1 The frustration pressure \[conditional\]

The fork's angular deficit is δ(d) = 2π/3 − θ(d) = 2·arcsin(d/2s). Its rate of change is dδ/dd = 1/√(s² − d²/4), which runs from 1/s at d = 0 to 2/s at d = s√3. The area enclosed by the two arms is A(d) = ½ d² sin θ(d). Dividing the rate by the area, with one assumed scale k (energy per unit deficit, magnitude only), gives

> **P(d)/k = \[ 1 / √(s² − d²/4) \] / \[ ½ d² sin θ(d) \]**

The shape follows from θ(d). The scale k is assumed, so the law is conditional and assigns no physical magnitude. It connects to no measured system.

P diverges at both ends, d → 0 and d → s√3, because the area vanishes there; the arm force stays bounded. Between them |P| has a single minimum, the soft point. Recomputed in V3:

> **d/s = 1.20030,  θ = 46.24°,  |P|/k = 2.403**

The soft point lies within 0.025% of d = 6s/5, but it is not equal to it. The derivative of |P| at exactly 1.2s is −4.15 × 10⁻³, not zero, and the soft point has no simple closed form. The proximity is a near-coincidence and a **null** for any identity.

&#91;image: Figure 11. The frustration pressure P(d)/k on a log scale, with the soft point marked.\]

*Figure 11. The frustration pressure P(d)/k on a log scale, with the soft point marked.*

The 1/d² behaviour near d = 0 comes from the area element, which grows as d². It is the geometry of areas, not an inverse-square force law, and nothing here derives one.

### 8.2 Chirality \[derived\]

The construction does not choose a hand, and cannot. The three-circle assumption is unchanged by reflection. The lift to a tetrahedron has two mirror-image completions, at heights ±s√(2/3). The helix equations in Section 4 fix cos θ = −2/3 and leave the sign of θ free, which gives both enantiomers. On the 3-sphere, the reflection symmetry of the 600-cell exchanges the left-isoclinic and right-isoclinic families of rings.

So handedness is a symmetry of the construction, and V3 treats it that way: either hand is an equally valid instance. Statements in earlier project notes that the helix is "right-handed" record the convention of a piece of code, not a property of the geometry, and should not be read as a result. Any claim that depends on a particular hand needs an extra input that this paper does not have.

## 9. What is classical, what is new, what is speculative

Most of the geometry is classical or elementary. The new material is the framing and the controls in this revision. The physical readings are not part of what the paper claims.

### 9.1 Provenance

| Item | Provenance | Note |
| --- | --- | --- |
| Reuleaux triangle, constant width | Classical (Reuleaux 1876) |  |
| Regular tetrahedron on an equilateral triangle; Reuleaux tetrahedron as the intersection of four balls | Classical |  |
| BC helix, its parameters, its aperiodicity | Classical (Boerdijk 1952; Coxeter 1974); Niven's theorem | Derived again here from the fork |
| 600-cell as 20 rings of 30 tetrahedra | Classical (Coxeter 1974; Sadoc and Mosseri 1999) | Rebuilt and checked here |
| Rails of a ring as Hopf fibres | Likely known | V3 has not searched the literature |
| Fork law θ(d) from the retained circles | Elementary; the one-parameter framing is this project's |  |
| √6 body geometry, inner-path ratio √6/9 | Elementary; checked numerically |  |
| Register ladder 1, 10, 61 | Generic continued-fraction fact | Not specific to θ\_BC |
| Rail link T(3,3) | Known geometry (discrete Hopf fibration); checked exactly here | Section 6.2 |
| Spine winding (1,11) | Step angles checked exactly here; torus-knot fact is standard | Section 6.4 |
| Frustration pressure | This project's, conditional | Assumed scale k |
| Void and join | This project's, open | Control in Section 7 weakens the headline |

### 9.2 Physical and interpretive readings \[speculative\]

The following appear in project notes, other drafts, or the viewer. They are kept out of the claims above because each lacks a mechanism or a prediction that could fail.

- **Rotation-curve fits.** A geometric density profile with k = 3.284 fitted to 175 SPARC galaxies gives a median χ²/dof of 1.22. No derivation of 3.284 appears in V2 or in the notes read for this revision, no baseline with the same number of free parameters has been run, and the RAR comparison is still pending. It is unverified whether the fit imports a Newtonian gravity law.
- **Inverse-square law.** Not derived anywhere in the record. The nearest contacts are solid angle (4 × π sr = 4π) and the d⁻² behaviour of the area element in Section 8, which is not a force law.
- **Physical constants.** Drafts that attach mass scales or coupling values to s have been found to contain numeric errors and are excluded.
- **Other frameworks.** Parallels to the Electric Universe "Dougherty set", to Stoner's This/not-This framework, and to toroids-on-toroids are resemblances. None has a derivation connecting it to this construction.
- **The biological look.** The Skeleton Skin viewer's heart colouring and heartbeat are cosmetic. The viewer labels which layers are derived (overlap-depth nucleus, strands, tetrahedron edges, centroid path, docking geometry) and which are not.

The working rule throughout is that geometry supplies structure, not substance. A resemblance between this structure and a physical system becomes a claim only when it comes with a mechanism and a number that could turn out wrong.

## 10. Corrections, nulls and open problems

Fifteen statements in V2 or the project notes change in this revision. Two of them, the trefoil and the conserved "deficit of one", were headline claims.

### 10.1 Corrections to V2 and the project notes

| # | Earlier statement | V3 | Section |
| --- | --- | --- | --- |
| 1 | S³ closure is the (2,3) trefoil; the June 29 notes say T(3,11) | Spine is an unknot; each strand an unknot; three strands form a T(3,3)-type link \[computed\] | 6 |
| 2 | One property, a deficit of exactly one, is conserved at every scale \[derived\] | Three different facts; the unifying claim is analogical | 2.4 |
| 3 | d produces the Crux, tetrahedron, connector and closure "in strict sequence" | Two structural thresholds; the connector relation is exact but weaker | 4.3 |
| 4 | dθ/dd at d = s is −1/(s√3) | −2/(s√3), checked numerically | 2.1 |
| 5 | The 0.190° gap is exactly the n = 10 register error | Ten times the gap is the n = 10 error; an identity | 5.3 |
| 6 | Screw is "almost certainly" irrational | Irrational by Niven's theorem | 4.2 |
| 7 | Whether the ladder 1, 10, 61 is special to θ\_BC is open | It is generic to any irrational ratio | 5.2 |
| 8 | Writhe limit 199.23° is derived | Conditional on the halving rule | 7.2 |
| 9 | The third arm was hidden for 150 years by a drawing convention | Dropped; no evidence | 2.3 |
| 10 | Radii 0.388 and 1.612 are "along the vertex direction" | Extremes in different directions (face centres, vertices) | 3.2 |
| 11 | A unit is 19% void and seven bundles at 2R give 0.0% | Definition missing; 0.0% holds for all spacings 0.6s to 2.0s | 7.3, 7.4 |
| 12 | Chaining "uniquely yields" the BC helix | Unique under a one-screw-per-vertex ansatz | 4.1 |
| 13 | A seven-bundle is a BC helix at scale 2s | A construction rule, not a derived result | 7.1 |
| 14 | Helix is "right-handed" (June 29 notes, vertex-geometry note) | A code convention; handedness is a symmetry | 8.2 |
| 15 | Reuleaux n-gon fork angle is 360/n (June 29 notes) | The corner angle is 180° − 180°/n, and the fork law generalises to θₙ(d) = (π − π/n) − 2·arcsin(d/2s), with the arms meeting at d = 2s·cos(π/2n); constructed explicitly for n = 3, 5, 7, 9, agreeing to 10⁻¹⁵ rad (sims/reuleaux\_ngon\_fork.py). 360/n is the central angle of the polygon, which is a different quantity. | 10.3 |

Two code items follow from row 14. The "Right" button and the per-level sign in fork\_build\_simulation.html are mislabelled, and the knot explorer and notes that state the trefoil or T(3,11) need the same correction.

### 10.2 Null results kept

- **Inner-edge compression.** An external derivation claimed a 13.95% inner-edge compression forces flat-space closure at 30. In V2, shifting the screw from 131.81° to 132.0° with the outer edge pinned needed the inner edge to stretch by 0.15%, the opposite sign. The value 0.8605 was the centroid-path ratio (√6/9)·√10 ≈ 0.861, misattributed. Not re-run in V3.
- **The soft point is not 6s/5.** Section 8.1.
- **No lower bound from containment**: the Crux is an arc-count statement, not a metric one.
- **No twist from a single symmetric rolling tetrahedron**: the deficit is zero in the symmetric case.
- **The BC axis is straight in flat space.** The 3D non-closure is not a visualisation error.
- **The approximate fork-gradient twist** gives an inter-layer edge of 0.860s, not s, so it is not the BC screw.
- **Corrected slips**: the centroid does not lie on any fork arm; the third-arm inclination is 54.74° from horizontal, not 35.26°; the identity arccos(−2/3) = π − 2·arctan√2 is false.
- **From the June 29 notes**: a 90° fork-arm result was a vertex-computation error and became 60°; all three strands have identical path length; fork opening and closing rates are equal; the apparent centrality of one strand was a camera effect.

### 10.3 Open problems

1. A topologist's reading of the argument in 6.2, and a peer-reviewed reference for the rails as Hopf fibres.
2. Linking of spine pairs that share vertices (settled for rails, see 6.3), which is undefined as posed and needs a definition such as pushing curves off.
3. A stated definition of "void", and the three-fold angular structure of the openings. Update 18 December 2026: with void taken as the region of lowest overlap depth (not zero), at matched vertex density the BC helix is not distinguished from helices of other screw angles, either in mean depth by radius or in the size and connectivity of the depth-1 and depth-2 regions within 0.9s of the axis (sims/overlap\_depth\_by\_screw.py, sims/overlap\_region\_by\_screw.py; one radius, one grid, thresholds chosen by me). The three-fold angular structure was tested the same day (prereg\_three\_openings\_2026-12-18, sims/three\_openings\_scan.py): across screw angles 90 to 170 degrees at matched density, three-fold power peaks near 120 degrees, and the BC angle ranks 67, 23 and 24 of 82 at the three radii tried, so it is not special (0 of 3 predictions).
4. Why two classes of intersection points, with identical arc-count, behave differently (V2 Question B.1). V2 never defines the fork at an external point, so the question may not be well posed.
5. A closed form for the effective twist 199.23°, and a derivation, if one exists, of the halving rule.
6. Frontier behaviour of the self-similar scaling, where units are partial and unjoined.
7. The Reuleaux n-gon family: whether a void and join analogue exists for n = 5 and 7 (the fork-angle formula is settled, see correction 15). Update 18 December 2026: taking the 3D unit as the n-gon with an apex D at distance s from every vertex (apex carries a ball; the unit is not equidistant and is not a regular polytope), the circumradius is 0.5257s for n = 5 and 0.5129s for n = 7, the apex height 0.8507s and 0.8585s, and the core bulges past the hull faces by 0.1493s and 0.1415s (0.1835s for n = 3, reproduced) (sims/reuleaux\_ngon\_unit.py, sampled; not yet a derivation). What plays the role of the helix is not yet decided.
8. The fifth-sphere chain along the helix (update 20 December 2026: by arithmetic, with unit balls on the BC helix each fifth sphere overlaps its next two neighbours on each side and not the third, and every axis point lies inside two or three fifth spheres, so there is no empty tube; centres are 0.4082, 0.6667 and 0.9526 s apart for steps of 1, 2 and 3 parents; script: sims/fifth\_sphere\_chain.py). Still open: how the layers of Section 3.4 extend along the helix, and the quantitative form of the contact rules declared in Section 3.4 (the strain law and thresholds of the toy model are placeholders; to be preregistered before any run).
9. For any physical reading, a mechanism and a prediction that could fail, including the RAR comparison with a baseline of equal freedom.

## Appendix: reproduction and references

Every number in Sections 2 to 8 can be reproduced with the two scripts below (Python with numpy and scipy). The 600-cell ring, linking and SnapPy computations of Section 6 use a longer script, bc\_ring\_check.py, which is printed in full in the earlier note "Knot and link structure of the Boerdijk–Coxeter ring in the 600-cell". The 240-ring and cross-ring checks extend it. The exact check in 6.2 is sims/hopf\_check.py (Python, no extra packages).

### A.1 Fork, helix, register, body, writhe, soft point

```python
import numpy as np
from math import *
from scipy.optimize import minimize_scalar
deg = 180/pi
th = lambda d: 2*pi/3 - 2*asin(d/2)               # s = 1
print(th(0)*deg, th(1)*deg, th(sqrt(3))*deg)      # 120, 60, 0
h = 1e-6; print((th(1+h)-th(1-h))/(2*h), -2/sqrt(3))   # slope at d = s
t = acos(-2/3); R = 3*sqrt(3)/10; H = 1/sqrt(10)
v = lambda n: np.array([R*cos(n*t), R*sin(n*t), n*H])
print([np.linalg.norm(v(k)-v(0)) for k in (1, 2, 3)])   # all 1
r = t/(2*pi/3); x = r; cf = []
for _ in range(6):
    a = int(x); cf.append(a); x = 1/(x-a)
print(r, cf)                                      # 1.098419, [1,10,6,4,2,2]
for n in (1, 10, 30, 61):
    print(n, round(n*t*deg/120)*120 - n*t*deg)    # register errors
print(132 - t*deg, 10*(132 - t*deg))              # 0.1897, 1.8969
l = sqrt(R*R*t*t + H*H)
print(H*t/l*deg, t*(1 + 2*H/l)*deg)               # 33.71, 199.23
P = lambda d: abs(1/sqrt(1-d*d/4)/(0.5*d*d*sin(th(d))))
m = minimize_scalar(P, bounds=(0.3, 1.6), method='bounded', options={'xatol': 1e-12})
print(m.x, th(m.x)*deg, m.fun)                    # 1.2003, 46.24, 2.403
```

### A.2 Void profile and spacing control (definition of 7.3)

```python
import numpy as np
from math import *
from scipy.spatial import cKDTree
t = acos(-2/3); R = 3*sqrt(3)/10; H = 1/sqrt(10)
def helix(N, x0=0, y0=0):
    n = np.arange(N)
    return np.c_[x0 + R*np.cos(n*t), y0 + R*np.sin(n*t), n*H]
def void(centers, rmax, zlo, zhi, N=300000):
    g = np.random.default_rng(0)
    rho = rmax*np.sqrt(g.uniform(size=N)); a = g.uniform(0, 2*pi, N)
    P = np.c_[rho*np.cos(a), rho*np.sin(a), g.uniform(zlo, zhi, N)]
    return 1 - (cKDTree(centers).query(P)[0] <= 1.0).mean()
zlo, zhi = 80*H*0.35, 80*H*0.65
for sp in (0.8, 1.0, 1.039, 1.2, 1.5, 1.8, 2.2, 2.6, 3.0):
    C = np.vstack([helix(80)] + [helix(80, sp*cos(k*pi/3), sp*sin(k*pi/3)) for k in range(6)])
    print(sp, void(C, 1.612, zlo, zhi))
```

The void numbers depend on the random sample, so the last digit can vary by seed.

### A.3 Figures

Figures 4, 8 and 10 are V2's renderings, re-used from the project (interior\_architecture.png, void\_structure\_plot.png, packed\_bundles.png). The other figures were generated for V3 with scripts of the same form as those above. V2's trefoil figure (E.1) is not reproduced because the claim it illustrated is withdrawn; Figure 7 replaces it. Other V2 figures are not re-used: fork\_3d\_solid\_angle.png shows a 3D arm angle of 90° at d = 0 that V3 could not reconcile with the fork law, and the June 29 notes record a 90° arm result as an error. The others illustrate material that V3 does not restate.

### A.4 References

Boerdijk, A. H. (1952). Some remarks concerning close-packing of equal spheres. Philips Research Reports, 7, 303–313.

Coxeter, H. S. M. (1974). Regular Complex Polytopes. Cambridge University Press.

Culler, M., Dunfield, N. M., Goerner, M. and Weeks, J. R. SnapPy: a computer program for studying the geometry and topology of 3-manifolds.

Hopf, H. (1931). Über die Abbildungen der dreidimensionalen Sphäre auf die Kugelfläche. Mathematische Annalen, 104, 637–665.

Niven, I. (1956). Irrational Numbers. Carus Mathematical Monographs 11, Mathematical Association of America.

Reuleaux, F. (1876). Theoretische Kinematik. Vieweg, Braunschweig.

Sadoc, J. F. and Mosseri, R. (1999). Geometrical Frustration. Cambridge University Press.

Yaglom, I. M. and Boltjanskii, V. G. (1960). Convex Figures. Holt, Rinehart and Winston.
