# Start here

*State as of 17 December 2026. Independent work, not peer reviewed.*

## The idea

Draw a Reuleaux (constant-width) triangle and keep the three circles that made it, instead of rubbing them out. This work follows where that one choice leads.

Everything is kept in two separate piles:

- **Geometry:** what follows from the circles.
- **Physical reading:** a speculative interpretation. None of it is established.

## What the geometry gives

- A fork at each corner with opening angle θ(d) = 2π/3 − 2·arcsin(d/2s).
- Lifted to spheres: a regular tetrahedron, with a body that bulges 0.184 s past its flat faces.
- Stacked: the Boerdijk–Coxeter helix, turning about 131.81° per step. It never closes in flat space. On the 3-sphere it closes as a ring of 30 tetrahedra.
- That ring's spine is **not** knotted, and its three strands link as a T(3,3) link. This replaces an earlier "trefoil" claim. The strand result follows from an exact check ([script](sims/hopf_check.py)) plus a standard fact about Hopf fibres. The geometry appears to be already known, and no topologist has checked this write-up.

Much of this rests on classical geometry. Details and labels for each result: [the Version 3 paper](notes/reuleaux_V3_paper.md).

## What did not hold up

The physical tests have produced nulls and misses, and they are kept:

- A proton mass radius comparison misses by about 43% for the currently declared length.
- The proton pressure chain: **nothing in it reached a target.**
- Several ratio and number matches were no better than chance.
- A 2D superfluid test (18 December 2026): the Reuleaux triangle was predicted to shed vortices at 33 to 41% lower speed than a disc, and it did not (within 3%).
- A few weak or order-of-magnitude passes exist. They are not evidence for the reading.

Every prediction and its outcome is in [preregistrations](preregistrations/). The dates in the filenames are labels, and the upload date on GitHub does not show when each was written.

## Still open

- Is θ_BC / 2π irrational? (Not proven in this work.)
- A topologist's reading of the knot and link argument.
- What "leakage" and confinement would be, as numbers.
- Which part pushes inward, so the model's pressure can change sign as measurements indicate.
- Whether the physical reading predicts anything that can be tested with more than one number.

The full list of assumptions is in the [model card](notes/model_card_2026-12-09.md) (a draft).

## Try it

[Open the front page](https://zhenzheni.github.io/On-Constant-Width-Geometry/) and press Launch. A sim running is not evidence that nature works that way. Some older pages may show earlier claims that have since been corrected.
