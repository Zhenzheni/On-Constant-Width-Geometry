# Deformation modes of the four-vertex parent: declarations (written before the run)
11 Nov 2026. Labels: derived, assumed, computed, open.
- Reading of Chris's idea [assumed]: no energy cost for the tidy ideal configuration (all six distances = 1); "wonky" = strain of the six unit distances; transitions where the four-ball core changes character.
- Deformation modes: the six internal modes of the unit tetrahedron under equal edge springs (stiffness k, an assumed model): A1 (stiffness 4k), T2 (2k, three modes), E (1k, two modes). Computed: eigenvalues 1, 1, 2, 2, 2, 4.
- Measure: for each mode and each sign, increase the amplitude (vertices moved linearly along the mode, scaled so the largest linear edge strain equals a) until the four unit balls have no common point (minimal enclosing ball radius > 1). Report a_snap and the actual edge-length strains at snap. Compression: report whether it ever empties.
- Prediction [derived]: A1 stretch snaps at a = 0.633 (circumradius sqrt6/4 L = 1, L = 1.633). Compression never empties the core (balls coincide, volume grows to one ball). No other prediction.
- Not compared with nature. Stiffness ratios depend on the equal-spring assumption; the earlier shell result (T2 lower than E) used a different model, so "which way is soft" is model-dependent.

## Results [computed; linear mode displacement, bisection on minimal enclosing ball radius]
| mode (stiffness) | stretch snap (largest linear edge strain a) | edge lengths at snap |
|---|---|---|
| A1 breathing (4k) | 0.633 | all six 1.633 |
| E (1k), two modes | 0.913 and 0.791 | longest edges 1.91 to 2.00, some others 0.09 to 0.82 |
| T2 (2k), three modes | 0.758 to 0.967 | longest edges 1.75 to 2.00, others down to 0.11 |
- Prediction held: A1 stretch snaps at a = 0.633 (edge 1.633). The A1 sign that compresses never empties the core by itself; in the run it passed through the collapsed point to an inverted tetrahedron (also edge 1.633), which is not physical.
- Reading: apart from uniform expansion, the core only empties when some edge reaches 2 (two balls stop overlapping), at +90 to +100% edge strain, with other edges squeezed to near zero. At those amplitudes the linear mode is a poor description; treat the numbers as "large", not as limits.
- Paired lift (D up, Z down at +/- h, A, B, C fixed) [derived earlier, MC checked]: core pinches off at h = 1, i.e. edge strain 2/sqrt3 - 1 = 0.1547 on the D and Z edges. The smallest geometric strain found. Same expression as the rolling-body amplitude A / s = 2/sqrt3 - 1; recorded as the same algebra, no claimed link.
- Stiffness ordering (equal springs, assumed): E (1) < T2 (2) < A1 (4). The earlier shell-mode analogy had T2 below E, so the soft direction is model-dependent and is not claimed.
