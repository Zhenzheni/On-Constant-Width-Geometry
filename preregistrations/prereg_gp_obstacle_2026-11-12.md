# Pre-registration: Gross-Pitaevskii flow past a Reuleaux core vs an equal-area disc (written before running)
12 Nov 2026. New document; nothing existing changed. Labels: derived, computed, assumed, cited, null, open.

## Why (Chris, 12 Nov: "lets do this")
The medium is a superfluid with a supercritical transition read as the break-down of vortex-free flow (vortex nucleation). The classical corner test said speed concentrates at the 120 deg corners. GP is the first model where nucleation can actually happen.

## Model [assumed]
- 2D GP, units hbar = m = 1, g = 1, background density 1 so sound speed c = 1, healing length 1. Periodic box 64 x 64, 256 x 256 grid (dx = 0.25), split-step Fourier, dt = 0.01.
- Obstacle potential V0 = 10 with tanh edge width w = 0.35, moving in +x through a condensate at rest (ground state prepared by imaginary time, obstacle at rest). Speed ramped as v (1 - cos(pi t/15))/2 to its final value v, then held, total time 50.
- Shapes, all equal area 28.27 (disc radius 3): (C) disc; (A) Reuleaux triangle width 6.334 with a vertex up, so the flow is perpendicular to one corner axis (maximum corner amplitude, 1.0, others 0.5); (B) Reuleaux with a vertex pointing along the flow (nose corner stagnation, other two corners 0.87).
- Vortex count: phase winding on plaquettes with local density below 0.7 outside a radius 4.4 of the obstacle centre, after t = 15. A run is "vortex-emitting" if at least one winding plaquette is found at any check.
- Scan v/c = 0.20, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.70. v_c = lowest scanned v that emits.

## Predictions [declared]
- P1 [control]: v = 0.20 emits nothing for all three shapes. Failure means the numerics or detector produce false vortices.
- P2 [cited, recalled]: the disc's v_c lies between 0.35 and 0.55 c. (Literature value for a cylinder is roughly 0.4 c; recalled, not looked up.) Failure here means the numerics are off, not that the geometry is wrong.
- P3 [derived from the corner speed-up, assumed criterion]: v_c(A) < v_c(disc), with v_c(A)/v_c(disc) between 0.6 and 0.95 (the corner estimate with edge rounding 0.35/6.3 = 0.055 s gave about 0.9).
- P4 [derived]: v_c(B) >= v_c(A) (the nose corner is a stagnation point and the other two corners have lower amplitude).
- Exploratory, no prediction: distance from the first vortex to the nearest corner; vortex number at v = 0.7.

## Count and failure rule
4 judged (P1, P2, P3, P4). The scan has 9 speeds, so v_c has a resolution of one scan step (0.05 to 0.1); a difference smaller than a step is reported as "not resolved", not as a hit. A miss is recorded as a null, not retuned.

## Results (scripts scratchpad/gp/gp.py; one run per shape and speed, 27 runs, about 26 s each)
Vortex-emitting? (first detection time t, maximum vortex plaquettes seen); none = no vortex found by t = 50.
| v/c | disc (C) | Reuleaux vertex up (A) | Reuleaux nose-first (B) |
|---|---|---|---|
| 0.20 | none | none | none |
| 0.30 | none | none | none |
| 0.35 | none | none | none |
| 0.40 | none | t 35.0, 1 | none |
| 0.45 | t 33.5, 2 | t 27.0, 1 | t 27.0, 2 |
| 0.50 | t 27.0, 2 | t 24.0, 2 | t 22.5, 2 |
| 0.55 | t 23.5, 4 | t 22.0, 3 | t 20.5, 4 |
| 0.60 | t 21.5, 4 | t 21.0, 5 | t 19.0, 4 |
| 0.70 | t 19.0, 6 | t 18.0, 6 | t 17.0, 6 |
- Critical speed within this protocol (emits by t = 50): disc 0.45 (between 0.40 and 0.45), A 0.40 (between 0.35 and 0.40), B 0.45 (between 0.40 and 0.45).
- P1 PASS: nothing at 0.20 for all three.
- P2 PASS: disc v_c = 0.45, inside 0.35 to 0.55.
- P3 PASS on ordering: A emits at 0.40 where the disc does not, and the brackets do not overlap (0.35 to 0.40 against 0.40 to 0.45). The ratio is bracketed between 0.78 and 1.0, which overlaps the declared 0.6 to 0.95; the single-step estimate is 0.40/0.45 = 0.89.
- P4 PASS: v_c(B) = 0.45 >= v_c(A) = 0.40. B and the disc are not resolved from each other (both 0.45); only A is.
- Exploratory: at the lowest emitting speed A's first vortex is behind the top corner (relative position -0.9, +4.4; corner at (0, 3.66)), the corner at which the flow is perpendicular to the axis. The disc's first vortices come from the sides (|y| about 4.1). At higher speeds the Reuleaux shapes shed earlier than the disc (v = 0.7: t = 18.0 and 17.0 against 19.0); in time, A and B lead the disc at every speed from 0.45 to 0.7 (0.60 for A is 21.0 against 21.5, barely).

## Reading
- [computed] The sharp corners lower the speed at which a superfluid core starts to shed vortices, by about one scan step of 0.05 c (roughly 10%) in this setup, in the direction the corner speed-up predicted. The effect is small and rests on one run each at one resolution.
- [computed] Two shapes of the same area do not behave identically, so the shape of the core is not washed out by the superfluid at this scale (R = 3 healing lengths).
- Limits [open]: finite-time criterion (50 time units, ramp 15; a vortex at 0.40 for the disc may appear after t = 50), step 0.05 resolution, edge width 0.35 stands in for the corner rounding, one grid (dx = 0.25) and no convergence check, V0 = 10 barrier (soft enough that some density penetrates the core), 2D only, mean-field only (no quantum fluctuations, so no true vortex tunneling).
- [open] Next: convergence check at dx = 0.125 for the three brackets; repeat with different edge widths (0.2, 0.5) to see how the corner gap scales with rounding, which is the r^(-1/4) prediction; then matter-wave tunneling through the three-fold gap between two cores, and the dipole transit test.
