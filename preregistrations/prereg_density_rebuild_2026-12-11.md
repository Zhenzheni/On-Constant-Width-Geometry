# Prereg: rebuilding the sim's density field ourselves (11 Dec 2026)

Status: written before the run. Purpose: find an overlap rule on the sim's own 16 vertices that reproduces the three shells (core, mid, skin) of its embedded single-bundle mesh, so the heart-squeeze test can be rerun on a faithful definition. Lineage A only: this is geometry fitted to a mesh, not a physical reading, and nothing here is compared with any measured physical number.

## Data (measured from the sim's own mesh, full_structure_volumetric.html, bundle)
- Vertices: the 16 embedded helix vertices (rail radius 0.520, rise 0.3162, edge 1.000).
- Shells: core, mid, skin meshes (3 closed surfaces). Quantities per shell, measured in the central slab |y| < 0.4318 s (one helix pitch): maximum radius from the axis r_max, and slab volume (mesh interior inside the slab).

## Families tried (declared now)
- H (hard count): density = number of unit balls (radius 1) covering the point. Each shell is one integer threshold t in {1, ..., 8}.
- S (smooth): density = sum over vertices of w(d) = (1 - d^2/rho^2)^2 for d < rho, else 0, rho in {1.0, 1.2, 1.5}. Each shell is one continuous threshold, set so the slab volume matches the mesh; then r_max and the slab-by-slab shape are compared. This family has a free threshold per shell, so matching volume is by construction and only r_max and shape are tests.

## Acceptance (fixed before the run)
A family "reproduces the mesh" if, for all three shells, r_max is within 5% and slab volume within 15% (H), or r_max within 5% with volume matched by construction (S). I also record the per-height radius profile r_max(y) for the core and require it to track the mesh's within 10%.

## Predictions (written before the run)
- P1: no single integer threshold set of H reproduces all three shells. The skin mesh reaches about 1.35 s from the axis while the union of unit balls reaches 1.52, so "skin = at least 1 ball" cannot be right.
- P2: for at least one rho in the S family all three shells are reproduced.
- P3: whatever matches the core also reproduces its axial range within 3%.

## Rules
Misses recorded. The match is to the mesh only; it does not show that the rule is the sim's, only that it is consistent with the mesh. Any threshold rule found here would be fixed before the squeeze is rerun, and the squeeze rerun would be a new preregistration.

## Results (11 Dec 2026; scripts /home/claude/rebuild1.py to rebuild5.py) [computed]
Mesh in the central slab: core volume 0.109 s^3, r_max 0.456; mid volume 0.473, r_max 0.937; skin volume 1.194, r_max 1.337.

Check on the meshes themselves: the core mesh is closed (0 boundary edges, signed volume 0.4196). The mid mesh has 64 boundary edges and the skin mesh 166, so they are open surfaces (these are the "three openings" of the 19% void). Their enclosed volumes are not defined, so the volume part of my acceptance rule cannot be applied to mid and skin. That was a mistake in my declared criterion; recorded, not hidden.

Hard counts of unit balls, central slab (volume, r_max):
| t | slab volume | r_max |
|---|---|---|
| 1 | 5.162 | 1.518 |
| 2 | 3.221 | 1.344 |
| 3 | 1.763 | 1.056 |
| 4 | 0.982 | 0.990 |
| 5 | 0.399 | 0.506 |
| 6 | 0.131 | 0.483 |
| 7 | 0.0003 | 0.468 |

Per-height radius profile, mean absolute difference between the hard-count surface and the mesh over the slab heights:
- skin: t = 2 gives 0.012 s (about 1% of the mean radius 1.318); t = 1 gives 0.191, t = 3 gives 0.272.
- mid: t = 4 gives 0.045 s (about 5% of 0.885); t = 3 gives 0.161, t = 5 gives 0.386.
- core: t = 6 gives 0.034 s (about 8% of 0.404); t = 5 gives 0.094, t = 7 gives 0.366.

So the single-chain shells match thresholds 2, 4, 6 of the unit-ball count.

S family (volume matched; r_max reached): rho 1.0: core 0.322, mid 0.512, skin 0.764; rho 1.2: 0.215, 0.447, 0.712; rho 1.5: 0.204, 0.433, 0.671, against the mesh's 0.456, 0.937, 1.337. Far off.

Predictions:
- P1: HOLD as written (under the declared acceptance rule no integer set passes: core r_max +5.9% and volume +20%, mid r_max +5.6%, both just outside), but this is a near miss: the profiles match within 1%, 5% and 8%. My stated reason was right: skin = at least 1 ball is wrong (14% too large); at least 2 fits.
- P2: MISS. The smooth family misses r_max by a factor of 1.4 to 2.2.
- P3: HOLD. Hard count 6 gives an axial range of -1.76 to 1.76 (length 3.52) against the mesh's -1.69 to 1.75 (3.44): +2.3%.

Unplanned check on the seven-chain "packed" meshes (exploration, not preregistered): counting unit balls over the 7 x 16 vertices at the embedded centres, the packed skin mesh (r_max 2.36 from the centre, x range -2.2 to 2.2) matches threshold 2 exactly (2.36, -2.25 to 2.25); the mid mesh (1.914, -1.8 to 1.85) is near threshold 4 (2.013, -1.85 to 1.9, +5%); but the packed core mesh (1.471, -1.45 to 1.45) matches threshold 8 (1.498, -1.45 to 1.45), not 6 (1.785). The maximum count in the packed slab is 19 and in the single chain 7.

## Reading [labelled]
- [computed] The sim's skin is a count of at least 2, its mid shell at least 4, in both the single chain and the seven-chain assembly. The core is at least 6 in the single chain but at least 8 in the assembly, so the core is not a single absolute count and not a fixed fraction of the maximum (6 of 7 against 8 of 19). The exact core rule remains unsolved.
- [computed] Thresholds 2, 4, 6 are all even; whether "bodies" are counted in pairs is unknown. The sim's text says skin 1x, core 4 or more, deepest 5 to 6; these do not match the counts above directly.
- [assumed] A match to a shell surface shows consistency with the mesh, not that the rule is the sim's.
- Consequence for the squeeze test: Variant A (absolute count 6) is supported by the single chain at rest, but the single chain at one rise cannot show how the core threshold scales with the rise, and the assembly shows it does not stay at 6 when counts change. The squeeze result on the heart is therefore still not pinned. No new squeeze run was made.
