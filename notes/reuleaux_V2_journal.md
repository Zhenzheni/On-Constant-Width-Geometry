**The Three-Armed Fork:**

*A Generative Parameter for Planar, Spatial, and*

*Topological Structure from the Reuleaux Construction*

Version 2

Chris Peterson    Chris Turner    Timothy Furner

June 2026

**Abstract**

At each vertex of the Reuleaux triangle, three generating circles define a *three-armed fork*: two arms in the base plane and one rising off-plane at arctan(√2) = 54.74°. The fork is governed by a single continuous parameter *d*, the distance from the vertex along each arm, with opening angle θ(d) = 2π/3 − 2·arcsin(d/2s). This parameter is generative rather than diagnostic: as *d* increases from 0 to s√3 it produces, in strict sequence, the Crux (an arc-count barrier at every intersection), the regular tetrahedron, the Boerdijk–Coxeter (BC) helix connector, and the planar fork closure. Chaining the tetrahedral state under a constant-edge constraint uniquely yields the BC helix (screw arccos(−2/3), rise s/√10); in the 3-sphere this closes after thirty tetrahedra as the (2,3) trefoil, while in flat space it never closes. A single structural property — a deficit of exactly one, conserved at every scale — underlies the entire chain. **This version additionally establishes: **the real membrane body, which bulges 0.184s past the idealized tetrahedron with cap geometry built from √6; the relation 30 = 3×10 linking the trefoil period to the helix's first near-closure register through the three-fold symmetry; the self-similar inner path at exact ratio √6/9; and a packing result in which the three-fold void of a single unit becomes, exactly, the join between units. All results are derived from standard Euclidean geometry under one load-bearing assumption — that the generating circles are retained — with conditional and open results labelled as such throughout.

**Keywords: **Reuleaux triangle · Boerdijk–Coxeter helix · geometric frustration · constant width · trefoil knot · self-similar packing · tetrahedral geometry

**Contents**

*(In Word: right-click the table above and choose “Update Field” to populate page numbers.)*

# **1. Introduction**

The Reuleaux triangle is among the most familiar objects in elementary geometry: the simplest curve of constant width other than the circle, constructed from three circular arcs, each centred at the opposite vertex of an equilateral triangle. Its standard treatment retains those three arcs and discards the three full circles that generate them. This is a drawing convention, not a mathematical necessity — and it is consequential. With the circles removed, only two of the three arms meeting at each vertex remain visible; the third, which rises out of the plane, has nothing in the base plane to lie on and simply disappears from view.

This paper follows the consequence of the opposite choice. We retain the generating circles in full — the single load-bearing assumption of the entire construction — and follow the structure it specifies to its end. The object that results is a **three-armed fork** at each vertex, governed by one continuous parameter *d*. That parameter turns out to be generative: it does not merely describe the construction, it produces, at threshold values, each discrete structure in a sequence running from a planar barrier through three-dimensional space into the topology of closed curves on the 3-sphere.

A single property recurs at every level of this sequence. At each scale the construction falls exactly one element short of closing within its own dimension — the planar fork approaches but never reaches 120°; the spatial helix screws forever without repeating in flat space — and closure becomes available only by lifting to the next dimension, where the same deficit reopens one level higher. We call this property the **Crux**, and the central claim of the paper is that it is not several phenomena that happen to resemble one another but one property, conserved across the construction.

The paper is organized as a **spine and addenda**. The main body (Sections 2–4) states each major derivation in sequence, with a single master figure showing how the parts connect; it is the map of the construction. Each part then refers to a self-contained **addendum** (A–H) carrying its full derivation, figures, and connections. Standard appendices follow. Every result is labelled at the point of entry — ** [derived] **from the single assumption with no added input; ** [conditional] **requiring one flagged assumption; ** [cited] **relied on from external work; ** [null] **a tested negative kept as a result; ** [open] **not yet resolved — so that the derived core is never diluted by conditional or newer material, which is present in full but clearly marked.

Version 2 preserves the submission-grade core of Version 1 and incorporates results established since: the real bulged membrane body and its √6 cap geometry (Addendum C), the register relation 30 = 3×10 (Addendum E), the self-similar inner path (Addendum G), and the void-is-the-join packing result (Addendum H). Each enters at the same evidential standard as the original core.

# **2. The Construction at a Glance**

Figure 1 is the wiring diagram of the whole construction. One assumption sits at the root; every part follows by standard Euclidean geometry. The Crux is marked where it recurs. Node colour encodes status: green is derived and submission-grade, amber carries one assumption, purple is strong but newer with open threads.

***Figure 1. ****The master connection diagram. Parts A–H are the addenda; arrows are derivation dependencies; the Crux recurs at every scale. One assumption (retain the generating circles) sits at the root.*

# **3. The Spine: Major Derivations in Sequence**

Each result below is stated plainly and points to its addendum, where the full derivation and figures appear. This section is the map; the addenda are the territory.

## **3.1 The single assumption**

**Assumption (retain the generating circles).  **The three generating circles of the Reuleaux triangle are treated as geometrically present in their entirety, not as scaffolding discarded after the arcs are drawn. This is a choice about what to include, not a mathematical necessity; all subsequent results depend on it. ** [assumed] **

## **3.2 The fork and the Crux**

At each vertex the retained circles define a three-armed fork with opening angle θ(d) = 2π/3 − 2·arcsin(d/2s), governed by one parameter d ∈ [0, s√3]. The 120° limit is approached but never reached: at every intersection point exactly two of three circles are present, an arc-count deficit of one that no metric argument resolves — the **Crux**. Full derivation in Addendum A. ** [derived] **

## **3.3 The hexagram and the 2:1 ratio**

Reading the fork at all three vertices gives six intersection points — three vertices, three external — in exact 2:1 centroid-distance ratio, forming a regular hexagram with the inner and outer triangles in the medial relationship. The ratio 2 enters here and recurs throughout. See Addendum B. ** [derived] **

## **3.4 The forced 3D lift and the real body**

The Crux forbids in-plane closure, forcing a fourth point off-plane: the three circles become four spheres, and the regular tetrahedron is the d=s state of the fork. The membrane — inside some but not all four spheres — is the three-dimensional analogue of the two-but-not-three Crux. **New in V2:** the real body bulges 0.184s past the idealized tetrahedron at each face, with cap geometry built from √6. See Addendum C. ** [derived] **

## **3.5 The Boerdijk–Coxeter helix**

Chaining the tetrahedron face-to-face under the constant-edge constraint uniquely produces the BC helix: screw arccos(−2/3) = 2·arctan(√5) ≈ 131.81° per tetrahedron, rise s/√10, strand radius 3s√3/10, all edges exactly s. The fork arm is the connector between consecutive tetrahedra. See Addendum D. ** [derived] **

## **3.6 Closure — disentangled**

In S³ the helix closes after exactly 30 tetrahedra as the (2,3) trefoil; in flat ℝ³ it never closes, the screw being incommensurate with 2π. The flat object's own near-closures form the ladder 1, 10, 61. **New in V2:** 30 = 3×10 — the trefoil period is the three-fold echo of the first near-register. See Addendum E. ** [derived] **** [open] **

## **3.7 The inner path and self-similarity**

The tetra-centroid trail is itself a helix, coaxial with the vertex helix, radius s√2/10, with inner/outer ratio exactly √6/9; the spine is the body scaled by √6/9 on the same axis. The identity 3×(√6/9) = √(2/3) ties the self-similarity constant to the apex height. See Addendum G. ** [derived] **

## **3.8 Frustration pressure**

The fork's angular deficit is a geometric frustration; it yields a pressure response law whose entire shape is derived from θ(d), with a single assumed scale k. The law diverges at both non-closing boundaries and has a soft point at d/s ≈ 1.2003. This is the one part carrying an assumption beyond the single one above. See Addendum F. ** [conditional] **

## **3.9 Fractal packing and the void-is-the-join**

Hexagonal close-packing of BC helices produces a self-similar fractal at ratio 1:2, with writhe accumulating to a limit (≈199.23°) never reached at finite depth. **New in V2:** a single unit is ≈19% void, sitting in three openings on its skin; when units pack, these openings are filled exactly by neighbours. The void is the join. See Addendum H. ** [derived] **** [open] **

# **4. The One Structural Fact**

At each level the construction is exactly one element short of closing within its own dimension. The fork approaches 120° and never arrives; the helix screws forever and never repeats in flat space; closure becomes available only by lifting to the next dimension, which reopens the same deficit one level higher. The Crux is not four separate phenomena that resemble one another — it is one property, conserved across the construction: no closure exists within the native dimension, and the shortfall is always exactly one. This is a property of this construction, derived from its geometry. It is not advanced as a law of physics, a theorem about geometry in general, or a principle beyond the object studied. ** [derived] **

# **Addendum A — The Fork and the Crux**** [derived] **

**Scope.  **The full fork angle law, the Crux theorem, the third arm, and the account of how the fork was concealed by a drawing convention.

### **A.1 The fork**

Let A=(0,0), B=(s,0), C=(s/2, s√3/2), with three circles K_A, K_B, K_C of radius s centred at the vertices. At vertex A, circles K_B and K_C both pass through A; for d ∈ (0, s√3] the two in-plane arms run to points on K_B and K_C at distance d from A. The full intersection algebra is given in Appendix A.

***Figure A.1. ****The Reuleaux triangle as three generating circles retained in full — the single assumption. The three vertices are the pairwise intersections of the circles.*

### **A.2 The fork angle law**

Setting u=d/s and u=2sinφ, the angle between the two in-plane arms reduces (full derivation in Appendix B) to:

theta(d) = 2*pi/3 - 2*arcsin(d/2s),   d in [0, s*sqrt3]        (A.1)

Key values: θ(0) → 120° (the limit, never reached); θ(s) = 60° (arms reach B and C exactly); θ(s√3) = 0 (fork closes at the external intersection). The gradient dθ/dd at d=s is −1/(s√3), the quantity that later drives the helical twist. ** [derived] **

***Figure A.2. ****The fork sweep θ(d): the three arms open and close as the single parameter d runs. Two arms (red, blue) lie in the base plane; the third (gold) rises off-plane.*

### **A.3 The Crux**

**Theorem (the Crux).  **At every one of the six intersection points of the three circles, exactly two of the three circles are present; no Reuleaux triangle has identity (all three arcs) at any intersection point. The barrier is arc-count, not scale. At vertex A: K_B and K_C pass through A; K_A does not. Arc-count = 2/3. The limit d→0 collapses the fork to a structureless point — a limit, not an occupiable position. ** [derived] **

### **A.4 The third arm and how the fork was hidden**

The fork has a third arm: the segment A→D toward the apex D=(s/2, s/(2√3), s√(2/3)) of the tetrahedron the Crux forces off-plane, rising at inclination arctan(√2) = 54.74° from horizontal (see equation A.1 for the in-plane law and Appendix F for the related angles). Projected onto the base plane it appears as a point at the centroid — invisible as a directed object from a 2D viewpoint. This is the geometric reason it went unremarked: the standard convention retains the arcs and discards the generating circles, and with the circles gone the third arm has nothing in the plane to lie on. It was never inaccessible; it was behind a drawing convention. ** [derived] **

***Figure A.3. ****The complete fork. (Top-left) 2D projection — the gold third arm vanishes to the centroid. (Top-right) the 3D fork. (Bottom-left) d as generative parameter: each structure appears at a threshold value. (Bottom-right) side elevation — the third arm rises at arctan(√2) = 54.74°.*

# **Addendum B — The Hexagram and the 2:1 Ratio**** [derived] **

**Scope.  **The six intersection points, the exact 2:1 centroid ratio, the medial / dual-compound relationship, and the two functional classes with their open question.

### **B.1 The six intersection points**

Subtracting the circle equations pairwise ( Appendix A) gives six points: the three triangle vertices A, B, C (Type 1) and three external points P_AB, P_AC, P_BC (Type 2). ** [derived] **

***Figure B.1. ****The hexagram: the six intersection points of the three circles. Three inner (vertices) and three outer (external) form two interlocking triangles in 2:1 ratio.*

### **B.2 The 2:1 centroid ratio**

With centroid G=(s/2, s√3/6): the three vertices are at distance s/√3 from G, the three external points at 2s/√3.

|G - vertex| = s/sqrt3,   |G - external| = 2s/sqrt3,   ratio = 2        (B.1)

The external points form an equilateral triangle of side 2s, rotated 180°, sharing centroid G — a regular hexagram. ** [derived] **

### **B.3 The medial relationship and the two classes**

A, B, C are the midpoints of the edges of the outer triangle: the medial-triangle relationship, enforced by the 2:1 ratio of equation B.1. Both classes share arc-count 2/3, but their behaviours diverge — Type 1 has θ→120° and never closes (the Crux), while Type 2 sits at θ=60° exactly, already resolved.

**Question B.1 (open).  **Why do two classes with identical arc-count exhibit opposite behaviours? The arc-count structure alone does not predict the divergence. ** [open] **

# **Addendum C — The 3D Lift and the Real Membrane Body**** [derived] **

**Scope.  **The forced lift, the tetrahedron as the d=s state, the membrane shell, and the Version-2 make-over: the real bulged four-cap body and its √6 cap geometry.

### **C.1 The forced lift**

**Theorem (forced 3D lift).  **Since d=0 is unoccupiable and the only in-plane candidates at vertex A are A itself (unoccupiable) and P_BC (Type 2, already resolved), in-plane closure cannot resolve. A fourth centre D off-plane is required; four mutually equidistant centres at distance s cannot be coplanar and form the regular tetrahedron ABCD with edge s. The tetrahedron is the d=s state of the fork. ** [derived] **

***Figure C.1. ****The forced 3D lift: the three circles become four spheres, the apex D pushed off-plane. The membrane is the region inside some but not all four spheres.*

### **C.2 The membrane shell (mean radii)**

Lifting the three circles to four spheres of radius s, the membrane shell has, as *mean* radii over its surface: inner ≈ 0.46s, outer ≈ 1.37s, thickness ≈ 0.91s. These are averages over a lumpy surface, made precise in equation C.1 below. ** [derived] **

### **C.3 The real body — the Version-2 make-over**

**The smooth tetrahedron is a normalization that erases the constant-width bulge.  **Measuring the real four-sphere body against the idealized straight-edged tetrahedron, the real body bulges past it at every face; the cap geometry is exact and built from √6:

outer = 1 + sqrt6/4 = 1.612,   inner = 1 - sqrt6/4 = 0.388,   thickness = sqrt6/2        (C.1)

| **Quantity** | **Exact value** | **Status** |
| --- | --- | --- |
| Centroid-to-vertex | √6/4 = 0.6124 | derived |
| Face bulge past flat tetrahedron | 0.184s, uniform across all four faces | derived |
| Flat centroid-to-face | 1/√24 = 0.204 | derived |

**Mean versus maximum — not an error.  **The prior shell values 1.37s / 0.46s are the *mean* radii over the lumpy four-cap surface (radius variation 0.43); the values in equation C.1 are the radii along the vertex direction, where the caps reach farthest. The two differ because the shell is not a sphere — the same maximum-versus-mean distinction that appears in the caustic problem. The earlier values were correct as means; the √6 geometry is the exact cap structure they average over. ** [derived] **

***Figure C.2. ****The real body in true density (marching-cubes iso-surfaces of the overlap field). A bright three-cornered core, a mid shell, and a bumpy skin — graded, dense at the heart, three-fold throughout. The smooth tetrahedron hides all of this.*

***Figure C.3. ****The densest region alone (four or more overlapping bodies): a clean three-lobed core, carrying the C₃ symmetry into the very centre. The densest matter is three-cornered.*

# **Addendum D — The Boerdijk–Coxeter Helix and the Screw**** [derived] **

**Scope.  **The unique helix from chaining the tetrahedron, its three exact parameters, the edge verification, the connector, and the 3D Crux.

### **D.1 Chaining the d=s state**

Chain tetrahedra face-to-face under the constraint that all edges remain exactly s. Two simultaneous edge-length equations (cross-strand and same-strand), using cos(3θ)=4cos³θ−3cosθ, give a unique solution; the full edge verification is in Appendix C and the closed form of the screw angle in Appendix F:

cos(theta_BC) = -2/3   =>   theta_BC = arccos(-2/3) = 2*arctan(sqrt5) ~ 131.81 deg        (D.1)

H = s/sqrt10  (rise per tet),    R = 3*s*sqrt3/10  (strand radius)        (D.2)

All three independent edge types verify to exactly s. ** [derived] **

***Figure D.1. ****The Boerdijk–Coxeter helix — the screw. Three C₃-related strands wind rigidly parallel; the screw is arccos(−2/3) per tetrahedron, all edges exactly s. The membrane bodies are shown faintly behind.*

### **D.2 The connector and the 3D Crux**

The distance between apex n and apex n+1 is |v_n − v_{n+4}| = s√(8/3) — the d=s√(8/3) threshold of the generative parameter; the fork arm is the connector between consecutive tetrahedra. The helix never closes in flat ℝ³: all vertices lie on a perfect cylinder, the axis is provably straight, and closure would require arccos(−2/3)/2π to be rational (almost certainly irrational). This is the 3D Crux — the same non-closure that prevents θ(d) reaching 120° (see equation A.1), one dimension up. ** [derived] **

# **Addendum E — Closure: S³ versus Flat, and the Register**** [derived] **** [open] **

**Scope.  **The disentangled 30 — an S³ fact distinct from flat non-closure — the braid register ladder, and the Version-2 result 30 = 3×10.

### **E.1 Closure in S³ — the trefoil**

In S³ the BC helix closes after exactly 30 tetrahedra: the 600-cell decomposes into 20 closed BC rings of 30 tetrahedra each (20×30=600). Three strands by C₃ symmetry; the 30-period and C₃ force winding numbers 2 and 3, and since gcd(2,3)=1 the closure is the (2,3) torus knot — the trefoil. The winding numbers are forced, not chosen. ** [cited] ** (Coxeter) ** [derived] ** (winding numbers)

***Figure E.1. ****Closure in S³ — the (2,3) trefoil. The four-dimensional closure of the BC helix projected to ℝ³: three strands by C₃ symmetry, winding numbers 2 and 3 forced by the period and the symmetry.*

### **E.2 The flat object never closes — the register ladder**

In flat ℝ³ the helix never closes; at 30 tetrahedra it is 5.69° short, and 30 is not a near-closure record-holder. The flat object's own near-closures, found by a blind sweep n=1..199, form the ladder: n=1 (11.81° off), n=10 (1.897°), n=61 (0.429°). These are the flat construction's native closure structure. ** [derived] **

### **E.3 The Version-2 result: 30 = 3×10**

Closing exactly at 30 tetrahedra requires a screw of 132.000° (eleven turns over thirty steps). The real screw ( equation D.1) is 131.810°. The gap is 0.190° — **exactly** the n=10 register error from the blind sweep. Therefore 30 = 3×10: the three-fold (C₃) symmetry triples the braid's first near-register into the trefoil's 30, tying the S³ closure number to the flat object's first near-closure. ** [derived] **

**A tested null, kept.  **An external derivation claimed a 13.95% inner-edge compression (to 0.8605s) forces flat-space closure at 30. Tested: to shift the screw 131.81°→132.0° with the outer edge pinned, the inner edge must *stretch* +0.15%, not compress 14% — opposite sign. The value 0.8605 = (√6/9)×√10 is the centroid-path ratio, misattributed as a closure strain. The qualitative bend picture is valid; the specific mechanism is null. ** [null] **

**Pattern status.  **Whether the ladder 1, 10, 61 is special to θ_BC or generic to any irrational screw is not yet settled; it needs a long sweep against a control. ** [open] **

# **Addendum F — Frustration Pressure**** [conditional] **

**Scope and standing caveat.  **This addendum derives a geometric response law whose entire *shape* follows from the fork angle law, plus exactly **one** assumed input — a scale constant k. It assigns no physical pressure magnitude and connects to no measured system. It is the only part of the construction carrying an assumption beyond the single one of Section 3.1, and is flagged conditional throughout.

### **F.1 The frustration and the response law**

The angular deficit δ(d) = 2π/3 − θ(d) = 2·arcsin(d/2s) is a geometric frustration. Treating it as the argument of a stored quantity, the generalized force is dδ/dd = 1/√(s²−d²/4); the natural area element is A(d) = ½d²sinθ(d). With the one assumed scale k (energy per unit deficit, magnitude only, never shape): ** [derived] ** (shape) ** [assumed] ** (scale)

P(d)/k = [ 1 / sqrt(s^2 - d^2/4) ] / [ (1/2) d^2 sin(theta(d)) ]        (F.1)

### **F.2 Behaviour: two divergences and the soft point**

P diverges at both ends — d→0 (the Crux) and d→s√3 (fork closure) — via the vanishing area, not an infinite force; the arm force itself is bounded in [1,2]. The two pressure singularities fall exactly on the two non-closing boundaries the construction identifies independently, an internal consistency not imposed by hand. Between them, |P| has a single interior minimum — the soft point: ** [derived] **

soft point:  d/s ~ 1.20030,  theta ~ 46.24 deg,  |P|/k ~ 2.403        (F.2)

**A near-coincidence, recorded as a result.  **The soft point lies remarkably close to d = 6s/5 = 1.2s (agreement to 0.025%) but is *not* equal to it: the defining derivative at exactly 6s/5 is −4.15×10⁻³, not zero. The soft point is a transcendental root with no simple closed form; the proximity to 6s/5 is a near-coincidence, not promoted to an identity. ** [null] **

# **Addendum G — The Inner Path and Self-Similarity**** [derived] **

**Scope.  **The centroid trail as a self-similar inner helix, the √6/9 ratio, the apex-height identity, and the self-balancing load picture from the dynamical phase.

### **G.1 The inner path**

The tetra-centroid trail is itself a helix, coaxial with the vertex helix, with the same screw and rise. Its radius is exactly s√2/10, giving an inner/outer ratio of √6/9 = 0.272166 — a clean closed form. Constant curvature and torsion (standard deviation ≈ 10⁻¹⁵) confirm a true helix with no drift. The spine is the body scaled by √6/9 on the same axis: the construction is self-similar along its own axis. ** [derived] **

centroid radius = s*sqrt2/10,    inner/outer ratio = sqrt6/9 = 0.2722        (G.1)

**The apex-height identity.  **Three times the inner-path ratio equals the tetrahedron's apex height, exactly: ** [derived] **

3 * (sqrt6/9) = sqrt6/3 = sqrt(2/3) = 0.8165 = apex height        (G.2)

This is an exact algebraic identity ((√6/3)² = 6/9 = 2/3); the factor 3 is the same three-fold (C₃) factor that recurs through the construction, linking the self-similarity constant to the lift geometry. ** [derived] **

### **G.2 The load picture (from the dynamical phase)**

Reading the fork deficit as a generalized force, the three arms at a vertex sum to a resultant of magnitude 2√2 directed exactly along the median to the opposite-face centroid; the four vertex resultants sum to zero at the tetrahedron centroid. Along the helix, every interior grip is purely radial (forced by a reflection symmetry of each vertex's six-neighbour set), while the end claws carry the largest axial forces (±2.191, antisymmetric). The whole-helix net force is exactly zero — forced by the midpoint C₂ symmetry, hence shallow rather than deep. These results are internally consistent but carry no physical-magnitude claim. ** [derived] **

# **Addendum H — Void-is-the-Join and Packing**** [derived] **** [open] **

**Scope.  **Hexagonal close-packing and the 1:2 fractal, the writhe hierarchy, and the Version-2 results: the void structure, the interior architecture, and the headline that the void is the join.

### **H.1 Fractal packing and the writhe hierarchy**

The BC helix occupies a cylinder of radius R; the densest packing of equal cylinders is hexagonal close-pack at spacing 2R — six helices around one, a bundle of seven with C₆ cross-section, itself a BC helix at scale 2s (the same 1:2 ratio as the dual compound). The outer strands are exactly tangent to the inner cylinder (2R−R = R). Writhe accumulates as a geometric series (ratio ½) to an effective total twist of ≈199.23° per tetrahedron, derived in Appendix D — a limit approached but never reached at any finite stack depth: the stacking Crux. ** [derived] **

***Figure H.1. ****Fractal helical packing: bundles of bundles, each level a BC helix at twice the scale, the full construction retained at every level. Self-similar, approaching a writhe limit it never reaches.*

### **H.2 The void of a single unit**

A single isolated unit is ≈19% void. The void sits **entirely on the skin** (radius > 1.0); the interior is solid to its core. The void is three-fold symmetric — three openings 120° apart on the surface. ** [derived] **

***Figure H.2. ****The void of a single unit. (Left) cross-section: a solid core, with void (gold) only on the rind. (Centre) void fraction versus radius: zero in the interior, rising sharply only past r=1.0. (Right) void by angle: three-fold, three openings 120° apart.*

### **H.3 The interior architecture**

With the honest membrane body, the interior is not featureless: density grades monotonically from the axis (overlap depth ≈5.35) to the skin (≈0.20), and the densest region is a clean three-lobed core — C₃ carried to the very centre. ** [derived] **

***Figure H.3. ****Interior architecture by overlap depth. (Left) the graded density — a dense nucleus fading outward. (Centre) where the interior is empty. (Right) the densest core: a three-lobed shape, C₃ to the centre.*

***Figure H.4. ****The structure in space, its own boundary, with no imposed box. Nested three-fold density shells from a bright nucleus to a bumpy three-fold skin (silhouette dominant Fourier mode = 3).*

### **H.4 The headline: the void is the join**

Packing seven bundles at the real hexagonal spacing (2R = 1.039), the central unit's 19% void drops to **exactly 0.0%** — neighbours fill every gap, with angular fill uniform to std/mean 0.008. The three-fold openings of one unit are precisely where its neighbours dock: **the void is the join.** The empty space was never a defect; it is the connective structure. Void survives only at the outer frontier of the assembly. The packed whole is itself three-fold: self-similar, building outward by plugging its own gaps with copies of itself. ** [derived] **

***Figure H.5. ****Seven bundles packed: the gaps become joins. A solid bright core where bundles fill each other completely (interior void → 0%); the dark three-fold petals of remaining void survive only at the outer frontier. The packed whole is again three-fold.*

**Open thread.  **Whether the self-similar scaling extends inward and outward without breaking — and what happens at the frontier, where units are partial and unjoined — remains open. ** [open] **

# **5. Conclusion**

This paper began with a single change of convention — retain the generating circles — and followed its consequences without introducing any further assumption beyond the one conditional response law set apart in Addendum F. The chain that resulted runs from a planar construction through three-dimensional space into the topology of closed curves on the 3-sphere, and every link in it was derived from the one decision.

A single structural fact underlies the entire chain. At each level the construction is exactly one element short of closing within its own dimension. In two dimensions, three circles meet pairwise and every meeting point carries arc-count two of three; the fork approaches 120° and never arrives. In three dimensions the same deficit reappears: the helix screws forever and never repeats in flat space. Closure becomes available only by lifting to the next dimension — the tetrahedron resolves the planar fork, the trefoil in S³ closes the spatial helix — and each lift reopens the same deficit one level higher. The Crux is not separate phenomena that happen to resemble one another. It is one property, conserved across the construction: no closure exists within the native dimension, and the shortfall is always exactly one.

Version 2 extends this picture inward and outward. Inward: stripping the smooth idealization reveals that the real body bulges past the tetrahedron with cap geometry built from √6, and that its interior is graded with a three-lobed dense core — the three-fold symmetry carried to the very centre. Outward: when units pack, the three-fold void of a single unit is filled exactly by its neighbours — the void is the join — and the packed whole is again three-fold, self-similar, building outward by plugging its own gaps with copies of itself. The same deficit-of-one that governs the planar fork, the spatial helix, and the stacking hierarchy also governs the frontier of the assembly, where the void survives precisely because it has not yet been joined.

This is a property of this construction, derived from its geometry. It is not advanced here as a law of physics, a theorem about geometry in general, or a principle beyond the object studied. The restraint maintained throughout the derivation is maintained in this statement.

The paper is an opening rather than a conclusion in the ordinary sense. The third arm was not inaccessible; it was present in the Reuleaux construction for 150 years and unremarked, because the convention that drew the triangle also discarded the structure that would have revealed it. That a generative parameter connecting planar geometry, tetrahedral packing, and knot topology was concealed by a drawing habit rather than by any mathematical barrier raises a question this paper does not answer: what else do standard conventions discard. The open items recorded here — the divergence of the two intersection classes (Addendum B, Question B.1), the rationality status of the screw ratio (Addendum D), the pattern status of the register ladder (Addendum E), the closed form of the effective twist, the physical interpretation of the membrane, and the frontier behaviour of the self-similar scaling (Addendum H) — are the near edge of that larger question. They are left open as results, not as omissions.

# **Appendices**

## **Appendix A — Derivation of the Six Intersection Points**

Circle equations: K_A: x²+y²=s²; K_B: (x−s)²+y²=s²; K_C: (x−s/2)²+(y−s√3/2)²=s². Subtracting pairwise: K_A ∩ K_B gives x=s/2, y=±s√3/2 → C=(s/2,s√3/2) and P_AB=(s/2,−s√3/2). K_A ∩ K_C gives x=s−√3y → B=(s,0) and P_AC=(−s/2,s√3/2). K_B ∩ K_C gives x=√3y → A=(0,0) and P_BC=(3s/2,s√3/2). Three are the triangle vertices (Type 1); three are external (Type 2). ** [derived] **

## **Appendix B — Derivation of the Fork Angle Law**

Set u=d/s, u=2sinφ, so √(4−u²)=2cosφ. Then cosθ = (u²+√3·u·√(4−u²)−2)/4 = (4sin²φ+4√3·sinφcosφ−2)/4 = (−2cos2φ+2√3·sin2φ)/4 = cos(2π/3−2φ). Therefore θ = 2π/3 − 2·arcsin(d/2s), establishing equation A.1. ** [derived] **

## **Appendix C — BC Helix Edge Verification**

Let θ=arccos(−2/3), R²=27s²/100, H²=s²/10. The three independent edge types: |v_{n+1}−v_n|² = 2(27/100)(5/3)+1/10 = 9/10+1/10 = s² ✓; |v_{n+2}−v_n|² = 2(27/100)(10/9)+4/10 = 3/5+2/5 = s² ✓; |v_{n+3}−v_n|² = 2(27/100)(5/27)+9/10 = 1/10+9/10 = s² ✓. All six edges of every tetrahedron are exactly s, confirming equation D.2. ** [derived] **

## **Appendix D — Writhe Derivation**

BC helix torsion τ = H·θ_BC/ℓ², arc length per tet ℓ = √(R²θ²_BC+H²). Writhe per tet: Wr = τℓ = H·arccos(−2/3)/√(R²arccos²(−2/3)+H²) ≈ 33.71°. Geometric series (curvature halves each level, ratio ½): ΔT = 2·Wr ≈ 67.42°. Effective total twist per tet under infinite self-similar stacking: T_eff = arccos(−2/3)(1+2H/ℓ) ≈ 199.23°. The residual at finite depth n, arccos(−2/3)·2H/ℓ·2^{−n}, is positive for all finite n — the stacking Crux. ** [derived] **

## **Appendix E — Null Results**

**N1. **No lower bound from containment — the Crux is arc-count, not metric scale. **N2. **No twist from a single symmetric RT — the deficit is zero in the symmetric case; asymmetry is required. **N3. **The BC helix axis is straight in flat ℝ³ — the perceived straightness is correct; the 3D Crux is a non-closure property, not a visualization error. **N4. **The approximate fork-gradient twist gives inter-layer edge 0.860s, not s — it is an intrinsic single-tet twist, not the BC screw, which requires solving both edge constraints simultaneously. **N5. **T_eff = 199.23° has no known closed-form simplification. ** [null] **** [open] **

**N6. **G_tet does not lie on any fork arm — fork arms are edges; medians are distinct lines from each vertex to the opposite-face centroid. An earlier draft stating otherwise was corrected. **N7. **Stacking adds topological content (writhe) but no spatial dimensions; the ambient space remains ℝ³. **N8. **Third-arm inclination is arctan(√2)=54.74° from horizontal; an earlier draft's 35.26° was the complement (from vertical) and was corrected. **N9. **An earlier identity arccos(−2/3)=π−2·arctan(√2) was false (70.53° ≠ 131.81°); the correct closed form is 2·arctan(√5), and the helix parameters were independently verified and unaffected. ** [corrected] **

## **Appendix F — Closed Form of the BC Screw Angle**

From the half-angle identity tan(θ/2)=√((1−cosθ)/(1+cosθ)) with cosθ_BC=−2/3: tan(θ_BC/2)=√((5/3)/(1/3))=√5, so θ_BC = 2·arctan(√5) = arccos(−2/3) ≈ 131.8103°, confirming equation D.1. The lateral edge inclination — the rise of the third fork arm — is the distinct quantity arctan(√2)=54.74° from horizontal. ** [derived] **

# **References**

Boerdijk, A. H. (1952). Some remarks concerning close-packing of equal spheres. Philips Research Reports, 7, 303–313.

Calugareanu, G. (1961). Sur les classes d'isotopie des nœuds tridimensionnels et leurs invariants. Czechoslovak Mathematical Journal, 11, 588–625.

Coxeter, H. S. M. (1974). Regular Complex Polytopes. Cambridge University Press.

Fuller, F. B. (1978). Decomposition of the linking number of a closed ribbon. Proceedings of the National Academy of Sciences, 75(8), 3557–3561.

Reuleaux, F. (1876). Theoretische Kinematik: Grundzüge einer Theorie des Maschinenwesens. Vieweg, Braunschweig.

Sadoc, J. F. and Mosseri, R. (1999). Geometrical Frustration. Cambridge University Press.

White, J. H. (1969). Self-linking and the Gauss integral in higher dimensions. American Journal of Mathematics, 91(3), 693–728.

Yaglom, I. M. and Boltjanskii, V. G. (1960). Convex Figures. Holt, Rinehart and Winston.

The Three-Armed Fork · V2 ·