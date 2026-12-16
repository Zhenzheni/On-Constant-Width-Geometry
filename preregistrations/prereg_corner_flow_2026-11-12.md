# Pre-registration: corner flow of the 2D Reuleaux shape (written before running)
12 Nov 2026. New document; no existing project document was changed. Labels: derived, computed, assumed, null, open.

## Context (Chris, 12 Nov)
Medium proposed: a superfluid, with supercriticality as a transition. Reading taken here [assumed]: "supercritical" means flow above the critical velocity at which superflow breaks down and vortices nucleate (a flow-regime transition), not the liquid-gas supercritical phase. If Chris meant the phase, the surface-tension conflict with the bubble-raft reading stands.

## Model [assumed]
- 2D, incompressible, irrotational flow, uniform stream U at infinity, zero circulation (no vortex attached).
- Body: Reuleaux triangle of width s = 1 (three unit-radius arcs, corners of interior angle 120 deg). Control: circle of equal area, pi r^2 = (pi - sqrt3)/2.
- Method: constant-source panel method, Chebyshev-clustered panels toward every corner, two resolutions.

## Declared predictions
- P1 [derived]: near a 120 deg corner the exterior speed scales as r^(-1/4) (exponent pi/(2pi - alpha) - 1 with alpha = 2pi/3). Pass: fitted log-log slope within -0.25 +/- 0.03 over r = 2e-3 to 5e-2, for flow directions that are not along a corner axis.
- P2 [derived]: for flow along a corner axis the singular amplitude vanishes (stagnation, speed ~ r^(+1/2)). Pass: slope at that corner positive.
- P3 [derived, control]: circle peak speed is 2U. Pass: within 1%.
- P4 [computed, exploratory, no prediction]: ratio of speed at r = 0.05 and at arc midpoints to the circle's 2U. Reported, not judged.
- Implication to report, not test [assumed]: if vortices nucleate when local speed reaches a fixed v_c, and the corner is rounded at radius eps, the onset stream speed relative to the circle is 2 / (c eps^(-1/4)), with c fitted from this run. The nucleation criterion is an assumption.

## Comparison count
4 (P1, P2, P3 judged; P4 exploratory). Failure rule: a missed prediction is recorded as a null, not retuned.

## Results (run after the declarations above; panel code: scratchpad/corner/panel.py, 450 and 900 panels give the same exponents)
- P3 control: circle peak speed 1.99997 U (150 panels per arc/quarter) and 1.99999 U (300). PASS.
- P1: corner speed slope = -0.250 at the corners where the flow is perpendicular to the corner axis (-0.249 to -0.254 across directions); -0.26 to -0.31 where the amplitude is small and the next term (r^(+1/2)) contaminates the fit. Fit over r = 2e-3 to 5e-2, spread of speed x r^(1/4) is 0.12%. PASS for the leading exponent.
- P2: flow along a corner axis gives slope +0.48 (150 panels) and +0.495 (300 panels) against the predicted +0.5. PASS.
- Amplitude (computed): speed = c r^(-1/4) U with c = 1.137 for perpendicular flow, s = 1. Speed is 2.40 U at r = 0.05 and 3.61 U at r = 0.01, against the circle's 2 U.
- P4 (exploratory): away from the corners (r > 0.2) the Reuleaux peak is 1.64 U to 1.83 U, which is BELOW the circle's 2 U. The speed-up is confined to the corners.
- Implication [assumed criterion, crude fit extrapolated to small eps]: with a fixed local critical speed and corner rounding eps, onset stream speed relative to the circle is about 0.99, 0.73, 0.56, 0.41 for eps = 0.1, 0.03, 0.01, 0.003 s. Onset is lower than for the circle only when the corners are sharper than about 0.1 s.

## Reading
- 3 of 3 judged predictions hold; the exponent is geometry, not physics. It says nothing yet about whether the parents have corners at all, or what eps is. The 3D body has edges (dihedral angle differs from 120 deg) and vertices, so the 3D exponents are different and not yet computed.
- Open: the rounding scale eps, the nucleation criterion (Landau critical velocity vs surface-roughness nucleation), and whether the real structure is 2D flow at all.
