# Spheres made inside overlaps (Sphere Lab, 20 December 2026)

Exploratory, nothing preregistered. Page: `sims/sphere_lab.html`. Definition: for any m of the unit balls, the largest ball inside their overlap has radius 1 - R, where R is the smallest enclosing radius of their centres (exact, Welzl). The order of a sphere is the number of balls that contain the whole sphere. All subsets of the balls are enumerated and duplicates merged.

Checks: one parent gives order 2 at 0.5 s (= 1 - 1/2), order 3 at 0.4226 s (= 1 - 1/sqrt 3) and order 4 at 0.3876 s (the fifth sphere), as expected.

Six parents on the BC helix (9 balls, unit ball on every vertex), as printed by the page:

| Order | Spheres | Largest radius (s) | Smallest radius (s) |
|---|---|---|---|
| 2 | 21 | 0.5000 | 0.5000 |
| 3 | 19 | 0.4226 | 0.4226 |
| 4 | 10 | 0.3876 | not recorded |
| 5 | 5 | 0.1835 | not recorded |
| 6 | 4 | 0.1340 | not recorded |

Nothing is found at order 7 or higher. Order 4 has more spheres (10) than the six parents' own fifth spheres, so some come from non-consecutive balls. The order-5 largest radius equals the 0.1835 s bulge value; not yet checked whether that is more than a coincidence.

The page's pressure readout is a toy proxy, (mean overlap depth - 1) x p0 with p0 = 6.3e34 Pa. It is not a derived law and has not been tested.

Open: do neighbouring fifth spheres overlap along the helix, and is there an empty tube on the axis (needs a preregistration before any run).
