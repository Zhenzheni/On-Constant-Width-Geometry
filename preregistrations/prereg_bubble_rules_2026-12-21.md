# Pre-registration: internal consistency of the bubble rules in the Sphere Lab (written before the judged runs)
21 Dec 2026. New document; nothing existing changed. Labels: derived, computed, assumed, null, open. Follows notes/bubble_mode_rules_2026-12-20.md.

## What this is, and is not
The rules were declared by the author (rebound, coalescence, rupture; rupture on compressive strain; every contact compresses; every part influences the others). The lab's version is a toy model: strain eps = 1 - d/(ri + rj) from current radii, damped fixed-point iteration (6 rounds), loading = stiffness x (eps - rest strain), rest strain 0.5 for pairs of balls in one parent at squeeze 1 and 0 otherwise. These tests check that the toy model behaves as the declared rules say. They are **not** tests of nature, and a pass says nothing about physical bubbles or a substrate.

## Runs [computed when done]
Script sims/bubble_checks.py will port computeBubble to Python line for line and use the lab's defaults (coalescence threshold 0.6, rupture threshold 0.8, stiffness 0.15), six parents (nine balls), squeeze q from 1.9 down to 0.3 in steps of 0.05. Fifth spheres solved as in the lab (subgradient, tolerance 1e-3).

## Predictions [assumed: the toy model follows the declared rules]
- B1 (rigid control, judged first): with stiffness 0, every fifth sphere is 0.3876 within 0.002, at every squeeze where no ball ruptures.
- B2 (monotone loading): as q decreases, the number of ruptured balls never decreases between consecutive steps.
- B3 (rupture removes fifth spheres): every fifth sphere whose four balls include a ruptured ball is reported lost, and no fifth sphere with four intact balls is reported lost unless its radius is below 0.01.
- B4 (mutual influence): changing one interior ball's centre by 0.05 (all else fixed, defaults, q = 1) changes the fitted radius of at least one ball outside that ball's own parents (index distance 4 or more) by more than 1e-4. This is the declared "every part influences the others".
- B5 (end effect): at q = 1 and defaults, the two end parents' fifth spheres differ from the interior ones by more than 0.002 (ends have fewer contacts).
- B6 (order independence): the result is unchanged (radii within 1e-6) when balls are numbered in reverse order.

## Not tested
Any comparison with real bubble-raft or froth data; the choice of thresholds, stiffness and rest strain (all adjustable placeholders); whether rupture should depend on rate, not only strain; the lab's rendering.

## Comparison count
6 judged: B1 to B6. Thresholds fixed. A miss is a null about this toy model, not retuned; any change after results is a post-hoc amendment.
