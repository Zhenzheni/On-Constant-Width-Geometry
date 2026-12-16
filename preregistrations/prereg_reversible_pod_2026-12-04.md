# Deterministic, time-reversible pod: does reversing S alone bring the stars back?
4 Dec 2026. New document; nothing existing changed. Follows claude/note_glen_escape_comparison_2026-12-04.md. Code: claude/reversible_pod_model.js (the model) and claude/reversible_pod_run.js (prints the table below; run with node). No random numbers anywhere, so every run gives the same numbers. Labels: derived, computed, assumed, analogical, open.

## What the model is
- Same geometry as the lab: triangle side L = 1.2, edge bar AB, twist 136 degrees per bar step, 4 s per step, 40 steps, 300 stars, apex D at height h. Stars slide along the bar (u from -1 to 1, bouncing at the ends) with fixed speeds 0.3 to 1.2; no friction, no noise.
- Escape rule (replaces the lab's random choice): at each bar step, a star outside the rotated triangle and moving faster than 1.0 leaves S and enters E. Its E velocity is c0 times the unit vector towards D, plus a part along the bar proportional to its old velocity, so E carries what S lost [assumed encoding]. In E it flies straight on past D and never comes back by itself.
- Optional coupling g: each E star pushes S stars along the bar (softened inverse square). One-way (E acts on S, S does not recoil on E) [assumed simplification].
- The bar ends are handled by unfolding the coordinate, so the integrator never reflects. Velocity Verlet then reverses exactly except for rounding.
- Two reversals, both started at the end of step 40:
  - S-only: flip the velocities of the stars in S, unwind the twist, leave E alone (it keeps flying). The pod rules still apply, so stars can escape again.
  - Full: the exact inverse of every move, E included. Escaped stars fly back, are re-admitted at their step, their S state is read off their E velocity.

## Predictions, declared before running
1. g = 0, S-only: every star that never escaped is restored (to 1e-3); the escaped ones are not; no new escapes.
2. g = 0, full: all 300 restored.
3. g > 0, S-only: fewer survivors restored as g grows; under 50% at g = 0.1.
4. g > 0, full: at least 99% restored (1e-3).
5. Control with escape switched off, g = 0.1: S-only restores all 300.

## Results [computed]
| g | out after forward | S-only: survivors back (1e-3) | median shift of survivors (u units, range 2) | new escapes in reversal | full: restored (1e-9) | full: restored (1e-3) |
|---|---|---|---|---|---|---|
| 0 | 67 | 233 / 233 | 0 | 0 | 300 / 300 | 300 / 300 |
| 0.002 | 82 | 0 / 218 | 0.45 | 0 | 300 / 300 | 300 / 300 |
| 0.02 | 213 | 0 / 87 | 0.61 | 0 | 187 / 300 | 300 / 300 |
| 0.1 | 295 | 0 / 5 | 0.58 | 0 | 175 / 300 | 290 / 300 |

- 1 PASS. 2 PASS. 5 PASS (300 of 300). 3 PASS (0 of 5 at g = 0.1), and it is sharper than predicted: the weakest coupling tried, g = 0.002, already leaves none of 218 survivors in place.
- 4 FAIL at g = 0.1 (290 of 300, 96.7%); PASS at 0.002 and 0.02.
- Escaped stars are not restored by S-only reversal in any row, and the escaped stars' states are unchanged by it (by construction of the model: E is not touched).
- No new escapes in reversal in any row: the model retraces its own history, unlike the noisy lab where reversal kept producing escapes.
- The full-reversal residue at g = 0.02 and 0.1 is rounding amplified by close encounters, not a time-step error (halving dt from 0.02 to 0.005 did not reduce it); not investigated further [open].

## Reading
- With no coupling, S-only reversal restores exactly what is still in S and nothing in E. Escape is then a clean loss of 67 of 300 stars, and a reversal that includes E recovers everything. This matches the preprint's statement (a reversal confined to S cannot erase what is in E; a larger operation is not ruled out) [computed, analogical].
- With even a tiny coupling from E back onto S, S-only reversal fails for the survivors too: the escaped stars keep acting on S and have moved on, so S does not retrace. The loss is then larger than the stars that left. This goes past what the preprint states [computed; the model's one-way coupling is assumed].
- Everything is by construction of the rules above: the escape rule, the velocity encoding and the coupling are mine. The result shows what such rules imply; it does not show that any physical escape works this way.

## Open
- Whether Glen's model has any coupling from E back to S.
- A second escape rule (for example by distance, not speed) to check the table does not depend on this one.
- A page showing S, E and the two reversals side by side.
