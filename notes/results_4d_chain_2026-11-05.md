# 4D chain: results (declarations in prereg_4d_chain_2026-11-05.md, written first)
5 Nov 2026.

| check | predicted [derived] | measured [computed] |
|---|---|---|
| collapse radius 2D/3D/4D | 0.57735 / 0.61237 / 0.63246 | minimax 0.57735 / 0.61237 / 0.63251 |
| collapse depth | 0.4226 / 0.3876 / 0.3675 | same (from radius) |
| edge angle at collapse | 60.00 / 70.53 / 75.52 deg | formula reproduces; direct normals test just above collapse (rho*+0.004) gave 61.19 / 71.46 / 76.34, consistent with formula at that rho (about 61.4 in 2D); few sample points in 3D, 4D (5 and 1), so weak |
| apex height | 0.8660 / 0.8165 / 0.7906 | matches |
| slice identity (4D at w=0.1, 0.2 vs 3D chain trimmed) | equal | zero mismatching points of 2e6 |
| positive control: Reuleaux area | 0.70477 | 0.70447 (MC) |
| core volumes delta=0 | n/a | 0.7045 (2D), 0.4211 (3D), 0.2285 (4D) |

Declared 8 checks; the edge-angle direct test is the weakest. Chart: chain4d.png (volume vs delta, three dimensions).

## 600-cell comparison (one comparison, counted)
- 5-cell cell-to-cell dihedral 75.52 deg; 600-cell cell-to-cell dihedral computed from the 120 quaternion vertices 164.48 deg. No match; 75.52 + 164.48 = 240, no relation found. The 5-cell lift and the S3 closure stay unlinked. [null for this route; the link is still open by other routes]
- The 5-cell itself is not a sub-structure of the 600-cell (its cells are tetrahedra, but 5 of them closing a 4-simplex needs dihedral 75.52, which the 600-cell does not have).
