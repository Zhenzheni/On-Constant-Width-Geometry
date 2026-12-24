# Bubble dynamics, step 1: does the contact rule behave like a known foam? (25 Dec 2026)

Chris chose the bubble rules as the dynamical rule to build on. Before putting dynamics on the pod chain, a check that the overlap rule, used as a plain soft-bubble interaction, reproduces known behaviour of compressed bubble assemblies.

Setup (sims/bubble_jamming_check.py): 256 equal spheres in a periodic box, repulsion energy 1/2 x (1 - d/(ri + rj))^2 per overlapping pair, the same strain measure as the Sphere Lab, relaxed by energy minimisation at each step of a slow compression [computed].

Result: no overlap energy below packing fraction about 0.63, then energy and contacts appear together at 0.635; the average contact number per sphere is 6.3 just above that point and then rises (7.0 at 0.65, 8.0 at 0.695), as expected for soft spheres; energy per sphere grows roughly as the square of the excess packing fraction. The accepted values for equal spheres are a random close packing near 0.64 and an average of 6 contacts at the jamming point; 256 spheres and one random start are a small test, so the agreement is at the level of 1 to 2 percent in the jamming density and not more precise.

What it shows: the strain measure behaves as the standard soft-bubble (Durian-type) interaction should. What it does not show: anything about the geometry or the pod chain; the rule is a standard one by construction. It is a sanity check on the engine, so later results on the chain are about the chain.

Next (not done): write the dynamics for the chain (state: ball centres and radii; force from the strain; what drives the squeeze; dissipation) and see whether the layers and the fifth sphere survive relaxation. Needs two declarations from the author: what pushes on the chain (other pods as a bath, or a uniform squeeze), and whether motion is overdamped (relaxation) or inertial.
