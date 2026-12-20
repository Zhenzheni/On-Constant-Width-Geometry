# Bubble mode in the Sphere Lab (20 December 2026)

Toy model, built at Chris's request after he said that rebound/coalescence behaviour follows simple bubble-raft and bubble-packing rules and that a rupture outcome is also needed. Every threshold and law below is an assumption of the toy, not derived and not tested. Page: `sims/sphere_lab.html`, panel "Bubble rules".

Chris's declarations: parent, ball and fifth sphere are all bubbles, nested; load on a parent from other parents is passed to each of its balls and changes the fifth sphere inside. Not declared by him: what triggers rupture (assumed here: compressive strain above a threshold).

Rules used:
- Two balls with centres d apart are in contact with compressive strain eps = 1 - d/2 (zero for d >= 2).
- eps below the coalescence threshold (default 0.6): film intact, **rebound** (non-coalescing contact). The sheet between the balls is drawn.
- eps from the coalescence threshold up to the rupture threshold (default 0.8): the film ruptures and the two bubbles merge (**coalescence**). The sheet between them is no longer drawn.
- eps at or above the rupture threshold: the ball with the larger total strain bursts (**rupture**) and is removed. One pass only; strains are not recomputed afterwards.
- Compression: an intact film between balls of different parents (index gap of 4 or more) reduces both radii, r = 1 - stiffness x sum(eps) (default stiffness 0.15). Films inside one parent do not compress.
- Each parent's fifth sphere is the largest ball inside the intersection of its four (now unequal) balls, solved numerically (subgradient, about 1e-3 accurate). It is lost if a ball ruptured or no overlap remains.
- Load is the squeeze slider q (centre spacing against ball radius), range 0.3 to 1.9.

Checks run (six parents, BC helix, headless browser):
- Stiffness 0 and coalescence 1: all six fifth spheres 0.3876 s, equal to the closed form.
- Defaults at q = 1: inter-parent films 12 (all rebound), no coalescence; balls shrink to about 0.947 and the fifth spheres to 0.334 to 0.344 s.
- q = 0.8: 14 pairs coalesce (all inside parents); fifth spheres 0.383 to 0.400 s, larger at the middle of the chain.
- q = 0.4: seven balls ruptured and all six fifth spheres are lost.

Open: what triggers rupture; whether compression should also come from coalesced pairs; whether a time-ordered process (one event at a time, with recomputation) changes the outcome; any comparison with real bubble-raft data.

## Lab controls added later the same day
Wire tab (each ball surface drawn as a mesh in its layer colour); creases (bright lines where two ball surfaces cross, in every mode); a separate depth-glow switch (the glow used to stay on when every layer was ticked off); a Motion panel (breathe: the squeeze q oscillates; jiggle: smooth small movements of each centre), which recomputes the fifth spheres live and, with bubble mode on, applies the rebound, coalescence and rupture rules every frame; a ball inspector (click a ball: its parents, radius, total strain and each contact's state; remove or restore a ball, which recomputes everything without it). Motion pauses the sphere list and the order table. Nothing here is derived; these are exploration tools.

## Chris's confirmation, 20 December (later)
Confirmed: (1) compression comes from every contact, coalesced or intact, inside a parent or between parents; (2) rupture triggers on compressive strain; (3) every part influences the others. Lab change: strain is now eps = 1 - d/(ri+rj) using the current radii, and radii and strains are iterated six times to a fixed point (damped). A contact loads both balls by stiffness x (eps minus rest strain), the rest strain being 0.5 for pairs in the same parent at squeeze 1 and 0 for pairs in different parents. Checks: stiffness 0 gives all six fifth spheres 0.3876; defaults at squeeze 1 give radii about 0.957 and fifth spheres 0.345 to 0.346; squeeze 0.8 gives fifth spheres 0.390 to 0.392 with no coalescence (the shrinking radii relieve the strain, a negative feedback not present in the earlier one-pass version); squeeze 0.4 ruptures 7 balls and loses all fifth spheres. Toy model, not derived.
