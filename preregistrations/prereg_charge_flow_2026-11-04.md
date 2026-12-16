# Charge flow through the four spheres: declarations (written before any run)
4 Nov 2026. Labels: assumed, computed, open.

## Roles, stated by Chris [stated] and my reading of them [assumed]
- A is +, B is −, C is neutral. D, the lift point, carries all possible charges combined.
- Reading: three charge channels a, b, c. A injects channel a, B injects b, C injects c. D injects all three. Net charge = a − b (c adds none). D therefore has net zero but all three channels present.
- The spheres are the four unit balls centred on A, B, C, D (edge 1). The body is where they overlap. Charge spreads through that body.

## Model [assumed, all of it]
- Each channel diffuses: dφ/dt = D0 ∇·(σ ∇φ), D0 = 0.25, grid 32³ over x,y ∈ [−0.65, 0.65], z ∈ [−0.35, 0.95], spacing 0.040. Explicit steps, no flux through the box walls.
- Conductivity σ(x) = product over the balls of w_k, where w_k = smoothstep((1.05 − |x − c_k|) / f). f is the fuzz width. The 1.05 margin (balls slightly larger than 1) is my choice so the vertices lie inside the conducting body. f = 0.03 is "sharp", f up to 0.3 is "fuzzy". Fuzz here means soft sphere edges, not noise.
- Plane stage (steps 1–5 of the construction): only A, B, C balls, and a thin slab |z| < 0.03 (two cells). Lift stage (step 6): all four balls, D at height t × 0.8165 above the centroid, t from 0 to 1.
- Sources: cells within 0.08 of a vertex are held at 1 for that vertex's channel(s), and their σ is set to 1. D option "none" turns the D source off (control).
- Nothing here is derived from the geometry; the diffusion law, D0, margin and source radius are free choices. The page shows pattern in the construction, not a physical charge.

## Measures, declared now
- T(k→P): first time channel k exceeds 0.2 at the cell 0.12 inward from vertex P toward the centroid (or at the centroid for "centre"). Sources themselves are excluded.
- M3: tri-mixed fraction = share of conducting cells (σ > 0.3) where all of a, b, c exceed 0.1, read at t = 3.
- Symmetry control (positive control for the numerics): in the lift stage at t = 0 (D at the centroid) with D source off, the six ordered pairs T(a→B), T(a→C), T(b→A), T(b→C), T(c→A), T(c→B) should agree within 10%. If they do not, the grid, not the geometry, is the problem.
- Conservation control: with sources off after loading, total of each channel over the grid changes by less than 0.1% over 1 time unit.
- Comparisons (counted, 4): T(a→B) at lift 0 vs 1; T(a→B) at fuzz 0.03 vs 0.2 (lift 1); M3 with D all vs none; M3 at fuzz 0.03 vs 0.2. No predictions made beyond the controls; direction and size are read off after the run and labelled observation.

## Amendment 1 (4 Nov, before any comparison run; all caused by the controls I declared)
- Bug: my first diffusion update skipped some boundary cells (active-cell list checked only three of six faces). The symmetry control caught it (ordered cross arrivals differed by over 100%). Fixed; control now passes: six cross values and three own values agree within 0.2% at 32³ and within 0.1% at 48³.
- Box layout changed to x ∈ [−0.7, 0.7], y ∈ [−0.6, 0.8], z ∈ [−0.35, 1.05], spacing 1.4/32 = 0.044. The first box clipped the source at C.
- Sources are soft: smooth ball of radius 0.08 relaxing toward 1 each step (rate 0.5 × weight), not hard-clamped cells. Reason: hard cells made the result depend on the grid.
- Leak added: every channel decays at rate 1.0 per time unit (without it every channel just fills the body to 1). Screening length √(D0/leak) = 0.5. A free choice, shown as a slider on the page.
- Threshold: the declared 0.2 is unreachable (a point source in 3D decays like 1/r). Replaced by θ = 0.04, which is 60% of the symmetric control's steady cross value (0.0639, lift 0, D off, fuzz 0.03, 32³, leak 1). It is set from the control, not from any comparison. Both T(k→P) and M3 use θ.
- Comparison list unchanged: 4 comparisons.

## Rays addition (4 Nov, declared before any ray number is computed)
- Existing ray tracing in the project: one June 29 image, reverse_raytrace.png (2D Reuleaux triangle, forward rays to a caustic focus, reverse trace, "void 16.9%"). No code and no definition of that void figure are in the project. Nothing below is compared with 16.9%.
- Body for rays [assumed]: the intersection of the four unit balls (core), no margin. Walls are ideal specular mirrors, or glass of index η (default 1.5, free choice) with refraction, total internal reflection and the reflected part drawn separately (no Fresnel intensities).
- Exterior: a parallel beam (15 × 15 rays) from a chosen direction; draw incoming ray, reflected ray, and for glass the transmitted path inside up to B bounces and its exit.
- Interior: 400 Fibonacci directions from an emitter (D, centroid or A, started 0.02 inside), ideal mirror, B bounces (default 4).
- Measures [computed]: share of first interior hits on each of the four spheres, and the edge-band share: first hits within 0.02 of a second sphere's surface (rays that land almost on a sharp edge). Positive control: emitting from the centroid at lift 1 (regular tetrahedron) the four shares must be equal within 4 percentage points (sampling noise at 400 rays is about 2). Comparison counted: edge-band share, centroid emitter versus D emitter, one run each.

## Amendment 2 (5 Nov): sphere-owned charge and bending rays, declared before any number
Reason: Chris expected rays to bend because of the spheres, and the charge to belong to each sphere, not pool at the centroid. In version 2 space inside the spheres was uniform and charge lived only where all four balls overlap. Both are my modelling choices, and both are changed.

### Charge lives in the spheres [assumed]
- New option "union": conductivity σ = 1 − Π(1 − w_k), so charge conducts anywhere inside any sphere (soft balls, radius 1.05, fuzz f), not only in the four-way overlap. The old "overlap only" option stays.
- Union box: 3.4 per side centred on x = y = 0, z from −1.3 to 2.1, 48³ cells (spacing 0.071), sources of radius 0.15 (the old 0.08 is about one cell at this spacing).
- Everything else as before: A feeds a, B feeds b, C feeds c, D feeds all three, leak 1.0, D0 0.25.
- Controls (union mode, n = 48): (i) symmetry: lift 0, D carrying nothing, the six cross arrivals and three own values agree within 10%; (ii) conservation: leak and sources off, change under 0.1% per time unit; (iii) ownership [computed]: in the region inside sphere k and outside the other three spheres, the channel of vertex k should hold more than 50% of the total charge there, for A, B and C, at t = 4, lift 1, D carrying nothing. If this fails the picture "each sphere has its own effect" is not what the model does, and I will say so.
- Comparison counted (1): share of the charge in the A-only region that is channel a, D carrying all versus D carrying nothing, t = 4. Direction not predicted.

### Rays bend in a graded medium [assumed]
- Refractive index n(x) = 1 + Δ Σ_k w_k(x) + κ (a(x) − b(x)), with the same soft sphere weights w_k as the flow, Δ = 0.12 and κ = 0.4 as free defaults. A positive charge raises the index, a negative one lowers it, neutral c does nothing. Rays follow d/ds (n dr/ds) = ∇n, step 0.02 (smaller if the fuzz is below 0.06).
- Controls: (i) with Δ = 0 and κ = 0 every ray stays straight (deviation below 1e-9); (ii) one ball of index 1 + Δ with sharp edge (fuzz 0.01), a ray at 40° incidence: exit direction must match Snell's law within 2°; (iii) mirror symmetry: rays launched mirror-symmetrically about the A–B plane in the symmetric (κ = 0) setup give mirrored paths.
- No measure on the bending is declared beyond the controls; the picture is the result, read as observation.
