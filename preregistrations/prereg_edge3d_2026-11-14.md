# Pre-registration: local exponents of potential flow at the edges and vertices of the 3D Reuleaux body (written before running)
14 Nov 2026. New document; no existing project document was changed. Labels: derived, computed, assumed, null, open. Follows claude/prereg_corner_flow_2026-11-12.md (2D: exterior speed ~ r^(-1/4) at a 120 deg corner).

## Body [assumed]
The "skin" is taken to be the Reuleaux tetrahedron: intersection of four unit balls centred on the vertices of a regular tetrahedron of edge 1. If the skin means something else (e.g. faces bulged by 0.184 s on a flat-faced tetrahedron), the dihedral angle changes and the run is repeated for that angle; the method below takes the angle as input.

## Local geometry [derived]
- Edge: two spherical faces S_A, S_B meet along the circle of points at distance 1 from A and B. At such a point P, triangle PAB is equilateral, so the inward normals PA and PB are 60 deg apart and the interior dihedral angle is 180 - 60 = 120 deg (same as the 2D corner).
- Vertex: at vertex A three faces meet; the inward normals point to B, C, D, mutually 60 deg apart. The tangent cone is {x : x.u_i >= 0, i=1..3}, a cone with three edges of dihedral 120 deg. Its cross-section on the unit sphere is a spherical triangle of area 3(120 deg) - 180 deg = 180 deg = pi steradians, one quarter of the sphere.

## Model [assumed]
Incompressible, irrotational, steady flow past the body. Near an edge or vertex the potential is phi = phi0 + a r^lambda f(angles) + ..., with Neumann (no-through-flow) conditions on the faces. The speed scales as r^(lambda-1). For a vertex, lambda(lambda+1) = mu, where mu is the smallest positive Neumann eigenvalue of the Laplace-Beltrami operator on the part of the unit sphere OUTSIDE the cone's cross-section.
Method: finite-element Neumann eigenproblem on subdivided icosahedron meshes (levels 5 to 8), exterior triangles chosen by centroid, extrapolated in mesh size.

## Declared predictions
- P1 [derived, validation]: the code run on a wedge cone (dihedral 120 deg, exterior lune of 240 deg) gives lambda = pi/(2 pi - alpha) = 3/4 within 1 percent.
- P2 [derived, validation]: the code run on a half-space cone (exterior = hemisphere) gives lambda = 1 within 1 percent.
- P3 [assumed heuristic, the real test]: for the Reuleaux-tetrahedron vertex cone, 3/4 < lambda_vertex < 1, i.e. the vertex singularity (speed exponent lambda - 1) is milder than the edge's -1/4, because the cone covers a quarter of the sphere. Pass: lambda_vertex strictly between 0.75 and 1 with the extrapolated value outside the mesh error.
- P4 [derived]: the edge exponent in 3D is the 2D value, -1/4, for any flow with a component perpendicular to the edge (the local problem is a 2D wedge); the edge is curved (circle radius sqrt(3)/2) but this changes only subleading terms. Not run; reported as derived.
- Implication to report, not test [assumed criterion]: if vortices nucleate at a fixed local speed and the body is rounded at radius eps, edges nucleate before vertices when lambda_vertex > 3/4.

## Comparison count
3 judged (P1, P2, P3); P4 derived and not run. A missed prediction is recorded as a null, not retuned.

## Results (run after the declarations above; code: scratchpad/edge3d/neu.py, FEM on icosahedral meshes, levels 4 to 8, up to 163,842 sphere vertices)
| Case | L=6 | L=7 | L=8 | Expected |
|---|---|---|---|---|
| Half-space (P2) | 0.99951 | 0.99974 | 0.99987 | 1 |
| Wedge, dihedral 120 deg (P1) | 0.75049 | 0.75047 | 0.75021 | 0.75 |
| Reuleaux-tetrahedron vertex (P3) | 0.84123 | 0.84135 | 0.84145 | 0.75 < lambda < 1 |
- P2: PASS. lambda = 0.99987, 0.013 percent from 1.
- P1: PASS. lambda = 0.7502, 0.03 percent from 3/4, so the method reproduces the 2D exponent (speed ~ r^(-1/4)).
- P3: PASS. lambda_vertex = 0.8414 to 0.8415, stable to about 0.001 across levels 5 to 8; mu = 1.5495. Speed ~ r^(lambda - 1) = r^(-0.159) [computed]. The mesh check also gives the removed cone fraction 0.2500, confirming the derived solid angle pi sr.
- P4 (derived, not run): edge exponent -1/4.

## Reading
- Edges are the stronger singularity (-0.25) and vertices the weaker (-0.159) [computed]. If nucleation depends on a fixed local speed, it starts on the edges, not the vertices [assumed criterion].
- This is exponents only. The amplitude constants (the c = 1.137 analogue) for edges and vertices are not computed, so relative sizes at a given rounding eps are not yet known; exponents alone do not say which is larger at finite eps.
- Local result only: it assumes the skin is the Reuleaux tetrahedron (assumed). It says nothing about the full-body speeds, the flow direction dependence, or whether nucleation is set by speed.
- Open: full-body 3D potential flow (boundary-element) for the amplitude constants; GP in 3D (vortex rings) for the actual onset; whether the skin has the same 120 deg dihedral.
