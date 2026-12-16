# 3D clusters under the shell-overlap interaction: declarations (written before any run)
8 Nov 2026. Labels: assumed, computed, cited (recalled), null, open.

## Model [assumed, Chris's bubble-raft reading]
- N bodies of diameter s = 1 (touching at centre distance 1). Each carries a shell of radius 1. Attraction: pair energy U(d) = -eps * V_lens(d), V_lens(d) = pi (4 + d)(2 - d)^2 / 12 for d < 2 (the overlap volume of two unit balls), eps = 1; zero for d >= 2. Contact repulsion: K (1 - d)^2 for d < 1, K = 1000. Nothing else.
- This is the simplest version of "overlap changes the effect"; it has no free parameter other than K (set large).

## Controls [declared]
- Optimizer control: the same code on Lennard-Jones clusters must reproduce the known global minima (-3, -6, -9.104, -12.712, -16.505, -19.822, -24.113, -28.422, -32.766, -37.968, -44.327 for N = 3..13) to 1e-3, or the search is not trustworthy. [cited, recalled]
- 300 random starts per N.

## Measures [computed]
E_min(N); contacts (pairs with d < 1.02); near contacts (1.02 <= d < 1.10); coordination histogram; for N = 13 the energies of an icosahedron, a cuboctahedron and the found minimum.

## Predictions (stated now, my confidence in brackets)
P1 N = 4 is the regular tetrahedron, 6 contacts [high]. P2 N = 6 is the octahedron, 12 contacts [high]. P3 N = 7 is the pentagonal bipyramid, 15 contacts [medium]. P4 N = 13 is icosahedral, not cuboctahedral [about 60%]. P5 the minimum for N = 5 is the trigonal bipyramid (9 contacts), not the square pyramid [high].
Expected chance behaviour: none; these are checks of a generic potential. Any result shared with Lennard-Jones is generic, not specific to the geometry. Comparisons against nature: 0.

## Amendment 1 (same day, before any overlap result was used)
The optimizer control FAILED at N = 13 with 150 random starts (found -41.44, known -44.33): random starts do not find the icosahedral minimum. By the declared rule the N = 13 search was not trustworthy. Fix: basin hopping (30 starts, 2400 hops) for N = 10..13; control then passed for LJ at N = 10, 11, 12, 13 (all within 3e-5). First-run overlap energies for N = 11..13 were unconverged and are discarded; N = 3..9 (control passed at those N with random starts) and N = 10 (reproduced by basin hopping, same E) stand.

## Results [computed]
| N | E_min | contacts (d<1.02) | near contacts (1.02..1.10) | shape |
|---|---|---|---|---|
| 3 | -3.931 | 3 | 0 | triangle |
| 4 | -7.862 | 6 | 0 | tetrahedron |
| 5 | -11.995 | 9 | 0 | trigonal bipyramid |
| 6 | -17.193 | 12 | 0 | octahedron |
| 7 | -21.934 | 15 | 1 | pentagonal bipyramid |
| 8 | -26.852 | 18 | 0 | (coordination 4,4,4,4,5,5,5,5) |
| 9 | -31.977 | 21 | 2 | |
| 10 | -37.379 | 24 | 3 | |
| 11 | -43.042 | 27 | 4 | |
| 12 | -49.605 | 30 | 4 | |
| 13 | -56.528 | 33 | 4 | distorted 12-around-1, neither icosahedron nor cuboctahedron |
- Predictions: P1 tetrahedron yes; P2 octahedron yes; P3 pentagonal bipyramid yes; P5 trigonal bipyramid yes; P4 (N = 13 icosahedral) NO. Relaxed icosahedron E = -55.84, cuboctahedron E = -55.69, both above the found -56.53. Four of five predictions held.
- Contacts = 3N - 6 for every N from 3 to 13: the isostatic count for rigid sticky-sphere clusters [cited, recalled: sticky hard sphere cluster literature, not checked]. Generic, not specific to this geometry.
- Frustration signature: the pentagonal bipyramid has apex-to-apex distance 1.0515 against contact 1.0, the gap left by five tetrahedra around an axis (deficit 7.356 deg). It appears as the single near-contact at N = 7; near contacts grow to 4 by N = 11..13.
- N = 13 differs from Lennard-Jones (icosahedron): this potential's attraction extends to distance 2 (the lens), which favours a different 13-body arrangement. Potential-specific, so not a result about the framework.
- Not done: 600-cell or S3 closure; larger N; any comparison with nature (0).
