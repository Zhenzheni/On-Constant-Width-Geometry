# Wring follow-up: why ejections rise, and does the calibration map matter?
4 Dec 2026. New document; nothing existing changed (it follows claude/prereg_pressure_energy_2026-12-03.md, section 4, whose ejection result was left open). Labels: derived, computed, assumed, post-hoc, null, open. Lab: Bipyramid Galaxy Lab v11, run headless with Math.random replaced by a seeded generator (seeds 1-6; all quoted means are over 6 seeds, SE of the mean shown where useful). Scripts in the session scratchpad, lab/e1.js to e4.js; the lab copies test_x.html (internals exposed, otherwise unchanged), test_pin1.html and test_pin2.html (timing pinned, see 1).

Configuration for all runs below ("base"): share, cycle, repulsion, membrane, closed loop and helix inflow all off; escape fraction 0.25; edge bar AB; discrete steps of 4 s; 300 stars; 240 s per run; ejections per bar step = mean of the last 40 steps. This is the same base as the 3 Dec wring test.

## 1. Why ejections rise under wring (item left open on 3 Dec)
Not a new mechanism: wring only sets L through geom(), so wring on at twist T is identical to wring off with L = wringL(T). Check: 4 of 4 seeds give identical ejection series [computed]. The question is why ejections depend on L at all.

- L sweep at twist 136, wring off [computed]: ejections per step 349.5 (L = 0.8), 363.1 (1.0), 385.5 (1.2), 423.3 (1.4), 480.3 (1.6); SE 0.2 to 0.7. Mean time a star spends away from the bar falls from 3.02 s to 2.13 s over the same range. Stars on the bar: 32 to 42 of 300.
- Reading [post-hoc, formed after seeing this table]: almost all stars are away from the bar at any moment, so ejections per step = 4 x (N - stars on bar) / (mean time away). This is a balance identity, not independent evidence (it holds to about 1.5% in every row). The content is what sets the time away: flight to the apex (length sqrt(r0^2 + h^2) at speed 0.7) plus inflow (h at speed 0.8), plus the 25% that take the outer arc. A flatter pod has smaller h, so the circuit is shorter and returning stars are ejected again within the same bar step. A model with no free parameters (measured mean ejection radius r0, code constants) predicts the time away to 1 to 2% (2.99 vs 3.02, 2.45 vs 2.48, 2.10 vs 2.13).
- Earlier hypothesis (population on the bar) was the wrong population: it moves 32 to 42, while the circuit time moves 30%.
- Declared before running: if the circuit time is pinned to its L = 1 value (h fixed at sqrt(2/3), radial offset divided by L), then (a) ejections per step vary by under 3% across L = 0.8 to 1.6 and (b) the wring on/off change is under 2% at all four twists. Result: PASS both. L sweep: 363.8, 363.1, 363.6, 363.1, 364.1. Wring on vs off at twists 132, 136, 140, 144 (L = 1.013, 1.253, 1.44, 1.593): unpinned +0.8, +8.4, +19.2, +27.0 %; pinned +0.1, +0.3, -0.1, 0.0 % (SE 0.1 to 0.3). The unpinned numbers also reproduce the 3 Dec single runs (+0.1, +7.3, +20.7, +28.0).
- Partial pin (height only) overshoots the other way (369 down to 342), as expected since the radial offset still grows with L.
- Scope: base configuration only. With repulsion on, the lateral scale (0.25) is absolute; with the membrane on, the arc length uses 1.372 - h; with the loop on, the loop length depends on h. None of these were tested here [open].
- Status: cause of the 3 Dec miss is the geometry of the circuit [computed]. It is a property of how the sim routes stars, not evidence for or against the physical wring picture.

## 2. Does the wring calibration map matter?
The 139.4 degree minimum rests on the assumed rule 2h = 2 h0 x rise(theta)/rise(131.81). Five rules tried, all pinned to L = 1 at 131.81 degrees [assumed]: M0 height proportional to rise (the lab's rule); M1 height proportional to sqrt(rise); M2 proportional to rise squared; M3 height linear in twist, reaching zero at 148.41; M4 L linear in twist from 1 at 131.81 to sqrt3 at 148.41.
- Declared before running: (1) twist at L = sqrt2 differs by more than 3 degrees across maps; (2) at fixed L, ejections per step differ by under 3% across maps; (3) the stick-slip cycle-mean ejection rate differs by under 5% across maps.
- (1) PASS, trivially: L = sqrt2 sits at 139.40 (M0), 143.66 (M1), 136.13 (M2), 136.67 (M3), 141.20 (M4); a spread of 7.5 degrees. The energy minimum stays at L = sqrt2 for every map (V' = 0), so only its twist label moves.
- (2) PASS: at L = 1.2, sqrt2, 1.6 the five maps give 408 to 410, 451 to 453, 511 to 512 ejections per step. The twist angle itself has no visible effect beyond L.
- (3) FAIL: stick-slip at 0.8 deg/s, 300 s, ejections per second 117.5 (M0), 108.7 (M1), 128.5 (M2), 126.5 (M3), 113.9 (M4); that is -7.5% to +9.4% of M0. Mean L over the cycle runs 1.29 to 1.53 and the fraction of time within 0.1 of sqrt2 runs 0.20 to 0.29.
- Reading [computed]: at fixed L the sim is blind to the map. The map matters only through how long a stick-slip cycle dwells at each L, which moves cycle averages by up to about 9%. Which twist the real system would show for the minimum is not constrained by anything in the sim [open].

## Carried over from 2-3 Dec (not in the 3 Dec file)
- Stick-slip: twist ramps from 131.81 to 148.41 degrees at stickRate deg/s, then snaps back; period 16.6/stickRate s (41.5 s at 0.4). The same-step correlation I predicted for ejections with slips came out at 0.21: MISS (the declared threshold is in the 3 Dec session, not restated here).
- One-way totals (ejected, escaped past D, slips) never wind back; this is the lab's version of the causal-escape point (see claude/note_glen_escape_comparison_2026-12-04.md).
- Register (v7): the first read ("supported") came from a single run and was overstated. Pooled over 24 runs the autocorrelation of ejections per step is lag 5 about -0.22, lag 10 about +0.11, lag 15 about -0.04; lag 10 is the highest in 15 of 24 runs. A weak effect, not a clean one. Corrected 3 Dec.

## Open
- Whether the full configuration (repulsion, membrane, loop on) shows the same circuit-time dependence.
- Which wring map, if any, is physical; L = d identification; energy scale (k, gamma, s); slip-to-EM mechanism.
