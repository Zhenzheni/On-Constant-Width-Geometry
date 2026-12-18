# Pre-registration: three-fold structure of the openings on the skin (written before any run)
18 Dec 2026. New document; nothing existing changed. Follows the overlap-depth results of the same day (sims/overlap_depth_by_screw.py, sims/overlap_region_by_screw.py), which found the BC helix not distinguished by radial profile or by connectivity. This tests the one part of the void claim left: whether the openings on the skin have three-fold structure that is special to the BC helix.

## Definition [assumed, fixed before the run]
Unit balls on the vertices of a helix with the BC radius R = 3 sqrt(3)/10 and rise H = 1/sqrt(10) per vertex, 240 vertices, screw angle t. Overlap depth = number of balls covering a point. On a circle of radius r about the axis in a plane at height z, take depth(phi) at 720 angles. Angular power P_m is the squared amplitude of harmonic m of depth(phi). The three-fold fraction is M3 = P_3 / (P_1 + ... + P_12), averaged over z = 0, H/4, H/2 and 3H/4. Radii r = 0.9, 1.1, 1.3.

## Comparison [assumed]
Scan screw angles 90 to 170 degrees in steps of 1 degree at the same R and H (so the same vertex density), plus the BC angle 131.81 degrees. The scan includes 120 degrees, where a three-fold pattern is built in.

## Predictions
- P1: at r = 1.1 the BC helix has an M3 in the top 10% of the scan (rank 9 or better out of 82).
- P2: the same at r = 0.9.
- P3: the same at r = 1.3.
- Chance expectation for each: about 10%.

3 judged. A miss is recorded, not retuned.

## Known weakness, stated in advance
A screw angle near 120 degrees gives a three-fold pattern by construction, and BC at 131.81 degrees is only 11.8 degrees away. If M3 varies smoothly with the angle, BC could rank high for that reason alone. The result is reported together with the whole curve, so a high rank can be read against it. A pass on its own would not show that BC is special.
