# Session note: the rolling-body page, Meissner comparison and the pattern lab
1–2 November 2026. Continues the 26–31 October note (claude/session_note_2026-10-31.md). Labels: derived, computed, cited, assumed, observation, analogical, speculative, null, open. No existing project document was edited in this period; everything below is a new or replaced copy of the page I built (claude/rolling_body.html) and this note.

## 1. What was built (claude/rolling_body.html, published artifact, six versions)
- v1: parent Reuleaux triangle (three circles) lifted by a slider to the four unit spheres and the four-ball core (Reuleaux tetrahedron), then set rolling on a flat plane with no slipping, spheres visible. Asymmetric, non-repeating dynamics. [computed]
- v2: a Meissner body added alongside, same launch, with permanent coloured floor traces (kept across launches until cleared).
- v3: name tags that stay on screen, camera that fits all bodies for any screen shape, per-body visibility chips (a report of seeing only one body was not reproduced in tests).
- v4: three bodies (core, Meissner with rounded edges meeting at a vertex, Meissner with rounded edges bounding a face), floor-to-top width plot, height delay portrait, equal-area contact map, batch of launches with declared measures, standard and fine surface detail.
- v5: effectively endless floor (tiled grid texture), zoom to 1,500 units, shift-drag or right-drag pan. Prompted by a roll of about 4,400 time units that wandered 449 s across.
- v6: every plot split into one panel per body, with an Overlay switch; Last 20 / 100 / All window for the height, width and delay plots.

## 2. The bodies and physics [computed]
- All three sit inside the same four unit balls (tetrahedron edge s = 1). Core = intersection of the four balls. Meissner body = intersection of unit balls centred on the four corners and on every point of its three sharp edge arcs. Vertex type: rounded AB, AC, AD, sharp BC, BD, CD. Face type: rounded BC, BD, CD, sharp AB, AC, AD.
- Volumes by quadrature: core 0.4222 s³, both Meissner bodies 0.4199 s³. The two Meissner centroids sit 0.0016 s from the tetrahedron centre, on opposite sides.
- Floor-to-top width on a 30,000-point surface over 1,500 directions: both Meissner bodies 0.9947 to 1.0000 (the shortfall is sampling at sharp edges; constant width is a property of the construction), core 0.9947 to 1.0245. So the core is nearly, not exactly, constant width.
- Inertia per unit mass about the centroid, isotropic to four digits: core 0.0916, Meissner 0.0911. (An earlier Monte Carlo figure for the core was 0.0919; the quadrature value is used on the page.) The gyroscopic term is therefore negligible.
- Dynamics: Newton and Euler about the mass centre, no slipping at the contact point, softmax support point, RK4 at 1/60 time unit. g = 5.263 s per time-unit squared is a unit choice only. [assumed]
- Smoothing cost [computed, tests of 300 steps]: standard detail (beta 90, 2,404 points) shortens each body so smoothed widths read 0.969 to 0.992 and energy drifted by up to about 3.5 per cent over five time units; fine detail (beta 200, 9,004 points) reads 0.985 to 1.010 for the three bodies and drifts by up to about 2.2 per cent, at about twice the compute (0.7 ms per step per body standard, 1.3 to 1.7 ms fine).
- Smoothed centroid height ranges about 0.377 to 0.602 s at standard detail (0.383 to 0.609 fine) for all three, so the height traces look alike.

## 3. Corrections made along the way
- An early page note quoted a closed-form volume (0.4221) that I had only recalled; removed.
- The first note quoted energy drift of about 0.4 per cent over three time units; live runs and tests showed up to about 3.5 per cent over five, so the page now states the larger figure.
- A first floor grid disappeared at distance; replaced by a tiled texture on a large plane.

## 4. Pattern lab: declared measures and results so far
Declared before any run: m1 width spread (positive control, not counted); m2 mean centroid height; m3 distance travelled; m4 share of time with contact within 25 degrees of a vertex direction (uniform 4.7 per cent each); m5 the same for face-centre directions; m6 spectral concentration of the height signal. A difference counts only at |d| >= 1.0 (pooled-sd effect size). m2 to m6 over three body pairs make 15 comparisons; the page computes the expected chance flags from the number of launches (about 0.07 at 16 launches, about 0.7 at 8).
- [computed, test batches only] 8 launches of 6 time units at standard detail: m1 0.013 / 0.009 / 0.007 for core / vertex / face (d 1.3 to 1.9, as designed); m2 to m6 all |d| < 0.65. Same at fine detail: m1 0.018 / 0.005 / 0.004 (d 2.8 to 3.0); the rest |d| < 0.5. No flags against about 0.7 expected by chance. Far too small to say anything beyond: the positive control works and nothing else stands out yet.
- [open] The contact maps are sparse until a few hundred time units accumulate; no map has been read.

## 5. An observation to test, not a result
- [observation] One long roll of about 4,400 time units (two-body version, supplied as a screenshot): the Meissner trace drew large smooth loops and tight circling spirals, while the core's trace wandered erratically. One roll, judged by eye, one starting condition.
- [open] This is a hypothesis and not a test. The batch lab has no path-smoothness measure, so it cannot yet check it. Declare one first (for example mean absolute heading change per unit distance, or the share of time spent circling), then run at least 40 launches of 16 time units or longer for all three bodies, and count the comparisons.

## 6. Ordered open items
1. Declare a path-smoothness (turning) measure and run a long, large batch (about 40 launches, 16+ time units) at fine detail; read the contact maps once they have a few hundred time units.
2. Option to lock the split top-view panels to one scale so wander can be compared directly.
3. Interaction between the bodies (gravity-like or contact) for a real three-body version; it would have to be declared as a separate assumption before use. The current page is the naive version, where the bodies pass through each other.
4. Tighter smoothing or a better integrator if the 2 to 3.5 per cent energy drift matters for long runs.
5. Carried over from the 31 October note, unchanged: Susan's reply on the Hele-Shaw question; the four pre-registration decisions; origin of the old Delta0 and Delta4 numbers (and the offered correction line on the 25 Oct working note, no answer yet); l-to-J map and tolerance before any 16O comparison; k = 3.284 formula; V3 edits (knot/link proof, standing-wave subsection) need an explicit go; circles-in-the-sky literature; GOES class; reply to Aaron Schoenman; telling Turner and Furner; Karma Coin files; reverse ray trace angular characterisation; lensing profiles against the sqrt-log growth; solar frames for the impostors lab.

## 7. Limits and honesty notes
- Nothing here was compared with a real object, and nothing says the geometry is a physical particle; the dynamics are the standard rolling equations, so any pattern is a consequence of shape and mass distribution under those equations.
- Rolls are sensitive to starting conditions; single traces cannot be read as properties of a shape.

## 8. Files
claude/rolling_body.html (self-contained; the physics core and the precomputed Meissner surfaces are embedded) and this note. Generator scripts live in the working scratchpad and are not saved to the project.
