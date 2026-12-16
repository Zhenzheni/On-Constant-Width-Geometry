# Pre-registration: the wake after onset, shed rings and the symmetry of the body (written before the judged runs)
16 Nov 2026. New document; no existing project document changed. Labels: derived, computed, assumed, null, open. Follows claude/prereg_sonic_shell_2026-11-16.md and the supercritical-raft thread of 12 to 13 Nov.

## Pilot, disclosed (exploratory, not judged) [computed]
Before declaring the metrics below I ran two pilot runs (sphere of equal volume; tetrahedron vertex first; standard grid, strict detector, 8 time units after onset) and looked only at plaquette counts and connected components. Result: all plaquettes lie in one thin slab perpendicular to the travel direction (x extent 0.0 to 0.5, y and z extents 7.5 to 9.5) and form ONE connected component (60 and 82 plaquettes); the signed winding in the xy plane sums to zero. So the first shed structure is a single planar vortex ring, coaxial with the travel axis, with diameter about the body width. Nothing at that time resembles a raft of many vortices. The test below was designed after seeing this.

## Runs [computed when done]
Standard grid 64^3, dx 0.5, dt 0.025, s = 8, w = 0.6, vmax 0.8, ramp 10, strict detector (mask V < 0.05, 6 plaquettes, two consecutive checks). Bodies: sphere of equal volume (R = 3.72); tetrahedron travelling vertex first, edge first, face first, generic. Each run is stopped 14.0 time units after onset and the plaquettes present then are analysed offline. Plaquette connectivity: two plaquettes in one object if their periodic distance <= 1.0. An object counts as a ring if it has at least 8 plaquettes. Ring centre = mean position; angles taken about the centre in the y-z plane; radius r(theta) averaged in 36 angular bins (empty bins interpolated); harmonic amplitude a_m = |c_m| / c_0 from the discrete Fourier transform of r(theta). Orientation axes: vertex-first and face-first travel along the tetrahedron's 3-fold axis, edge-first along its 2-fold axis [derived from the geometry]; the cubic grid has 4-fold symmetry, so a circular ring on this grid can only pick up harmonics m = 4, 8 [assumed], not m = 2 or 3.

## Predictions [assumed: the wake inherits the symmetry of the body]
- W3 (control, judged first): the sphere's first ring has a_2 < 0.08 and a_3 < 0.08. If this fails, W1 and W2 are untestable (grid noise exceeds the effect).
- W1: for vertex first and for face first, the first ring's a_3 exceeds twice the sphere's a_3, in both bodies.
- W2: for edge first, a_2 exceeds twice the sphere's a_2 and exceeds the same ring's a_3.
- W4: at least 3 of the 5 bodies have two or more rings at the stop time (repeated shedding), not one.
- W5: every ring in every body has its centre within 1.0 of the body's travel axis in y and z (rings stay coaxial). The travel axis is the line through the body centre at the start.
First ring = the ring containing the earliest-detected plaquettes; since only the final snapshot is kept, I take the ring nearest the body's starting x position, or the only one.

## Not tested
Grid convergence of the harmonics (one grid, dx 0.5); ring dynamics (leapfrogging, which needs time series); a mixed-sign raft in the superfluid; the Lineage-B reading.

## Comparison count
5 judged: W3, W1, W2, W4, W5 (W1 has two conditions, both required; W5 across all rings). A miss is a null, not retuned. Thresholds fixed; any change after results is a post-hoc amendment.

---
# RESULTS (appended 16 Nov 2026; thresholds unchanged). Scripts: scratchpad t16.js, wk.py, wk2.py; raw plaquette dumps wake_*.json.
Stop time 14.0 after onset. Lab code change: plaquettes now carry plane and winding sign (the lab page itself unchanged on screen).

## What the wake looked like [computed]
Objects = connected plaquette sets of at least 8 plaquettes; radius and angle about the travel axis (y = z = 16, the box centre where the body travels).
| body | objects at +14 | what they are |
|---|---|---|
| sphere | 2 | two complete rings (x 25.8 and 29.2), radii 3.30 and 5.33, radius spread 0.09 to 0.11, all harmonics a_m <= 0.004 |
| vertex first | 1 | one near-complete ring (span 351 deg), radius 3.61 (sd 0.38), a_3 = 0.070 |
| edge first | 4 | two pairs of arcs: at x 22.3 and x 26.9, each pair a mirror image at mid-angles -45 and +135 deg, spans 103 to 107 deg, radii 4.9 and 5.8. Two lobes, 180 deg apart |
| face first | 4 | one near-complete ring at x 30.5 (radius 4.36, a_3 = 0.104) plus three arcs at x 0.6 to 0.8 (wrapped), mid-angles -118, 0, +118 deg, spans about 90 deg, radii 5.8. Three lobes, 120 deg apart |
| generic | 2 | one near-complete ring (radius 4.25, sd 1.37, a_2 = 0.261, elliptical) at x 20.8 and one 134-deg arc at x 24.7, radius 5.8, mid-angle -105 deg |

## Judged comparisons
- W3 PASS [computed]: sphere a_2 = 0.000 and a_3 = 0.000 (< 0.08). The grid does not make lobes on a circle; its only harmonic at this level is a_4 = 0.004.
- W1 PASS [computed]: vertex first a_3 = 0.070 and face first a_3 = 0.104 (the full ring at x 30.5), against 0.000 for the sphere. The factor-of-two test is degenerate because the sphere's value is zero; the real contrast is 0.07 and 0.10 against a noise level of 0.004. Vertex first sits just under the 0.08 sphere-control limit and is a weak case; face first is clear.
- W2 PASS ON THE LETTER ONLY [computed]: the nearest 'ring' for edge first has a_2 = 0.014 against 0.000 for the sphere and a_3 = 0.009, so the declared test is met. But that object is one of two arcs, analysed about its own centroid, so the harmonic is meaningless. The substantive finding is two lobed arcs 180 deg apart (see table), which is what a 2-fold body would give. I do not count this as support from the harmonic.
- W4 PASS [computed]: more than one object in 4 of 5 bodies (sphere 2, edge 4, face 4, generic 2; vertex 1). By slab (same x) the count is 2 slabs for edge and face, so the verdict is the same either way.
- W5 FAIL [null], as declared: arcs have centroids off the axis (edge 4.1, face 5.3, generic arc 4.4 from the axis), so not every object is centred within 1.0. Reading: an arc's centroid is not a ring centre, so the declared test was badly specified for arcs. The post-hoc description below is not a pass.

## Post hoc, labelled
- D1 [post hoc, computed]: the arcs are arranged symmetrically about the travel axis, at equal radii and equal x: edge-first pairs at mid-angles -45 and 135 deg, face-first three arcs at 0 and +/-118 deg. Taken together they are coaxial with the body, and their rotational symmetry (2-fold for edge-first, 3-fold for face-first) matches the body's symmetry about the travel axis [derived from geometry]. The generic body's wake has no such symmetry, as its body has none.
- D2 [open]: why the rings are partial. A vortex line cannot end in the fluid, so arcs must be parts of loops whose other parts are not detected here (mask V < 0.05, density < 0.75, strict plaquette test) or which lie in the masked zone near the body or have wrapped through the box edge (face arcs sit at x about 0.6, right at the periodic seam, so wrapping contaminates them). Not checked. Until it is, 'two lobes' and 'three lobes' describe detected plaquettes, not whole lines.
- D3 [open]: only the final snapshot was kept, so no time series: no leapfrogging, merging or splitting is tested.

## Score and reading
5 judged: pass W3, W1, W4; pass on the letter W2 (not counted as support); fail W5. 
- Settled [computed, one grid]: the shed vortex structure is made of rings, not a raft of separate vortices; its shape carries the body's symmetry about the travel axis: round for the sphere, 3-fold for vertex-first and face-first, 2-fold lobes for edge-first, unsymmetric for the generic body.
- Not supported: the wake as a many-vortex raft (the Lineage-B raft picture) [open]. What was seen are rings, which are neutral dipole-like objects in cross-section; this is consistent with, but does not test, the earlier result that mixed-sign sets keep their structure [analogical].
- Convergence at finer dx not done; the lobe counts could change with resolution.
