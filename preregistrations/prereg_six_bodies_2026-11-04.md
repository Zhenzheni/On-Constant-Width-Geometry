# Six-body charged run: declarations (written before any run)
4 Nov 2026. Labels: assumed, computed, open.

## Reading of the request [assumed]
- "6 of the parent bodies in 3D" = six copies of the four-ball core (Reuleaux tetrahedron, edge s = 1), not the Meissner types.
- "a positive, b negative, c neutral" = three charge types. Six bodies are split two each: a1, a2 positive; b1, b2 negative; c1, c2 neutral. [assumed; the 2/2/2 split is my choice]

## Model [assumed, all of it]
- Rigid bodies, mass 1, isotropic inertia 0.0916 per unit mass about the centroid (computed earlier, quadrature). No gyroscopic term then.
- Charge sits at each centroid as a point charge: q = +1, -1, 0. Force = K q_i q_j r / (r^2 + eps^2)^(3/2), K = 1.5, eps = 0.3. Opposite charges attract, like repel, neutral feels no Coulomb force. Not derived from the geometry.
- Contact: 160 surface points per body (Fibonacci directions, true radial function). A point inside another body feels a penalty force k * depth along that body's outward normal (k = 400), reaction applied to the other body, with contact damping. Soft contact, so small overlaps happen.
- Box: cube of side 4 s, soft walls by the same penalty on surface points.
- No friction, no gravity, no drag. Energy is conserved apart from contact damping.
- Integrator: semi-implicit (symplectic) Euler, dt = 1/480, quaternion orientation.

## Measures, declared now [computed later]
- m1: mean centre distance of each unlike pair class: (+,-), (+,+), (-,-), (charged,neutral), (neutral,neutral), averaged over time and seeds.
- m2: share of time the closest (+,-) pair is within 1.1 s centre distance ("bound").
- m3: orientation lock: for the closest (+,-) pair, mean |cos| of the angle between their body axes (axis = from centroid to vertex A direction), 0.5 if random. [assumed measure]
- Control: same seeds with all charges set to 0. 12 seeds, 40 time units each, after 5 time units of settling.
- Effect size: pooled-sd d, flag only at |d| >= 1.0; comparisons counted (m1 five classes, m2, m3 = 7); expected chance flags about 0.3 at 12 seeds each, computed from the erfc tail.
- Positive control: m1 (+,-) should drop against the all-neutral control, since attraction is built in. If it doesn't, the model is broken, not interesting.

## Not claimed
- Nothing here is a model of real charge or the nuclear structure. It is a rigid-body sandbox with the declared forces.

## Amendment before any run (4 Nov, same session)
- m3 as written depends on an arbitrary vertex label. Replaced by: for the closest (+,-) pair, the mean over both bodies of the best alignment max over the four vertices k of cos(angle between that body's vertex-k direction and the line to the partner's centre). Same definition applied to the control's closest pair of the same two bodies (a1..b2 labels fixed). Random-orientation baseline is found by the control, not assumed.

## Amendment 2 (before the comparison runs)
- Bug found and fixed in the rotation update (angular velocity convention), which had injected energy. After the fix: with contact damping off, neutral kinetic energy is constant to three digits over 10 time units, and kinetic + Coulomb energy is constant to about 1% in the charged run (contact potential not counted).
- Contact damping cd lowered from 6 to 2 so the bodies do not lose all their motion over the run. This was set on conservation tests only, not on any pair measure.
