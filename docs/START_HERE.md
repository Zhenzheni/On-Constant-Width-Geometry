# Start here

*State as of 20 December 2026. Independent work, not peer reviewed.*

## The idea

Draw a Reuleaux (constant-width) triangle and keep the three circles that made it, instead of rubbing them out. This project follows where that one choice leads, and checks each step as it goes.

Two things are kept apart so each can be judged by itself:

- **Geometry:** what follows from the circles. Exact, and checkable by anyone.
- **Physical reading:** an interpretation being explored. Each piece gets a stated test, and the results are published either way.

## What the geometry gives

- **A fork at each corner,** with opening angle θ(d) = 2π/3 − 2·arcsin(d/2s). For a Reuleaux polygon with n sides the law is θₙ(d) = (π − π/n) − 2·arcsin(d/2s), confirmed to rounding error.
- **A tetrahedron when lifted to spheres:** four unit balls on a regular tetrahedron, with a body that bulges 0.184 s past its flat faces.
- **Layers in a single unit.** Membrane = outer edge of the union of the four balls. Skin = the buried parts of each ball's surface. Heart = the overlap of all four.
- **A fifth sphere inside the heart,** of radius (1 − √6/4) s = 0.3876 s, touching all four balls from inside. Further spheres fit inside the overlaps of chains of balls; the [Sphere Lab](../sims/sphere_lab.html) finds and shows them.
- **Soap-bubble angles.** Two balls one radius apart meet at exactly 120°, and the four borders meet at 109.47°, as in a froth.
- **A helix when stacked:** the Boerdijk–Coxeter helix, turning about 131.81° per step. Its radius, 0.5196 s, is the declared heart edge. It never closes in flat space, and on the 3-sphere it closes as a ring of 30 tetrahedra.
- **A clear knot answer for that ring.** Its spine is unknotted and its three strands form a T(3,3) link, confirmed by exact computation ([script](../sims/hopf_check.py)) together with a standard fact about Hopf fibres. This replaces an earlier "trefoil" reading.

Much of this sits on classical geometry, and that is a strength: the pieces can be checked against known results. Details and labels for each result are in [the Version 3 paper](../notes/reuleaux_V3_paper.md).

## What the tests have shown so far

Every prediction was written down before it was run, and every outcome is kept. That record is the useful part of this work, whichever way the results fall.

- **Supported or confirmed:** the geometry above; the corner-flow and edge-flow exponents; the orientation effects in the superfluid sims; the fifth-sphere and soap-angle results.
- **Not supported by the tests as defined:** the proton mass-radius comparison (about 42% off at the declared heart edge of 0.5196 s), the proton pressure chain, the ratio and number matches (no better than chance), and the 2D superfluid obstacle prediction (the Reuleaux triangle shed vortices at about the same speed as a disc). These tell us where the current definitions do not yet reach the physics. They do not close the question.
- **Leads kept for later:** a few weak or post hoc passes. They are not evidence yet, and they are marked as such.

All predictions and outcomes are in [preregistrations](../preregistrations/). The dates in the filenames are labels, and the upload date on GitHub does not show when each was written.

## Where it goes next

- A fifth-sphere chain along the helix: do neighbouring fifth spheres overlap, and is there an empty tube on the axis?
- Which bubble-raft contact rule governs neighbouring parents (rebound, coalescence or rupture), and how the layers carry along the helix.
- A topologist's reading of the knot and link argument.
- Numbers for "leakage" and confinement, and which part pushes inward.
- A physical prediction that can be tested with more than one number.

The assumptions behind the physical reading are listed in the [model card](../notes/model_card_2026-12-09.md) (a draft).

## Try it

[Open the front page](https://zhenzheni.github.io/On-Constant-Width-Geometry/) and press Launch. Good places to begin:

- **Sphere Lab:** build a chain, light it up, and trace rays through it.
- **The Whole Structure, Volumetric:** the helix as an overlap-density field.
- **Construction figures:** the Reuleaux triangle, the three circles and the lift, step by step in [figures](../figures/INDEX.md).

A sim running shows what the geometry does, not how nature behaves. Some older pages may show earlier claims that have since been corrected.
