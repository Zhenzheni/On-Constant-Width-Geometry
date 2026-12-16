# Prereg: how often does our geometry give 4:3, 3:2, 2:1 by itself? (8 Dec 2026)

Status: preregistration written BEFORE any computation; results section added after. Lineage: B (physical reading), Claude for Chris.
Purpose: John Sefton's bar/rose pattern is 3:4:2 (bar 4 : disc 3, bar flips end over end 3 per 4 sweeps, 720 degree precession = 2 turns). Before testing it against anything, find how often small-integer ratios appear in our own geometry by chance.

## Targets (declared)
Ratios 4/3, 3/2, 2 and their inverses 3/4, 2/3, 1/2. A ratio MATCHES if it is within 1 percent of any target (relative difference).

## Catalogue (fixed now; no additions after seeing results)
- L1 lengths with s = 1 (13 values): 0.154, 0.204, 0.388, 0.46, 0.577, 0.612, 1.0, 1.37, 1.61 (the nine 29 Oct geometry lengths); 0.8165 (apex height; added after the fact, flagged); 0.3162 (BC rise 1/sqrt10); 0.5196 (BC radius 3 sqrt3/10); 1.4142 (sqrt2, pod pressure optimum). All 78 pairwise ratios.
- L2 angles in degrees (6 values): 60, 70.529 (tetrahedron dihedral), 90, 109.471, 120, 131.810 (BC screw). All 15 pairwise ratios.
- Total comparisons: 93.

## Null (declared)
Draw 13 values log-uniform in [0.15, 1.65] and 6 values uniform in [60, 132], 20,000 trials, count matches the same way. This gives the expected number of matches by chance and its spread.

## Triple test (declared)
Does any ordered triple (x, y, z) inside L1, or inside L2, have y/x within 1 percent of 4/3 and z/x within 1 percent of 2/3 (that is x:y:z = 3:4:2)? Count them, and run the same null.

## Predictions (declared)
- P1: the observed number of pair matches lies inside the null's central 95 percent range. A count in range is not evidence for 4:3.
- P2: at least one triple matches 3:4:2 (the null makes it likely), and none has a physical reading.
- Any match is reported with what the two quantities are. A match needs a stated physical reading before it counts for anything.

## Not claimed
Nothing about galaxies, nuclei, or John's model. This only sets the chance level.

## Results (8 Dec 2026, script ratio.py, seed 1, 20,000 null trials)
- L1 pair matches: 5 of 78. 0.154/0.204 = 1.3247; 0.577/0.388 = 1.4871; 0.5196/0.388 = 1.3392; 0.612/0.46 = 1.3304; 0.8165/0.612 = 1.3342.
- L2 pair matches: 3 of 15. 60/90 = 1.5; 60/120 = 2.0; 120/90 = 1.3333.
- Total: 8 of 93. Null mean 4.06, central 95 percent range 1 to 8, P(null >= 8) = 0.053.
- Triples x:y:z = 3:4:2: L1 none; L2 one, (90, 120, 60). Null triple mean 0.095, P(>= 1) = 0.082.

Scoring: P1 met, but only just (8 sits on the upper edge of the null range, about double the expected 4). P2 met, trivially: the one triple is the standard 60, 90, 120 degree angles.

Reading: no excess over chance is established. None of the five length matches has a physical reading (they pair unrelated lengths; 0.8165 was a post hoc addition). The angle matches are just 60, 90, 120. Chance level: about 4 matches per 93 ratios, so finding 4:3, 3:2 or 2:1 somewhere in the geometry is not informative. Nothing about John's claim follows. Not tested: any ratio with a stated physical meaning.
