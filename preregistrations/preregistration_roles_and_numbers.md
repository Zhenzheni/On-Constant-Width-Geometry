# Pre-registration draft: geometry roles and nuclear-scale numbers
29 October 2026. Lineage B (strong-nuclear reading). New document; no existing project document was changed.
Labels: derived, computed, assumed, cited, speculative, null, open.

## 1. Purpose and rule
The geometry is taken as possibly the physical thing, with the strong nuclear field as its configuration. To avoid numerology, each role is stated first, the physical quantity it should match is fixed second, and values are compared third. Every comparison made is counted in section 6.

## 2. Roles (stated by Chris, 29 October)
- Heart: the 2D three points A, B, C (the three generating circle centres).
- Skin: what happens on the naive Reuleaux triangle in the 3D lift (the flat-faced tetrahedron whose faces bulge 0.184 s).
- Membrane: the sphere casing, created in the 3D lift when the spheres become apparent.
- Gaps: all in the geometry; no medium.
- [speculative] Physically, the membrane is electromagnetism, as leakage from the nucleus (the strong nuclear field). Not standard physics: in the standard picture EM is a separate interaction, and "leakage" is used for the residual nuclear force between nucleons.

## 3. Anchor
- [assumed] mc^2 = hbar c / s = 235 MeV was an input (Chris). With hbar c = 197.327 MeV fm (recalled, not looked up here), s = 0.8397 fm.
- [computed] 235 MeV is 0.18% above m_p/4 = 234.57 MeV (m_p c^2 = 938.272 MeV, derived from the NIST wallet card constants). So s is within 0.2% of the proton charge radius, and s / (hbar/m_p c) = 3.99 against r_p / (hbar/m_p c) = 4.00.
- Consequence: a membrane length equal to the sphere radius s, set against the charge radius, is the anchor again and not a test.

## 4. Sourced physical numbers
| Quantity | Value | Source | Notes |
|---|---|---|---|
| Fine-structure constant | 1/alpha = 137.035 999 177(21) | [NIST CODATA 2022 wallet card](https://pml.nist.gov/cuu/pdf/wallet_2022.pdf) | alpha = 7.297 352 5643(11)e-3 |
| Proton charge radius | 0.8414(19) fm (CODATA 2018); 0.840(3)(2) fm (dispersion analysis, 2022) | [arXiv 2211.05419](https://arxiv.org/pdf/2211.05419), Table 1 | quoted there, not read from CODATA directly |
| Proton mass radius (gluonic gravitational) | 0.75 fm, no uncertainty given in the article | [CERN Courier](https://cerncourier.com/a/locating-the-proton-mass/) | model-dependent fit to J/psi photoproduction near threshold; other analyses differ and the value is loosely pinned |
| Scalar gluon radius | about 1 fm | same article | larger than both radii above |
| String tension | sqrt(sigma) about 440 MeV, about 1 GeV/fm | [arXiv nucl-th/0409021](https://arxiv.org/pdf/nucl-th/0409021), section 1.2.1.1 | from quarkonium potentials; a lecture-note figure |
| m_p c^2 | 938.272 MeV | derived from the wallet card constants | not a quoted value |

## 5. Geometry lengths from the ledger, scaled by s = 0.8397 fm
| Length (centroid-based) | In s | In fm |
|---|---|---|
| 2D circumradius of A, B, C | 0.5774 | 0.485 |
| 3D centre-to-centroid | 0.6124 | 0.514 |
| Flat-face inradius | 0.2041 | 0.171 |
| Bulge past flat faces | 0.1835 | 0.154 |
| Inner radius of real body | 0.3876 | 0.325 |
| Mean inner radius | 0.46 | 0.386 |
| Sphere radius (membrane casing) | 1.0000 | 0.840 |
| Mean outer radius | 1.37 | 1.150 |
| Outer radius of real body | 1.6124 | 1.354 |
Correction to an earlier note in this session: I said the roles fix a simple radial order, heart inside skin inside membrane. They do not. The centres (heart) sit 0.61 s from the centroid, between the inner radius (0.39 s) and the outer radius (1.61 s), so no single-origin order follows until a length is declared for each role.

## 6. Tests and status
- T1, size anchor: charge radius against the sphere radius s. [computed] Agrees within 0.2%, but it is the anchor (section 3). Not a test.
- T2, mass radius: the strong or mass extent should correspond to one geometry length. Mass radius / s = 0.89 (0.75 / 0.8397). [computed] None of the nine lengths in section 5 is within 10% of 0.89 s; the nearest is the sphere radius at 1.00 s (12% off). Nine comparisons were made after the target was known, so this counts as exploration. [open] The mass-radius value itself has no stated uncertainty, so this is a weak null at most.
- T3, EM leak ratio: the membrane should give alpha = 0.0073 (or an EM-to-strong coupling ratio, with the scale fixed since alpha_s runs). [open] No role-defined geometry quantity maps to it yet. The only leak-like numbers in the ledger are volume or solid-angle fractions (19% void; each opening subtends pi sr, a quarter sphere), which are not couplings. A flux or coupling definition has to be written down before any number is compared.
- T4, confinement scale: sqrt(sigma) s / hbar c = 1.87 at the anchor. [open] No role is assigned to a tension scale; the membrane is the natural candidate but this is not yet stated.
- Comparison count so far: 9 (T2). Chance-match illustration: at 1% tolerance and values spread over a factor of ten, one random pair matches with probability about 0.9%, so 300 pairs give about 2.6 chance hits (rough).

## 7. Decisions needed from Chris
1. Which single geometric length is "the strong or mass extent": heart, skin, or heart plus skin, and measured from which origin?
2. What is "leakage" quantitatively: a flux through the openings, a fraction of surface, a coupling ratio? This defines T3.
3. Whether the membrane also carries the confinement tension (T4).
4. Whether 235 MeV was chosen as m_p/4 or independently; if independently, the 0.18% agreement is itself a lead and should be recorded as such, with the number of ways it could have been matched.

## 8. Not done
No existing document was edited. The mass-radius figure and the string tension are loosely pinned and should be replaced with primary-literature values with uncertainties before anything is concluded.
