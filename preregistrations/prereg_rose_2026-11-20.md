# Prereg: rose-curve model (J. Sefton) vs hydrogen adjacent-step photons — 20 Nov 2026
Written BEFORE any computation of the quantities below. Author of the test: Claude, for Chris.

Claim tested (John's, as relayed): "as electrons drop from one rotation speed to the one below, they always release the same photon", with levels k = 1/2, 3/2, 5/2, 7/2, 9/2 (rose r = cos(k*theta)).
Reading R1 (energy): photon energy = Q(k) - Q(k-1) for some rose-derived quantity Q. Reading R2 (angular momentum): Delta k = 1 always -> not an energy test, passes trivially (recorded, not scored).

Target (hydrogen, levels n = k + 1/2, the most generous mapping): adjacent-step energies 13.606*(1/n^2 - 1/(n+1)^2) eV:
 2->1 10.204 ; 3->2 1.890 ; 4->3 0.661 ; 5->4 0.306. Step ratios: 5.40, 2.86, 2.16.

Candidates Q(k) (3, declared now; 3 comparisons total):
 Q1 = petal tips / ring size = 4k            (linear)
 Q2 = arc length of the rose over its period 4*pi (k=p/2)
 Q3 = enclosed polar area, (1/2) int r^2 dtheta over 4*pi
Predictions (declared): Q1 ratios exactly 1,1,1; Q2 ratios close to 1 (within 15%); Q3 constant (pi), steps 0, undefined.
Pass rule for the MODEL: all three step ratios within 10% of 5.40, 2.86, 2.16 for any one Q. Expected: no Q passes.
Chance note: with 3 candidates and 3 ratios at 10% tolerance, a pass by chance would be unlikely but not negligible for ratio sets that vary widely; none of the candidates is expected to vary at all.

## Results (same day, after the run)
Hydrogen steps 10.204, 1.890, 0.661, 0.306 eV; ratios 5.40, 2.86, 2.16.
Q1 (4k): steps 4,4,4,4; ratios 1.00,1.00,1.00 -> prediction met; model FAILS (needs 5.40, 2.86, 2.16).
Q2 (arc length): 9.688, 15.865, 23.013, 30.502, 38.155; steps 6.18, 7.15, 7.49, 7.65; ratios 0.864, 0.954, 0.978 -> prediction (within 15% of 1) met; model FAILS.
Q3 (area): constant pi for every k; steps 0; ratios undefined -> model FAILS.
Score: 3 comparisons, 0 model passes; 3/3 declared predictions about the quantities met.
Reading R2 (Delta k = 1, one unit of angular momentum per photon) is not an energy test and is consistent with the standard selection rule; not scored.
Limits: these are three natural rose quantities, not all possible ones; the test shows equal-step-like quantities cannot give 1/n^2 spacing, it does not rule out a rose model with a different, declared energy law. Level index n=k+1/2 was the generous mapping. Only hydrogen tested.
