# Prereg: does a stack look different from the two ends? (15 Dec 2026)

Status: RUN 15 Dec 2026, results at the end. Lineage: A for the geometry and the ray equation, B for any physical reading (none claimed). Labels: assumed / computed / open.

## Question
Chris reported an earlier stacked model that looked bright from one end and dull from the other. URF v5.1 was read on 15 Dec: its bright/dull gradient is coded (stack amplitude rule, source at the bottom, fixed lights), so it is not evidence. This test asks whether geometry alone, with a plain refractive medium and no coded gradient, gives a direction-dependent result.

## Medium (assumed)
Index field n(x) = 1 + delta * sum_i sigmoid((1 - |x - P_i|) / 0.05) over vertex points P_i (unit balls, width 0.05). Same form as the 7 Dec c-focus trace; delta = 0.05 scored, delta = 0.2 reported as sensitivity (counted, not scored). Ray equation: p = n dx/ds, dp/ds = grad n. Lossless, static, no roles (kappa = 0 equivalent).

Three media, all with axis along y, side s = 1:
- M1 helix chain: the 16 vertices of the BC chain (screw 131.81 deg, rise 1/sqrt(10), radius 3 sqrt(3)/10). Flip-symmetric about its midpoint (assumed from the construction; this is the control).
- M2 apex-up column: 8 units; unit k has base triangle A, B, C (side 1, centred on axis) at height k*h and apex D on the axis at height k*h + h, with h = sqrt(2/3). Not flip-symmetric.
- M3 bipyramid column: M2 plus the mirror apex Z at height k*h - h for each unit. Flip-symmetric by construction (control).

## Beam and measurements
- Rays: 40,000, sunflower-spiral launch on a disc of radius 1.0, all parallel to the axis, starting 2.0 beyond the outermost vertex, travelling toward the medium. Forward = +y; reverse = -y from the other end, same distances.
- Step 0.025. Rays are propagated through the medium, then straight to a screen 3.0 beyond the far outermost vertex.
- T (throughput) = fraction of launched rays that reach the screen within radius 1.5 of the axis and still travelling toward it.
- C (concentration) = fraction of those rays that land within radius 0.25 of the axis. Uniform value for an undisturbed beam = 0.0625.
- Also recorded, not scored: RMS exit angle.
- Direction difference for a metric = |forward - reverse| / mean(forward, reverse).

## Predictions (count = 6 scored comparisons)
- P1 control: M1 forward vs reverse differs by less than 3 percent in T and in C (2 comparisons).
- P2 control: M3 forward vs reverse differs by less than 3 percent in T and in C (2 comparisons).
- P3: M2 throughput T differs by less than 3 percent between directions (1 comparison). Reason: for a lossless static medium, reversibility of rays makes total transmission nearly direction-independent; finite aperture can break it slightly, hence 3 percent.
- P4 (Chris's idea): M2 concentration C differs by more than 10 percent between directions (1 comparison).

## Rules
- Misses recorded, not retuned. No change of delta, aperture or radii after the run. delta = 0.2 reported but not scored.
- If a control (P1 or P2) fails, the verdict on P3 and P4 is withheld and the code is checked first.
- Sampling noise: C is a count near 2,500 rays, about 2 percent; differences under about 4 percent are not distinguishable from noise. (Correction after the run: for M2 the number of rays inside r < 0.25 is only about 400 to 600, so noise on C there is about 5 percent per direction, about 7 percent on the difference. My estimate above was for M1 and was too optimistic for M2.)

## Honest limits
- One geometry family, one beam, one wavelength-free ray model. No diffraction, no polarisation, no absorption.
- The index map (ball count to refractive index) is my assumption, taken from the density-layer reading; nothing here shows light in the structure behaves this way.
- A pass on P4 would show an optical asymmetry of a column of tetrahedra, which is a known kind of effect, not a result about URF in particular.

## Results (computed, 15 Dec 2026)
Code check: with delta = 0 all rays go straight, T = 1.000 and C = 0.0625 in both directions, as it should.

Forward = light travels +y (enters at the base triangle end of M2). Reverse = light travels -y (enters at the apex end of M2).

| medium, delta | T fwd | T rev | diff T | C fwd | C rev | diff C |
|---|---|---|---|---|---|---|
| M1 helix, 0.05 | 0.829 | 0.829 | 0.0% | 0.2061 | 0.2055 | 0.3% |
| M2 apex-up, 0.05 | 0.328 | 0.404 | 20.7% | 0.0305 | 0.0367 | 18.3% |
| M3 bipyramid, 0.05 | 0.348 | 0.348 | 0.0% | 0.0262 | 0.0262 | 0.0% |
| M1 helix, 0.2 | 0.355 | 0.354 | 0.3% | 0.0408 | 0.0415 | 1.7% |
| M2 apex-up, 0.2 | 0.117 | 0.177 | 41.2% | 0.0644 | 0.0698 | 8.1% |
| M3 bipyramid, 0.2 | 0.136 | 0.136 | 0.0% | 0.0429 | 0.0429 | 0.0% |

Scores at delta = 0.05:
- P1 pass (M1: 0.0% and 0.3%).
- P2 pass (M3: identical, 0.0% and 0.0%).
- P3 MISS: M2 throughput differs by 20.7%, not under 3%.
- P4 pass: M2 concentration differs by 18.3% (threshold 10%). About 2.5 sigma against the estimated noise on the difference, so a pass but not a strong one.
- Score 5 of 6 scored comparisons. Counted comparisons in total: 6 scored + 6 sensitivity (delta = 0.2, not scored) = 12.

## Reading
- The two flip-symmetric media (helix chain, bipyramid column) give the same result from both ends, as they must. So in this model a helix chain has no brighter end, and any end-to-end difference needs something asymmetric: here the apex-up column.
- The asymmetric column differs in both directions of measure. The apex-first direction (reverse) passes more light and puts more of it near the axis than the base-first direction.
- P3 was wrong in its reasoning. Reversibility makes the ray paths reversible, but T here fixes the input as a collimated beam and the output as a finite aperture at a fixed screen, and those are not mirror images of each other. Post-hoc diagnostic (not preregistered, counted as descriptive): for M2 at delta = 0.05 no ray turned back and none left at a grazing angle, so every missing ray lands outside the radius-1.5 aperture, that is, it is scattered sideways. There is no loss in the medium itself.
- C is below the uniform value 0.0625 for M2 and M3 at delta = 0.05: these columns spread a beam, they do not focus it. M1 at delta = 0.05 focuses (C = 0.206).
- At delta = 0.2 the throughput difference is larger (41%) and the concentration difference smaller (8.1%, under the P4 threshold; not scored).

## Not claimed
- Nothing about nature, and nothing about the earlier stacked model, which is not in the project. This shows only that an apex-up column of tetrahedra, with a plain index map, passes and concentrates a collimated beam differently from its two ends, and that the helix chain and the bipyramid column do not.
- The throughput asymmetry is a property of the fixed input beam and output aperture, not of light being created or lost.

## Open
- Whether the earlier model had an asymmetric unit (an apex-up element) or a coded gradient is unknown until its source is found.
- Not run: the same test with the A/B roles on; a packed bundle; a different ball radius or index map.
