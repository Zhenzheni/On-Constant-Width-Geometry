# Pre-registration: the gluon-field extent as the skin edge (declared 26 Dec 2026, before independent values are fetched)
New document; nothing existing changed. Follows preregistrations/prereg_prize_fight_known_values_2026-12-21.md (F1 miss) and notes of 21 Dec. Labels: declared, derived, computed, cited, assumed, null.

## Declaration (author, 26 Dec 2026)
- The heart is the map: the discrete portion, which sets the scale; the skin is the topology of it and carries the extent of the gluon field; the membrane is, potentially, the electromagnetic field.
- The gluon field's extent is the skin edge, fixed by the heart: heart edge 0.5196 s plus the bulge 0.1835 s = 0.703 s = 0.5915 fm at s = 0.8414 fm [derived from the declared geometry].
- Default reading when a radius of the gluon distribution is quoted: the extent is read as the skin edge; the sheets-or-shell question was left to me by the author's silence, so the sheets reading is used (skin = surfaces).

## Model values, computed before looking at independent data
- Declared extent (skin edge, helix context): 0.5915 fm.
- Single-body readings, for the record (sims/skin_radius_check.py): area-weighted root-mean-square radius of the skin sheets from the centroid 0.867 s = 0.729 fm (sheets run from 0.388 s to 1.220 s from the centroid); the depth-2-to-3 shell gives 0.820 s = 0.690 fm. Both are further from published gluonic radii (about 0.4 to 0.6 fm) than the declared skin edge is; they are listed so the choice of the edge cannot later be said to have been made after the comparison.

## Judged data
Independent published gluonic or gravitational radii of the proton NOT used on 21 Dec (not the GlueX J/psi values 0.464, 0.521, 0.619 fm nor Kharzeev's 0.55 fm): in the first place lattice-QCD gluon gravitational form-factor radii, and any other source found. Each quoted with its definition (root-mean-square radius of a gluon energy or mass distribution, or another definition).
Judged number: the mid-range of the independent values found. Tolerance 15% (window 0.503 to 0.680 fm around 0.5915 fm). If only a single value is found it is judged alone.

## Predictions
- G1: the independent values' mid-range lies within 15% of 0.5915 fm.
- Reading rule: a root-mean-square radius is not an edge. The preregistration records that the comparison is of an edge with an rms radius; if the pass or miss would reverse when the model's rms radius is used instead, that is reported but does not change the score.

## Comparison count
1 judged (G1), plus the readings above reported unscored. A miss is a null for the reading "extent = skin edge", not retuned.

## Results (26 Dec 2026)
Values found (3D gluon mass radius, rms of the gluon energy density unless noted; none used on 21 Dec). Hackett-Pefkou-Shanahan (PRL 132, 251904) gives its radii only in figures, so lattice values are taken as quoted by later papers:
- Lattice QCD, as tabulated in arXiv 2503.12574: 0.81 +- 0.07 fm and 0.74 +- 0.02 fm [cited]
- Light-front model (arXiv 2506.07554): 0.82(5) fm [cited]
- Holographic tensor radius (arXiv 2103.03186): 0.57 to 0.62 fm, taken as 0.595 [cited]
- Improved holographic QCD (arXiv 2601.14939): 0.65 fm [cited]
- QCD sum rule (arXiv 2608.23788): 0.934 +- 0.094 fm [cited]
Set aside as a different definition: 0.65 fm transverse (2D) radius of the light-front spectator model.

Judged number: mid-range of 0.595 to 0.934 = 0.765 fm (median 0.775, mean 0.758; all give the same verdict). Declared edge 0.5915 fm is 21% below 0.765 fm; window 0.503 to 0.680 fm.
**G1: not supported by this definition/test (miss).** Only the two holographic values (0.595, 0.65) fall in the window; every lattice value lies above it.

Reading rule: the model's single-body rms readings, 0.729 fm (sheets) and 0.690 fm (shell), lie much closer to the lattice values (0.74 to 0.82 fm), about 5% from the lowest. Since an edge is not an rms radius, this is reported, not scored; the score stays a miss. Whether the rms reading was the proper one to compare is a definition choice that was fixed before looking and is not changed now. Comparison count: 1 judged (G1, miss).
