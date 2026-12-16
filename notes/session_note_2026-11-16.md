# Session note and current positions, 13 to 16 November 2026
New document. No existing project document was edited; claude/session_note_2026-11-02.md and claude/state_of_play_2026-11-11.md are untouched and wait for Chris's go. Labels: derived, computed, cited, assumed, analogical, speculative, null, open.

## 1. What was done
1. Aaron review (claude/aaron_hfe_review_2026-11-13.md): 2/n! leading coefficients are repeated integration of 2 pi; C_n are r-dependent polynomials; C2 forces T3 = (4 pi/3) r^3; T4 = (pi/3) r^4 - (pi - 2) r^2 does not equal the true V4 = (pi^2/2) r^4. His wider claims (Navier-Stokes, Oort cloud and others) are cited only, not checked.
2. OpenAI Navier-Stokes paper, checked against the supplied text: its geometry is an ansatz (axisymmetric column, annulus rings, phase torus). No link to Aaron's C_n found. The public priority dispute is a separate matter and nothing here decides it.
3. 3D local exponents (claude/prereg_edge3d_2026-11-14.md).
4. 3D Gross-Pitaevskii obstacle lab (claude/superfluid_edge_lab.html) and four preregistered rounds: sim3d (14 Nov), birth and rounding (15 Nov), size and Mach (15 Nov), sonic shell (16 Nov).
5. Side builds, not tests: Square Drill, Godel Universe.

## 2. Current positions
### Derived or computed, solid for this setup
- Edge flow speed goes as r^(-1/4) (lambda = 3/4, derived; FEM gives 0.7502). Vertex lambda = 0.8414, speed exponent -0.159 (computed by Neumann eigenproblem on the sphere minus the quarter-sphere cone, validated by half-space 0.99987 and the 120-degree wedge). [derived, computed]
- The Reuleaux tetrahedron goes critical earlier than an equal-volume sphere in vertex-first, generic and edge-first travel, and later in face-first travel. Strict onsets at s = 8, vmax 0.8: vertex 14.75, generic 15.5, edge 17.5, face 25.5; sphere 21.0 to 21.75 across sizes. [computed, one grid, one detector]
- The effect is not size and not shadow area: sphere onset barely moves over R 3.72 to 4.05 (P9 failed), and the tetrahedron beats equal-width and area-matched spheres by more than 1.0 in 3 of 4 orientations (P10, P11 passed). [computed]
- Rounding the edges delayed the sphere more than the tetrahedron, the opposite of the 2D-based prediction (P7, P8 failed). The 2D-derived intuition that rounding should erase the tetrahedron's advantage is not supported. [null]
- Generic critical speed on the standard grid is bracketed (0.5, 0.6]; the fast 32^3 grid overestimates it. [computed]
- Shell-Mach crossing speed (Mach number on a density-0.5 shell) orders the tetrahedron orientations as onset does and is grid-stable within 3 percent (Q2, Q4, Q5 passed). It does not place the sphere correctly against the face-first tetrahedron (Q1, Q3 failed), and the crossing comes at 0.28 to 0.57 speed while onset comes only after the body has held full speed for several more time units. So it is a correlate, not a criterion. [computed]

### Weak or caveated, do not rely on
- Mach-map argmax locations (P12, P13): the maximum sits at the density floor, so they show where speed relative to a small sound speed is largest in the depleted skin. [computed, weakened by my own caveat]
- Birth-depth numbers: reported depth followed the detector mask three times (about 1.9, 1.8, 0.93). P15 passing locates nothing. [computed]
- Fast-grid late onsets are contaminated by wrap-around in the small box. [caveat]

### Open
- Where vortices are actually born. Neither detector nor the Mach maps separate the site from their own cutoffs.
- What separates the sphere from the face-first tetrahedron (earlier onset for the sphere although M_shell crosses later). Untested candidates: accumulated circulation in the wake, boundary-layer separation. [speculative]
- Whether any of this carries to the Lineage-B physical reading (parents as vortex cores, membrane shells). Nothing in these runs tests that; the 3D obstacle is a body in a superfluid, not yet a vortex pair. [open]

### Tally of declared comparisons this stretch
sim3d: P1 pass, P2 not satisfied, P3 fail, E1 pass (E2 post hoc). Birth and rounding: P5 untestable, P6 to P8 fail. Size and Mach: P9 fail, P10 to P15 pass (P12, P13, P15 weakened). Sonic shell: Q1, Q3 fail; Q2, Q4, Q5 pass. Passed with real content: P1, E1, P10, P11, P14, Q2, Q5. Failed: P3, P6, P7, P8, P9, Q1, Q3.

### Analogies kept at the analogical level
- Godel universe: light-cone tipping resembles sound-cone tipping where flow exceeds sound speed [analogical]. Break: a superfluid has absolute lab time, so it gives horizons and ergoregions, never closed timelike curves. No link to the Reuleaux geometry.
- Square drill: Reuleaux triangle covers 98.82 percent of the square (cited 98.77), pentagon 88.11, heptagon 82.54, circle 78.98 (pi/4 = 78.54); a 100 percent shaved triangle still covers 97.94 percent. [computed, raster 400 by 400]

## 3. Standing rules in force
Label every claim; geometry supplies structure, not substance; attempt before asking; declare predictions and count comparisons before running; no after-the-fact numerology; Lineage A and B separate; no edits to existing project documents without an explicit go; session_note_2026-11-02 stays frozen until Chris says so.

## 4. Suggested next steps (none started)
1. Accumulated circulation and wake size as an onset predictor: preregister, then measure before onset in the five bodies.
2. A head-on pair or a second dipole, closer to the Lineage-B picture.
3. Vortex-line tracking back from detected lines at fine dx, to settle birth site.
4. On Chris's go: fold sections 2 and 3 into state_of_play and the 2 November note.

## 5. Pages
Superfluid edge lab https://claude.ai/artifact/PmVhpDeLrjBAppZM3fQ8QJ ; Square Drill https://claude.ai/artifact/9W72z1uh4VCtJF9oRz7Mwx ; Godel Universe https://claude.ai/artifact/Nv75tyTAE2KMsKTNT313MN
