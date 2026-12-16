# Session note: simulations, roles, pre-registration and the Td shell spectrum
26–31 October 2026. Labels: derived, computed, cited, assumed, observation, analogical, speculative, null, open. No existing project document was edited in this period; everything below is new files, published pages, or project memory.

## 1. What was built (published pages, each saved under claude/)
- impostors_lab.html: four generators of equal ring spacing (A standing shells, B periodic ejections, C instrument mesh, D display banding), a measuring tool and a rule-out engine. [computed]
- onset_of_convection.html: linear Rayleigh–Bénard onset, Ra_c = 27π⁴/4 (free) and 1707.762 (rigid), Taylor–Couette thin-gap analogy. Carries a project-note bullet on Susan Burns' spectra with no claims. [derived]
- shell_mode_explorer.html: real spherical harmonics, Td irreps, l = 8 gives A1 + 2E + 2T1 + 2T2; A2 first at l = 6. [computed]
- lensing_bench.html: weak-field deflection from a rotation law; Sun check 1.7512″. Deflection is conditional on the assumed response of light to the GPM potential. [derived / conditional]
- solar_sim.html: one synthetic Sun seen from Earth and a second spacecraft, four causes of equal ring spacing, light-travel delay, per-hypothesis predicted spacing table. Rotation law and mesh pitch (363 µm) are recalled, not checked. [assumed]
- Working note PDF (15 pages, 29 Oct) and the sky-inside-S³ section 6.4 added to it.

## 2. Susan Burns thread
- [observation] Project memory says her Taylor-instability spectra are a third path to the observer condition and that her Saffman–Taylor results are awaited. The observer condition and what a successful result looks like are not recorded anywhere. [open]
- Her work is mainly Hele-Shaw (Saffman–Taylor viscous fingering). The Rayleigh–Bénard and Taylor–Couette numbers do not apply to it; the first Quora question draft was aimed at the wrong problem and was replaced by a Hele-Shaw version.
- [assumed] Standard linear theory gives a band of unstable wavelengths and a fastest-growing one set by viscosity contrast, speed, gap and surface tension (recalled, unchecked). A two-layer page (standard theory plus an equal-spacing comb over pasted spectra) was proposed, not built. Geometry cannot supply the Hele-Shaw physics.
- Status: Quora question drafted; not yet posted.

## 3. Strong-nuclear roles and the pre-registration (claude/preregistration_roles_and_numbers.md)
- Roles stated by Chris [stated]: heart = the 2D three points A, B, C; skin = what happens on the naive Reuleaux triangle in the 3D lift (confirmed 29 Oct as the flat-faced tetrahedron with 0.184 s face bulge); membrane = the sphere casing created in the lift. Gaps are in the geometry. [speculative] Membrane = electromagnetism as leakage from the strong field (not standard physics).
- [computed] 235 MeV (an input) = 0.18% above m_p/4, so s = 0.8397 fm is within 0.2% of the proton charge radius (0.8414(19) fm; 0.840(3)(2) fm in a dispersion analysis). If 235 was chosen as m_p/4, that match is the anchor and not a test.
- [computed] Mass radius 0.75 fm (no uncertainty given; model-dependent) is 0.89 s; none of nine ledger lengths is within 10%. Nine comparisons were made after seeing the target, counted as exploration.
- [correction] An earlier statement that the roles fix a simple radial order was wrong: the centres sit 0.61 s from the centroid, between the inner radius 0.39 s and outer 1.61 s.
- [open] Decisions needed: which length is the strong/mass extent; what "leakage" means numerically (flux, surface fraction, coupling ratio); whether the membrane carries the confinement tension; whether 235 MeV was chosen as m_p/4.
- Chance-match arithmetic: at 1% tolerance, about 0.9% per random pair, so roughly 2.6 chance hits in 300 comparisons. This is why values are not chosen after the fact.
- Sourced values: 1/α = 137.035999177(21) (NIST CODATA 2022 wallet card); string tension √σ about 440 MeV from a lecture note (weak source); ħc = 197.327 MeV fm recalled.

## 4. Light functions (project memory: areas/light-functions.md)
- [stated] Five functions: caustic (most intense), prismatic, kinetic, scotopic, cryptic. Names end in "-tic" deliberately (light needs time). Not found in earlier project files.
- [observation] Searches found no other source using the five as a set. Caustic, prismatic and scotopic are standard terms individually; kinetic and cryptic are Chris's use. "Dysphotic" (the ocean's 200–1,000 m twilight zone, NOAA) suggested as a -tic-ending replacement for scotopic; scotopic vs mesopic distinction noted. Post says prismatic is "scattering"; in optics it is dispersion.
- [analogical] Mapping to the framework: caustic ↔ focal/reverse-ray-trace structure; prismatic ↔ curvature splitting a degenerate level; kinetic ↔ the fork sweep; twilight ↔ thresholds; cryptic ↔ what the construction hides. "Politic" read as a second axis (agreement among waves). None has a number attached.

## 5. Td shell spectrum (claude/td_splitting_predictions.md, claude/shell_lb.py)
- [computed] First-order rank-4 cubic splitting table for l = 2 to 8; ratios independent of strength (l = 2: E : T2 = 3 : −2). A1 occurs at l = 0, 3, 4, 6, 7, 8 only.
- [cited] Td labels are standard for tetrahedral molecules; Bijker and Iachello (arXiv 1403.6773) claim evidence for a 4α tetrahedral structure in ¹⁶O (hedged; ground-state band 0⁺, 3⁻, 4⁺, 6⁺). Group-theory patterns arise in any Td system, so this does not support the framework specifically.
- [computed] Direct Laplace–Beltrami modes on the real body's outer surface (union of four balls; radius 1.024 to 1.612): cluster order matches the first-order table for l = 6, 7 and, for l = 8, except the lowest two. Δ4/λ0 = 0.134, 0.142, 0.145 for l = 6, 7, 8; Δ0/λ0 near zero. l = 8 spread ω_max/ω_min = 1.079.
- [null / open] The project's earlier fitted pair (Δ4 = 4.404, Δ0 = −0.242, Δ4/λ0 = 0.061) and the quoted modes 8.34 and 8.60 are not reproduced by the outer shell (spread 2.6 times too large). The core surface (intersection of balls) is closer (1.5 times) but converges poorly (±0.03) and does not match. The origin of the old numbers is unresolved without its body, units and normalisation.
- Limits: first-order single-rank picture is accurate only to about 10%; no map from shell degree l to nuclear angular momentum J is declared.

## 6. Open items, in order
1. Post the Hele-Shaw question to Susan; record her answer and what the observer condition needs from it.
2. Decisions in section 3 (four items).
3. Solar frames: two frames of one event from different viewpoints or channels, to run through the impostors lab.
4. Where the old Δ0, Δ4 came from (original body and units), or drop them in favour of the outer-shell numbers.
5. Declare an l-to-J map and tolerance before any ¹⁶O comparison; count every comparison.
6. Standing items: k = 3.284 formula; V3 edits (knot/link proof, standing-wave subsection) need an explicit go; circles-in-the-sky literature; GOES class lookup; reply to Aaron Schoenman; telling Turner and Furner; Karma Coin files not saved to the project; angular characterisation of the reverse ray trace; lensing profiles to compare with the √log growth.

## 7. Files added this period
claude/solar_sim.html, lensing_bench.html, shell_mode_explorer.html, onset_of_convection.html, impostors_lab.html, preregistration_roles_and_numbers.md, td_splitting_predictions.md, shell_lb.py, and this note.
