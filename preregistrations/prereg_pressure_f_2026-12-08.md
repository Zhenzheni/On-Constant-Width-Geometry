# Prereg: with pressure allowed, can the pod energy give f = 4.00 for the proton? (8 Dec 2026)

Status: preregistration written BEFORE any computation; results section added after. New document; nothing existing changed. Labels: stated, assumed, derived, computed, open. Follows claude/prereg_volume_surface_f_2026-12-08.md (null at L = 1) and claude/prereg_pressure_energy_2026-12-03.md.

## Chris's choice (stated, 8 Dec)
"allow pressure": the energy law may use the fork-law pressure, not only volume and surface.

## Setup (from the 3 Dec doc, reproduced not re-derived)
- Pressure P(d)/k = [1/sqrt(1 - d^2/4)] / [0.5 d^2 sin(theta)], theta = 2 pi/3 - 2 asin(d/2) [derived, earlier].
- V(L) = (sqrt3/6) L^2 sqrt(1 - L^2/3). Energy U(L) = -integral from 1 to L of P dV [assumed sign: P outward]. Surface term gamma = 0 here.
- Two readings of d [assumed, both run]: A, d = L (domain 0 < L < sqrt3); B, d = 2h = 2 sqrt(1 - L^2/3) (domain sqrt3/2 <= L < sqrt3).
- Scale: k has dimension energy / length^3. No free constants only if k = kappa x hbar c / s^4 with kappa = 1 (the natural unit). Then energy is in units of hbar c / s = 234.5 MeV and f = energy in those units.
- Target: proton f = 4.0008 (see prereg_volume_surface_f), window 0.5% (3.981 to 4.021).

## Rule fixed now
f = |U(L*) - U(1)| with L* = sqrt2 (the single minimum), kappa = 1. Meaning: the energy released moving from the unloaded pod (L = 1) to the pressure minimum. Both readings A and B. 2 comparisons.
Also computed and reported, not scored: the kappa that would be required for f = 4.0008, kappa_req = 4.0008 / |U(sqrt2) - U(1)| per unit k.

## Predictions (declared)
- P1: with kappa = 1 neither A nor B gives f within the window (the earlier depths were 0.243 and 0.374, about 11 to 16 times too small).
- P2: kappa_req comes out between about 10 and 17 and is not a simple geometric constant of the pod, so the law fits a single number only by tuning kappa.

## What would count
A pass needs kappa fixed in advance by a stated rule (kappa = 1 is the only one declared). If kappa has to be tuned, a single-number match carries no weight; a second independent number would be needed to test the law.

## Count
2 comparisons, added to the 81 already counted on this target (83 in total).

## Not claimed
Nothing about the proton. Open: whether the isolated pod sits at L = 1 or relaxes to sqrt2 by its own pressure; the d = L identification; the energy scale kappa.

## Results (8 Dec 2026, script pf.py) [computed]
- Reading A: U(sqrt2) - U(1) = -0.2429 k s^3; grid minimum at L = 1.415. f at kappa = 1 is 0.243. kappa_req = 16.47.
- Reading B: U(sqrt2) - U(1) = -0.3742 k s^3; grid minimum at L = 1.414. f at kappa = 1 is 0.374. kappa_req = 10.69.
- These reproduce the 3 Dec depths.

Scoring: P1 met (both miss by a factor of 11 to 16). P2 met (kappa_req 16.5 and 10.7, inside 10 to 17; neither is an obvious geometric constant, and I did not search for one).

Reading: under the declared rule (kappa = 1, L from 1 to sqrt2) the pressure energy is far too small. The law reaches f = 4 only by choosing kappa about 10.7 or 16.5, which is a free scale, so a single-number match would carry no weight. Recorded as a null for the declared rule, not retuned.
