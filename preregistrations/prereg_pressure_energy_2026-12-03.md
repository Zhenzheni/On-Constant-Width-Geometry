# Pressure energy, surface term and wring coupling: declarations and results
2-3 Dec 2026. New document; nothing existing changed. Labels: derived, computed, cited, assumed, analogical, null, open. All lengths in units of s (apex edge = 1). Scripts in the session scratchpad (pe/pe.py, lab/t8.js, t9.js); the lab is the published Bipyramid Galaxy Lab, version 8.

## 1. Pressure as the energy (declared before running)
- Pod volume V(L) = (sqrt3/6) L^2 h, h = sqrt(1 - L^2/3) [derived]. V peaks at L = sqrt2 with V = 1/3 exactly [derived].
- Frustration pressure P(d)/k = [1/sqrt(1 - d^2/4)] / [0.5 d^2 sin(theta)], theta = 2pi/3 - 2 asin(d/2) [from the fork law, earlier work]; soft point d = 1.2003, P/k = 2.403 [reproduced].
- Energy U(L) = -integral P dV from L = 1 (sign assumed: P is outward). Units k s^3.
- Two readings of d [assumed]: A, d = L (fork at the apex, arms DA and DB); B, d = 2h (fork at a base vertex, arms to D and Z). Whether the fork distance equals the triangle side L is NOT confirmed by Chris.
- Predictions: (1) only stationary point at L = sqrt2, a minimum; (2) A diverges at both ends, B only at L = sqrt3; (3) the soft point is not a stationary point of U.
- Results: (1) PASS both cases (U(sqrt2) = -0.243 for A, -0.374 for B, relative to L = 1). (2) A rises towards both ends (numerics consistent, divergence rests on the analytic argument). B FAILED: there is a second wall at L = sqrt3/2 where d = 2h reaches sqrt3 and theta = 0; B is undefined below that (domain 0.866 <= L < sqrt3). (3) PASS.
- Reading: the minimum sits at the maximum-volume pod regardless of P. P only sets the depth and the walls. [computed]
- Post-hoc observation, not predicted: at L = sqrt2 the cone half-angle at D is arctan(sqrt2) = 54.74 deg [derived arithmetic].

## 2. Surface term (bubble, not raft)
- Surface area A(L) = 3 L sqrt(1 - L^2/4) (six faces, sides 1, 1, L) [derived]. A also peaks at L = sqrt2 [derived, found while setting up, not predicted].
- U = -integral P dV + gamma A. Case A: P(sqrt2) = 2 sqrt2 k, V'' = -2, A'' = -6, so U'' = 2P - 6 gamma; local instability of sqrt2 at gamma_c = P/3 = 0.943 k s [derived].
- Predictions: (1) one minimum at sqrt2 for gamma = 0.5, 0.9; (2) minima on each side with sqrt2 a maximum for gamma = 1.0, 1.5. I also wrongly said "symmetric", withdrawn before running.
- Results (case A): gamma 0.5 PASS; gamma 0.9 FAIL (two minima, L = 0.444 and 1.414; also two at 0.8, so a second minimum appears before sqrt2 goes unstable: first-order-style coexistence, my analysis was only local); gamma 1.0 and 1.5 PASS (minima at 0.398 / 1.432 and 0.268 / 1.524). Tally 3 of 4. Case B splits the same way with side minima near sqrt2 (about 0.94 to 1.63).
- Free scale left: gamma / (k s). Soap film has two faces, so a factor 2 belongs in gamma if declared.

## 3. Charge, vortex layers
- Charge not used as an energy input (hidden-variable concern). Reading: A = +kappa, B = -kappa, C = 0 circulation [assumed, from the 12 Nov role]; total circulation zero (Kelvin's theorem, cited) so + and - can only appear as a pair [analogical].
- Layer mapping in Chris's full_structure_volumetric sim, stated 3 Dec: core = heart, mid = skin, skin = membrane.
- 4x test (declared before running): free vortex, omega ratio = (r2/r1)^2, so a 4x step needs a radius ratio 2 (pass 1.8 to 2.2). Radius = area-weighted mean distance from the helix axis, central band |y| < 1. Results: single body mid/core 2.46, skin/mid 1.73; packed seven 1.23, 1.30. 0 of 4 pass (as expected). The 4x stays an assumed input, not recovered.
- Free-vortex spin ratios heart : skin : membrane [computed]: single body 18.0 : 2.98 : 1; packed 2.55 : 1.69 : 1. Slip ratio (heart-skin / skin-membrane): 7.6 and 1.26. The packed 1.26 is close to the equal-slip case; post-hoc, not a result.
- Medium: plasma ruled out by Chris (EM is an output of the heart/skin slip); nuclear superfluid kept. Precedent (cited): neutron-star superfluid vortices and pulsar glitches (analogical).
- Open: the mechanism that turns slip into EM.

## 4. Wring coupling (towel)
- Helix: edge 1, radius R = 3 sqrt3 / 10; rise per step = sqrt(1 - (2R sin(theta/2))^2) [derived]. Rise is 0.436 at 120 deg, 0.316 at 131.81, 0.215 at 140, 0 at 148.41 deg.
- Rule [assumed]: pod height scales with the rise, 2h(L) = 2 h0 rise(theta)/rise(131.81 deg), calibrated so 131.81 deg is the regular tetrahedron. Fixed points: L = 0 at 125.0 deg, 1 at 131.81, sqrt2 at 139.4, sqrt3 at 148.4.
- Predictions: (1) fixed points as stated; (2) at gamma = 0 the energy minimum sits at 139.4 deg, not 131.81; (3) mean ejections per bar step change by under 5% with the coupling on or off at the same twist (4 twists).
- Results: (1), (2) PASS. (3) FAIL for 3 of 4: +0.1% at 132, +7.3% at 136, +20.7% at 140, +28.0% at 144. With loop and helix inflow off: +1.1, +8.1, +19.8, +26.7 (diagnostic after the failure; recirculation is not the cause).
- Follow-up hypothesis (population on the bar), declared before running: disc count should rise by about the same percentage (within 5 points). Result: +3.1, +5.5, -12.7, +13.9 percent; 2 of 2 comparisons miss. Not supported; the measure samples once per bar step and may alias with the 10-step cycle, so inconclusive. Cause of the ejection change is open.

## Open
- L = d identification; energy scale (k, gamma, s); 235 MeV provenance; which six states; heart/skin/membrane layer radii definition; slip-to-EM mechanism.
