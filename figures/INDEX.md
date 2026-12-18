# Figures for the single-parent geometry (December 2026)

The first six are drawn by `figures/make_figures.py` and the construction figures at the end by `figures/make_construction_figures.py` (PNG and SVG). Unit balls of radius s sit on the vertices of a regular tetrahedron of edge s. The cross-section plane goes through two vertices A and B, the centroid, and the midpoint of the opposite edge.

| File | What it shows |
|---|---|
| `fig_parent_layers` | Cross-section of one parent with the three layers as declared by Chris on 19 December 2026: membrane (outer edge of the union, red), skin (buried parts of each ball's surface, tan dashed), heart (overlap of all four balls, pink), and the flat tetrahedron (skeleton). |
| `fig_spheres_in_parent` | The concentric spheres about the centroid with exact radii: 0.2041, 0.3536, 0.3876 (fifth sphere), 0.5125, 0.6124, 1.0206. |
| `fig_radial_reach` | Distance from the centroid to the heart boundary and to the union boundary, by direction in the slice. Heart: 0.3876 (face), 0.5125 (edge), 0.6124 (vertex). Union: 1.0206, 1.2196, 1.6124. |
| `fig_fifth_sphere_ngon` | Radius of the fifth sphere for the n-gon unit, n = 3 to 27, rising toward 1 − 1/√3. |
| `fig_soap_angles` | Two balls with centres one radius apart meet at 120°, as in an equal double bubble; the angle falls to 90° at spacing √2 s and 60° at √3 s. |
| `fig_layer_numbers` | Sampled volume by overlap depth and the split of the four balls' surface into membrane and skin. |

| `fig_construction_overview` | The full parent construction in three steps: the Reuleaux triangle ABC built from three arcs, the three circles of radius s with the membrane, skin and heart marked in 2D, and the lift to 3D with apex D, its mirror Z and the heart (overlap of the four balls). The three panels are also saved separately as `fig_construction_rt`, `fig_construction_circles` and `fig_construction_lift3d`. |

Exact forms were derived by hand and checked against sampling (`sims/spheres_in_parent.py`, `sims/fifth_sphere.py`, `sims/soap_angles.py`, `sims/skin_membrane_area.py`). Volumes and areas are Monte Carlo estimates good to about 1%. The drawings are exploratory and nothing here is preregistered.
