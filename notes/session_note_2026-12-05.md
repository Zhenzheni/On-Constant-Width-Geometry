# Session note, 2 to 5 Dec 2026
Follows claude/session_note_2026-11-16.md. All files below are new; no existing doc was changed. Labels: derived, computed, cited, assumed, analogical, open. Predictions were declared before running; misses are listed, not retuned.

## What was done
1. **Pressure as the energy.** U(L) = -integral of P dV from L = 1, two readings of the fork distance (A: d = L; B: d = 2h). Minimum at L = sqrt2 in both (-0.243, -0.374), set by V' = 0, not by P. B has a second wall at L = 0.866 (predicted wrongly). Surface term gamma A: instability of sqrt2 at gamma = 0.943 k s, but a second minimum appears earlier (gamma about 0.8 to 0.9, at smaller L). File: prereg_pressure_energy_2026-12-03.md.
2. **Charge as an output, 4x layers.** Charge is not an input. Free-vortex radius ratios for the 4x test: 0 of 4 pass, so the 4x stays an assumed input. Layer mapping you stated: core = heart, mid = skin, skin = membrane. Medium: nuclear superfluid kept, plasma ruled out (EM comes from the heart/skin slip). Mechanism slip to EM still undeclared.
3. **Bipyramid Galaxy Lab (v11).** Wring coupling, stick-slip as static electricity, guided tour, standard-setting buttons, one-way running totals, full readouts. Published at claude.ai/artifact/94kL5LefuTrp3vwHbCHwES.
4. **URF write-up** as a Claude Doc: claude.ai/artifact/Cx6Qna1QahF4dUq5sN68xM.
5. **Third-party energy plot checked.** Formulas right (V, A, gamma_c = 0.943, walls); fork-angle formula wrong; second minimum said to be at larger L but is at smaller L; both plots inconsistent with the stationarity at sqrt2. File: note_third_party_energy_plot_2026-12-03.md.
6. **Why wring raises ejections (closed).** Wring only sets L. A flatter pod shortens the star circuit (time away 3.0 s to 2.1 s for L 0.8 to 1.6), so stars are re-ejected within the same bar step. With the circuit time pinned the wring on/off change falls from +0.8, +8.4, +19.2, +27.0 % to within 0.3 %. Base configuration only. File: prereg_wring_followup_2026-12-04.md.
7. **Calibration map.** Five maps from twist to L: at fixed L the sim is blind to the map (ejections agree within 1%); the L = sqrt2 minimum sits between 136.1 and 143.7 degrees depending on the map; stick-slip cycle averages shift -7.5% to +9.4%. The 139.4 degree figure rests on the assumed rule.
8. **Glen Stoner's causal escape.** Mapping and limits in note_glen_escape_comparison_2026-12-04.md. Lab version with no scripted return: winding the twist back restores the bar angle, not the escaped stars, and keeps producing escapes at the same per-ejection rate; 37 to 42% of the stars lost after the round trip (follows from the rule I wrote).
9. **Deterministic reversible pod.** No random numbers. Pod-only reversal restores exactly the stars still in the pod; with even the weakest push from escaped stars onto the pod (g = 0.002) none of the survivors come back; reversing pod and escaped stars restores all 300 (290 at g = 0.1). Files: prereg_reversible_pod_2026-12-04.md, reversible_pod_model.js, reversible_pod_run.js. Page: claude.ai/artifact/FwkMR29EvYDiFNrxihQcny.
10. **Bes, Balarac and Polanco (PRL, 3 Dec 2026).** Read pages 1-8; note filed as note_nonlocal_transfer_bes_2026-12-05.md. Pointers only: neutron-star scale ratio gives a larger log factor; twist lengthens lines. No derived link.

## Predictions that missed (not retuned)
- Case B second wall (found at 0.866); gamma = 0.9 single minimum (two minima); 4x radius test 0 of 4; wring ejection change under 5% (3 of 4 missed); population-on-the-bar hypothesis; stick-slip same-step correlation (0.21); stick-slip cycle average within 5% across calibration maps (-7.5% to +9.4%); reversal growth within 15% at L = 1.0 (18% low); full-reversal restoration at g = 0.1 (96.7%, under the 99% target).
- Corrected claim: the register effect in v7 was called "supported" from one run. Pooled over 24 runs it is weak (lag 10 highest in 15 of 24).

## Caveats that apply to all of it
- The escape rule, the encoding of an escaped star's state, the one-way push and the wring rule are my choices. The runs show what such rules imply, not how a real escape works.
- I have not seen Glen's own small model.
- The wring map, L = d and the energy scale are assumed.

## Open decisions for Chris
- L = d (case A) or d = 2h (case B).
- Energy scale: k, gamma/(k s), s; provenance of the 235 MeV figure.
- Which six states.
- Mechanism from slip to EM.
- 4x as an input or emergent, and the radius definition.
- What "charge" means: the EM field of the membrane, the slip energy, or the A/B/C points.

## Possible next steps
- Ask Glen whether his model has any push from the escaped part back onto the part he reverses.
- Second escape rule (by distance, not speed) in the reversible pod, to check the table.
- Check whether the circuit-time effect survives with repulsion, membrane and loop on (untested).
- Read the unread pages of the Bes et al. paper and decide whether any prediction follows.
