# Td splitting predictions from the shell explorer (written before any 16O numbers were looked at)
30 October 2026. New document; no existing document was changed. Labels: computed, cited, analogical, assumed, open.

## 1. What is predicted
Within a fixed angular degree l, a rank-4 cubic (Td) anisotropy splits the (2l+1)-fold level into irrep clusters. At first order the shifts are fixed multiples of one strength Δ4, so their ratios do not depend on Δ4. Computed with shell_mode_explorer.html (Td matrices from the 24 group elements, anisotropy matrix by quadrature, Jacobi eigensolver). Trace of each row is zero, so the uniform shift Δ0 is separate.

First-order shifts per unit Δ4 [computed] (cluster, dimension):
- l = 2: T2(3) −0.4364; E(2) +0.6547. Ratio E : T2 = 3 : −2, the standard crystal-field barycentre rule [cited, recalled]. This checks the code.
- l = 3: A1(1) −0.8332; T1(3) −0.1389; T2(3) +0.4166. Ratio −6 : −1 : +3.
- l = 4: T2(3) −0.5356; E(2) +0.0824; T1(3) +0.2884; A1(1) +0.5768.
- l = 5: T2 −0.4615; E −0.3525; T1 +0.2350; T2 +0.4615.
- l = 6: A1 −0.5146; T1 −0.3921; T2 −0.2535; A2 +0.2696; T2 +0.4169; E +0.4656.
- l = 7: T2 −0.4589; E −0.3143; T1 −0.2206; A1 −0.0464; T1 +0.4224; T2 +0.4821.
- l = 8: T2 −0.4435; E −0.3936; T1 −0.2271; T2 −0.0389; E +0.4678; T1 +0.4869; A1 +0.5195.

Td content of each degree [computed]: A1 appears at l = 0, 3, 4, 6, 7, 8 and not at l = 1, 2, 5. A2 first appears at l = 6.

## 2. The two project numbers (fitted, not predicted)
- Earlier project note: on the curved shell at l = 8 (λ = 72), Δ0 = −0.242 and Δ4 = 4.404 "reproduce the observed 8.34 and 8.60". Two parameters were tuned to two numbers, so that agreement is a fit.
- [open] Reading the Δ values as shifts of the eigenvalue λ = ω², the l = 8 predictions are: T2 8.355, E 8.368, T1 8.412, T2 8.461, E 8.592, T1 8.597, A1 8.605. That gives 8.355 and 8.597, not exactly 8.34 and 8.60. The convention used in the original note is not recorded here, so the "exact" claim is unreconciled.
- The parameter-free content is the pattern in section 1, and the five other clusters at l = 8 given one fitted pair. Checking them needs the original numerical membrane spectrum, which is not in the project store.

## 3. What this can and cannot test
- Pattern and multiplicities come from group theory, so any Td system shows them (methane, tetrahedral complexes, and the claimed four-alpha structure of 16O). Seeing them elsewhere supports the tool, not the framework.
- Framework-specific numbers would be Δ4 and Δ0 themselves, derived from the Reuleaux-body shell's own shape (its l = 3 and l = 4 cubic harmonic content), not fitted. That derivation has not been done. [open]
- Without it, a comparison with 16O would test only that a single rank-4 term dominates the splitting, which is already standard for spherical tops.

## 4. Rule for any later comparison
Declare which system, which multiplets and which tolerance before reading any measured levels; count every comparison made.

## 5. Direct computation on the real body's outer surface (added 30 October, same session)
Method [computed]: the outer shell is the boundary of the union of the four unit balls centred at the tetrahedron vertices (edge s = 1). Radius function r(n) = max over balls of n·c + sqrt((n·c)^2 − |c|^2 + 1). Its radius runs 1.024 to 1.612, mean 1.3725, matching V3 section 3.2 (1.02, 1.612, 1.372). Laplace–Beltrami modes of this surface solved by Galerkin with real spherical harmonics up to degree 16 (metric g = r^2 ĝ + dr dr, exact for a star-shaped surface), on a 110 × 220 quadrature grid. Convergence: degree 12 against 16 agree to 0.003 or better in frequency. Each cluster was classified by its Td character. Frequencies are quoted as ω·R_eq with R_eq = 1.4357 (equal-area sphere radius), so a sphere gives sqrt(l(l+1)).
Sanity: lowest mode T2 at 1.404 (sphere l = 1: 1.414); l = 2 splits into T2 2.410 and E 2.517; l = 3 appears as A1 + T1 (3.370), T2 (3.600).

Results [computed]:
- Cluster content and ordering follow the first-order table of section 1. l = 6: A1 6.275, T1 6.286, T2 6.404, A2 6.436, T2 6.679, E 6.772 (same order as predicted). l = 7: T2 7.260, E 7.338, T1 7.348, A1 7.493, T1 7.631, T2 7.825 (same order). l = 8: E 8.247, T2 8.274, T1 8.317, T2 8.478, E 8.707, T1 8.795, A1 8.899 (same order except the lowest two, E and T2, are swapped).
- Fitting shifts of λ = ω² from l(l+1) to Δ0 + Δ4·(unit-anisotropy value) gives Δ4/λ0 = 0.134 (l = 6), 0.142 (l = 7), 0.145 (l = 8), Δ0/λ0 = −0.001, 0.004, 0.004. Residual rms about 10% of the spread (l = 6 fits worst; its A2 level sits where higher-rank terms, not rank 4, put it).
- The project's fitted pair at l = 8 (Δ4 = 4.404, Δ0 = −0.242, so Δ4/λ0 = 0.061) is not reproduced: the direct computation gives a cubic split about 2.4 times larger and a Δ0 near zero or slightly positive. The project's quoted modes 8.34 and 8.60 cannot be matched to any cluster here in either unit s or R_eq. Their original body, units and normalisation are not recorded, so the discrepancy is unresolved. [open]

Dimensionless numbers owned by the geometry [computed, nothing fitted]: Δ4/λ0 ≈ 0.14 for l = 6 to 8, and an l = 8 frequency spread ω_max/ω_min = 8.899/8.247 = 1.079.

Limits: (a) first-order, single-rank picture holds only roughly (the surface varies by 43% in radius, so modes of neighbouring l mix); (b) the shell is a surface, and nothing here maps shell degree l to a nuclear angular momentum J, so comparing to any nuclear spectrum would need that map declared first [assumed]; (c) the core (intersection) surface was not run.
Script: shell_lb.py (in this project).

## 6. Core surface (intersection of the four balls), run 30 October
Same method and script (shell_lb.py with the argument "core"; the clustering tolerance was loosened with TOL=4e-3 because the core has edges and four corners). The core surface has radius 0.3876 to about 0.61 (mean 0.460, area 2.976, R_eq 0.4866). [computed]
- Convergence is worse than for the outer shell: clusters move by about 0.03 in frequency between degree 12 and degree 16 (0.002 for the outer shell), and several clusters are near-degenerate and merge. Treat the numbers below as good to roughly ±0.03 in ω·R_eq.
- l = 8 region (degree 16): T2 8.292; E 8.354; T1 + T2 together 8.475; A1 8.634; E + T1 together 8.661 to 8.672. The content is complete (A1 + 2E + 2T1 + 2T2 = 17). The ordering differs from the first-order rank-4 table in two places: T1 and T2 coincide where the table separates them, and A1 sits just below E and T1 and not above them. So the single-rank-4 picture fits the core less well than the outer shell.
- Spread of the l = 8 clusters in λ = ω²: about 6.4 on λ0 = 72, i.e. 0.089 of λ0. Outer shell: 0.155. The project's fitted pair gives 0.059. The core is nearer the fitted figure (about 1.5 times it, against 2.6 times for the outer shell) but does not match it, and its uncertainty is about 10%.
- The project's quoted 8.34 and 8.60 fall inside the core's l = 8 span (E 8.354; A1 8.634, T1 8.661, E 8.672). That is not evidence: the core has seven l = 8 clusters in about 0.4 of frequency, so any number in that range lies within about 0.03 of one of them. Without the original body, units and normalisation, the agreement cannot be tested. [open]
- Status of the question "where did Δ0 = −0.242, Δ4 = 4.404 come from": unresolved. The outer shell is clearly not it; the core is not excluded but is not shown either.
