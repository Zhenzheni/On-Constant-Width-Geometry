# Pre-registration: Mach number on fixed-density shells as an onset precursor (written before running)
16 Nov 2026. New document; no existing project document changed. Labels: derived, computed, assumed, null, open. Follows claude/prereg_size_mach_2026-11-15.md.

## Why the plan changed before any run [assessed]
I proposed locating the M = 1 surface. Thinking it through before coding: in Gross-Pitaevskii the sound speed is sqrt(n), and n falls to zero at the body, so M = |u - U| / sqrt(n) exceeds 1 on a density contour around ANY moving body at ANY speed (the earlier maps showed M about 2 at a subcritical 0.45, which this explains). So "where M = 1" is not a threshold. Replacement, fixed before running: take M on a shell of fixed density, n in [0.5 - 0.05, 0.5 + 0.05], a density that is defined by the fluid, not by my floor. Then M_shell(t) = max over shell cells of |u - U| / sqrt(n). It rises with body speed; the speed at which it first reaches 1 is v*. Also run shells 0.3 and 0.7 as a robustness check (same width +-0.05).

## Runs [computed when done]
Standard grid 64^3 dx 0.5 dt 0.025, s = 8, w = 0.6, slow ramp: vmax 0.8, ramp 30 (speed = 0.8 t / 30), Tend 45, shell scan every 20 steps (0.5 time units, speed resolution 0.013), strict detector as before (mask V < 0.05, 6 plaquettes, two checks, every 10 steps), stop 2.0 after onset. Bodies: tetrahedron vertex first, edge first, face first, generic; sphere of equal volume (R = 3.72). v* is recorded for each shell as the body speed at the first scan with M_shell >= 1; none if never reached before the run stops. Convergence runs: s = 6, dx 0.5 (L = 32) and dx 0.375 (L = 24, dt 0.0141), four tetrahedron orientations, shell 0.5, same ramp.

## Predictions (assumed, from the earlier onset ordering vertex < generic < edge < face and sphere between vertex and face)
- Q1: for shell 0.5, v*(vertex) < v*(sphere) < v*(face): both inequalities hold.
- Q2: Spearman rank correlation, over the 5 bodies, between v* (shell 0.5) and strict onset time is at least 0.8 (a missing v* makes Q2 untestable).
- Q3: Q1's ordering also holds for shells 0.3 and 0.7.
- Q4: at the first crossing, the argmax cell of the 0.5 shell is classed non-face in at least 3 of 4 tetrahedron orientations (class rule: vertex within 2.0 of a vertex, edge within 1.5 of an edge arc, else face).
- Q5 (convergence): v* of shell 0.5 differs by less than 10 percent between dx 0.5 and dx 0.375 in at least 3 of 4 orientations at s = 6.

## Counting
5 judged: Q1 to Q5. A miss is a null, not retuned. Thresholds fixed; any change after results is a post-hoc amendment. v* is a precursor candidate only; no claim that M = 1 on a shell is the nucleation criterion unless Q1 and Q2 both pass, and even then it is a correlation on one grid [open].

---
# RESULTS (appended 16 Nov 2026; thresholds unchanged)
Process note: this document was written on disk before any run, but uploaded to the project after the runs had started. Content was not changed in between except this appendix. Runs: scratchpad t15.js groups A to D. Class codes: vertex / edge / face. Speed resolution of v* is 0.013, so differences below that are ties.

## Main runs (s = 8, dx 0.5, ramp 30 to vmax 0.8, shell scan every 0.5 time units) [computed]
| body | v* shell 0.3 | v* shell 0.5 | v* shell 0.7 | class at crossing (0.5) | strict onset t |
|---|---|---|---|---|---|
| tet vertex first | 0.279 | 0.399 | 0.533 | edge | 32.75 |
| tet generic | 0.279 | 0.399 | 0.506 | edge | 32.50 |
| tet edge first | 0.293 | 0.413 | 0.546 | edge | 35.00 |
| tet face first | 0.293 | 0.439 | 0.573 | edge | 41.50 |
| sphere, equal volume | 0.319 | 0.466 | 0.573 | face (surface) | 38.50 |
- Q1 FAIL [null]: v*(vertex) 0.399 < v*(sphere) 0.466 holds, but v*(sphere) 0.466 < v*(face) 0.439 does not: the face-first tetrahedron crosses M_shell = 1 at a LOWER speed than the sphere, although its strict onset (41.5) is later than the sphere's (38.5).
- Q2 PASS [computed]: Spearman rho between v* (shell 0.5) and onset time = 0.875 (sum d^2 = 2.5 with vertex and generic tied at 0.399, a resolution tie). Pass is driven by the three tetrahedron orientations ordering consistently (vertex, generic < edge < face); the sphere is the rank outlier.
- Q3 FAIL [null]: shell 0.3: sphere 0.319 vs face 0.293, wrong order; shell 0.7: sphere 0.573 vs face 0.573, tie, not strictly less.
- Q4 PASS [computed], 4 of 4: the argmax cell at crossing is edge class in every tetrahedron orientation (never face class). Note: the 'face' class for the sphere is just its surface; and the cell at crossing is a threshold event, so this says where M first reaches 1 on that shell, not where vortices form.
- Q5 PASS [computed], 4 of 4 (s = 6, dx 0.5 vs 0.375): v* 0.426/0.413 (vertex, 3.0 percent), 0.426/0.421 (edge, 1.2), 0.439/0.436 (face, 0.8), 0.399/0.398 (generic, 0.3). Strict onsets on the two grids agree within 1.1 (34.25/34.12, 37.0/36.24, 41.0/40.6, 34.25/33.84).

## Score and reading
5 judged: 3 pass (Q2, Q4, Q5), 2 fail (Q1, Q3).
- Settled [computed, this grid]: the shell-Mach crossing speed is grid-stable and orders the tetrahedron orientations the same way as onset (vertex, generic < edge < face). It is not a stand-alone onset criterion: it fails to place the sphere correctly relative to the face-first tetrahedron.
- It is also a weak precursor in time: every crossing occurs at 0.28 to 0.57 speed, while strict onsets come only after the body has reached its hold speed 0.8 (t = 30) and then 2.5 to 11.5 time units more. Vortex shedding is therefore governed by something that accumulates with time at speed (consistent with the earlier onset-delay findings), not by the instant M_shell reaches 1.
- Open: what separates the sphere from the face-first tetrahedron. Candidates not tested: wake size or accumulated circulation, boundary-layer separation, not local Mach alone [speculative].
