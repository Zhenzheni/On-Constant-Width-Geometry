# Prereg: how does the heart change when the pod is squeezed? (9 Dec 2026)

Status: preregistration written BEFORE any computation; validation result added after. New document; nothing existing changed. Labels: stated, assumed, derived, computed, open. Uses model card rows: heart (core, 9 Dec), mass extent = lobe-tip radius (9 Dec), mechanism = squeeze and twist (3 Dec).

## Definitions (fixed now)
- Heart [from the volumetric sim's own text; my reconstruction, validated below]: the set of points covered by at least 4 of the unit balls (radius s = 1) centred on the BC helix vertices. Overlap depth at the deepest is 5 to 6.
- Helix with twist theta per step, edge length 1, rail radius R = 3 sqrt3/10 = 0.5196: vertex n at (R cos(n theta), n rise, R sin(n theta)), rise(theta) = sqrt(1 - (2 R sin(theta/2))^2) [derived, 3 Dec doc]. theta = 131.81 degrees gives rise 0.3162.
- Squeeze = change of twist theta (the wring coupling Chris chose 3 Dec, "lost rise"). Mapping to the pod base side L [assumed rule from 3 Dec]: fixed points L = 1 at 131.81 degrees, L = sqrt2 at 139.4 degrees, L = sqrt3 at 148.4 degrees, L = 0 at 125.0 degrees.
- Lobe-tip radius r_tip = largest distance from the axis of any heart point in the central slab (|y| < 0.6) of a 30-vertex helix (avoids the cut ends). Heart volume per step = heart volume in the slab / (slab length / rise).

## Validation (must pass or I stop)
V1: at theta = 131.81 degrees with the 16-vertex helix, the reconstructed heart has largest radius 0.512 +- 0.03 and total volume 0.42 +- 15% (embedded mesh values, measured 9 Dec). If not, my definition of the heart is wrong and nothing below is reported.

## Predictions (declared)
- P1: r_tip rises monotonically with theta between 125 and 148 degrees (smaller rise gives more overlap, so more points reach 4).
- P2: r_tip at theta = 139.4 degrees (L = sqrt2) exceeds r_tip at 131.81 degrees (L = 1) by more than 10%.
- P3: heart volume per step rises monotonically with theta over the same range.
- P4 (note, from my earlier message): I had said the core might shrink toward L = sqrt3 and swell at sqrt2. On reflection the overlap argument predicts monotonic swelling instead; P1 to P3 replace that remark.

## What this can and cannot give
It gives r_tip(theta) and the volume per step with the L labels, a second number under the same scale s. It does not say which pod state is any particle. No comparison to any measured number is made here; any such comparison needs its own prediction first and is counted.

## Count
No external comparisons. Internal tests only.

## Not claimed
Nothing about the proton. The L mapping is an assumed rule; the heart definition is my reconstruction (validated against the embedded mesh).

## Result of validation (9 Dec 2026, scripts heart.py and heart2.py) [computed]
V1 FAILED, so P1 to P3 were not run.
- As declared (16 unit balls on the helix vertices, at least 4 overlapping): volume 4.53 and largest radius 0.995, against the mesh's 0.42 and 0.512. Far off; the declared definition is wrong.
- Nearest alternative tried after the failure (not declared in advance; recorded as exploration): the 15 consecutive Reuleaux tetrahedra of the chain (each the intersection of the four unit balls at its vertices), counting how many cover a point. The most any point reaches is 4, so the sim's "5 to 6 deep" cannot come from this. With threshold at least 3: largest radius 0.514 (mesh 0.512) and axial range -1.75 to 1.77 (mesh -1.71 to 1.78), but volume 0.506 (mesh 0.42, +20%, outside the 15% limit) and per-slice radii 0 to 12% larger than the mesh (e.g. at y = -1.41: 0.505 against 0.444).
- Reading: the sim's body is not either of these. The generating script for the embedded density field is not among the files available. The heart as a measured mesh stands (card Section 1); its dependence on the squeeze cannot be computed faithfully until the actual definition of its "bodies" is known.

## Amendment, 11 Dec 2026 (written before the squeeze run)
What I found: the sim's own alternate view draws its "bodies" as translucent unit spheres at the embedded vertex list (16 vertices, rail radius 0.520, rise 0.3162, edge 1.000). So the 9 Dec definition used the right balls and the right helix; the count threshold was wrong. Hard counts on the sim's own vertices [computed]: at least 4: volume 3.94, radius 0.85; at least 5: volume 1.75; at least 6: volume 0.506, largest radius 0.516, axial range -1.76 to 1.76, maximum count 7. The sim's text says "4 or more overlap" and "5 to 6 deep"; no hard count reproduces both, so its density field is probably smoothed or weighted. The generating script is still unknown.
- V1 in its original form stays FAILED (volume +20% against +-15%).
- Exploration definition, declared now, labelled post hoc: heart = points covered by at least 6 balls. Check V1': radius 0.512 +- 0.03 (0.516 passes), axial range matches, volume 0.42 +20%. A volume tolerance of 25% is set after seeing 0.506, so V1' is a post hoc pass; everything below is exploration on an approximate heart.
- Variant A: absolute threshold of 6 balls at every twist. Caveat declared now: the rise shrinks as theta grows (about 0.387 at 125, 0.3162 at 131.81, 0.227 at 139.4, 0.04 at 148.4 degrees), so more balls reach every point as theta grows and swelling is built into the definition. P1 to P3 would then be close to guaranteed.
- Variant B: threshold scaled with the rise, count >= 6 x (0.3162 / rise), rounded up, i.e. the same ball density per unit axis length as at rest. Predictions for B (written now): P1B r_tip changes by less than 10% between 125 and 139.4 degrees; P3B volume per step changes by less than 25% over the same range. These are guesses; no estimate has been made.
- Protocol: theta in {125, 128, 131.81, 135, 139.4, 144, 148.4}; vertices N = max(30, ceil(4/rise) + 1); slab |y| < 0.6; grid 0.02; quantities r_tip and heart volume per step. Mapping to L as above (assumed).
- Counting: no external comparisons.

## Results of the squeeze run (11 Dec 2026, script /home/claude/squeeze.py) [computed, exploration]
Correction: the rise at 148.4 degrees is 0.0082, not the 0.04 written in the amendment (that was my mental estimate).

Variant A (threshold 6 at every twist):
| theta | rise | r_tip (s) | volume per step (s^3) |
|---|---|---|---|
| 125.00 | 0.3876 | 0 (no point reaches 6) | 0 |
| 128.00 | 0.3571 | 0.354 | 0.0030 |
| 131.81 (L = 1) | 0.3162 | 0.509 | 0.0453 |
| 135.00 | 0.2796 | 0.569 | 0.1009 |
| 139.40 (L = sqrt2) | 0.2236 | 0.683 | 0.1791 |
| 144.00 | 0.1521 | 0.965 | 0.2664 |
| 148.40 (L = sqrt3) | 0.0082 | 1.496 | 0.0514 |

Variant B (threshold scaled with the rise; integer thresholds 5, 6, 6, 7, 9, 13, 231):
| theta | r_tip (s) | volume per step (s^3) |
|---|---|---|
| 125.00 | 0.497 | 0.0420 |
| 128.00 | 0.354 | 0.0030 |
| 131.81 | 0.509 | 0.0453 |
| 135.00 | 0.512 | 0.0214 |
| 139.40 | 0.322 | 0.0032 |
| 144.00 | 0 | 0 |
| 148.40 | 0 | 0 |

Checks of the predictions:
- P1 (A): r_tip rises monotonically from 125 to 148 degrees: HOLD, but only because the heart is empty at 125 degrees (counted as 0) and swelling is built into a fixed count threshold.
- P2 (A): r_tip at 139.4 degrees is 0.683 against 0.509 at 131.81, +34%: HOLD (threshold 10%).
- P3 (A): volume per step rises monotonically: MISS. It rises to 0.266 at 144 degrees and falls to 0.051 at 148.4 degrees, where the rise is 0.0082 and the chain is nearly flat.
- P1B: r_tip changes by less than 10% between 125 and 139.4 degrees: MISS (0.497 to 0.322, -35%).
- P3B: volume per step changes by less than 25% over 125 to 139.4 degrees: MISS (0.0420 to 0.0032).

## Reading [labelled]
- [computed] The heart's response to the squeeze is set by the overlap rule, not by anything geometric that survives both variants. A fixed count of 6 swells it (r_tip from 0.51 to 0.68 s at L = sqrt2); a count scaled to the ball density collapses it and is also jumpy because thresholds are rounded to integers (6, 6, 7, 9, 13...).
- [computed] At rest the heart is thin: with threshold 6, a twist of 128 degrees already leaves only a sliver (r_tip 0.354, 0.003 s^3 per step) and 125 degrees leaves nothing. So the sim's heart sits close to the edge of existing, and the result depends heavily on the exact count it uses.
- [assumed] The L mapping, the unit-ball bodies, the threshold of 6 and V1' (a post hoc pass on volume) are all assumptions. The sim's density field is probably smoothed or weighted, and its generating script is still not available.
- Nothing here supports a statement about the proton or the squeezed state's mass radius. No comparison to data was made and the count is unchanged.
