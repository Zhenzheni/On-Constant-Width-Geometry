# What the framework must reproduce: declarations (written before any new fitting)
8 Nov 2026. New document; no existing project document was changed.
Labels: derived, computed, cited, assumed, speculative, null, open.

## 1. Purpose and rules
- This is the checklist that decides whether a geometric extension (4D chain, new dimensions, a physical reading) earns a claim. Each item has: the target, where the target comes from, which geometric quantity is allowed to match it, and whether that role has been declared. A comparison is only made when the role is declared first.
- Every comparison made is counted. Tolerance is set per item before values are compared. Chance-match illustration: at tolerance t on a log scale spanning D decades, one random pair matches with probability about 2t / (D ln 10).
- Two lineages stay separate (decided by Chris): Lineage A is pure geometry; Lineage B carries the strong-nuclear-field reading. Part A below belongs to A; Parts B and C belong to B.

## 2. Part A: internal results that any extension must preserve (all [derived] or [computed], from the project ledger and this session)
| # | Result | Value | Status |
|---|---|---|---|
| A1 | Real four-sphere body bulge past the flat tetrahedron | 0.184 s | derived |
| A2 | Cap geometry from the tetrahedron | centroid-to-vertex sqrt6/4 = 0.612 s; inner 0.388 s; outer 1.612 s | derived |
| A3 | Void of an isolated unit; join | 19% (solid balls), interior 12% with membrane shell, total 34%; 7-bundle packing at hex spacing 1.039 drops the central 19% to 0.0% | computed |
| A4 | Gap solid angle at each vertex; closure | pi sr each, 4 bodies close 4 pi | derived |
| A5 | Surviving points after corner removal | 15 (4 centres, 6 arc midpoints, 4 face centres, 1 centroid) | derived |
| A6 | g derivation | g = 6 sqrt2 / (1 + sqrt6/4) = 5.263 s/tet^2 | derived |
| A7 | Register ladder | theta_BC / (2 pi / 3) = [1;10,6,4,2,2,1,1,2,...]; denominators 1, 10, 61; closure errors 11.81, 1.897, 0.429 deg (mod 120); 5.69 deg at n = 30 | derived, computed |
| A8 | BC ring knot type | spine unknot, winding (1,11); rails Hopf-linked pairwise; three rails T(3,3) link | computed |
| A9 | Fork opening angle | theta(d) = 2 pi/3 - 2 asin(d/2s), 120 deg unreachable limit | derived |
| A10 | Curved shell, Td content at l = 8 | A1 + 2E + 2T1 + 2T2 = 17 | derived |
| A11 | Simplex chain (this session) | collapse radius sqrt(n / 2(n+1)); edge angle at collapse arccos(1/n); core volumes 0.7045, 0.4211, 0.2285 for n = 2, 3, 4; slice identity exact | derived, computed |
| A12 | Self-similarity | sqrt6/9 = 0.272 contraction, centroid unique fixed point | derived |
Rule: an extension that changes any A-row value fails unless the change is derived and stated.

## 3. Part B: external numbers a physical (Lineage B) reading would have to reproduce
Columns: target and source; role required [declared?]; tolerance; status.
| # | Target | Source / quality | Geometry role required | Declared? | Status |
|---|---|---|---|---|---|
| B1 | Proton charge radius 0.8414(19) fm or 0.840(3)(2) fm | NIST CODATA / arXiv 2211.05419 | the sphere radius s sets the length scale | yes (anchor) | not a test: s is set from mc^2 = hbar c / s = 235 MeV |
| B2 | Proton mass radius about 0.75 fm | CERN Courier, loosely pinned, no stated uncertainty | which single length is the strong or mass extent | NO | cannot test; nine lengths tried after the fact, none within 10% (exploration) |
| B3 | alpha = 1/137.036 | NIST CODATA 2022 | what "leakage" is quantitatively (flux, area fraction, coupling ratio) | NO | cannot test; no coupling defined |
| B4 | String tension sqrt(sigma) about 440 MeV | arXiv nucl-th/0409021, lecture-note figure | what carries the tension (Chris, 8 Nov: NOT the membrane) | NO | cannot test; no geometry part is assigned the tension |
| B5 | Hierarchy: (M_Pl,red / 246 GeV)^2 about 9.8e31 | recalled, not looked up | which geometric quantity is the warp; how many steps | NO | do NOT compute step powers of sqrt6/9 until a role and a step count are declared (a ladder of powers always lands near something) |
| B6 | SPARC rotation curves (175 disks) | Lelli et al. 2016 | the density profile from void/join, k = 3.284 | partly | computed: median chi2/dof 1.22; mixed (2.12) against baryonic-dark-matter slot; bulge-dominated failure; RAR comparison pending |
| B7 | Tully-Fisher slope V proportional to R^0.247 | emerged unimposed | none | n/a | computed, not independently reproduced |
Present status: of seven targets, one is an anchor, one is a fit with a stated failure mode, and four cannot be tested because no role is declared.

## 4. Part C: decisions needed from Chris before any Part B item can be tested
1. Which single geometric length is "the strong or mass extent" (heart, skin, or both; measured from which origin)? Unlocks B2.
2. What is "leakage" quantitatively: a flux through the openings, a fraction of surface, a coupling ratio? Unlocks B3.
3. ANSWERED (Chris, 8 Nov): the membrane does not carry tension; it is EM, a field effect outside the heart and skin. B4 therefore needs a different carrier (heart, skin, or neither); open.
4. What is the warp: a per-step factor, a ratio of lengths, and how many steps? Unlocks B5.
5. Was 235 MeV chosen as m_p/4 or independently? (0.18% agreement is a lead only if independent.)

## 5. Part D: what would count as failure
- A-row value changes without derivation.
- A declared role, once compared, misses by more than its tolerance: recorded as a null for that role, not retuned.
- More than the expected chance count of hits across the comparison list.

## 6. Not claimed
Nothing here shows that the geometry is the strong nuclear field, or that any fourth coordinate is physical. The 4D chain and the Gamma polynomial comparisons are in claude/results_4d_chain_2026-11-05.md and claude/prereg_gamma_vs_core_2026-11-05.md. The 5-cell and 600-cell comparison was null.
