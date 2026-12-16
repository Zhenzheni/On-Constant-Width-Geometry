# Session note and progress, 11 to 13 Nov 2026
New document; no existing project document was edited (`claude/session_note_2026-11-02.md` is untouched, as instructed). Labels: derived, computed, assumed, cited (someone else's claim, unverified), analogical, speculative, null, open. Lineage A (pure geometry) and Lineage B (physical reading) stay separate; everything below is Lineage B unless stated.

## 1. Decisions made (Chris)
- Medium: a superfluid, with supercriticality as a transition. Reading taken [assumed]: supercritical = flow above the critical velocity where vortices nucleate, not the liquid-gas phase. Chris to correct if he meant the phase.
- Each parent is a vortex core, with membrane shells setting the interaction range (option 3, "for sure"). The membrane behaves like a bubble raft.
- Charge roles (restated 13 Nov): A = +, B = -, C = neutral, D (lift apex) combines all three, Z = D's mirror.
- Working programme (Chris to Aaron): geometry creates the conditions for a superfluid or supercritical environment; then rafting, a transition through some kind of meniscus, an energy return like simple dissipation, and an explosive division.

## 2. What was built and tested
| Step | Prereg file | Result |
|---|---|---|
| 2D corner flow of the Reuleaux shape | prereg_corner_flow_2026-11-12 | P1 to P3 pass. Exterior speed ~ r^(-1/4) at a 120 deg corner (slope -0.250), +0.5 exponent for flow along a corner axis, circle control 2U within 0.003%. Speed-up is confined to the corners; away from them the Reuleaux peak is 1.64 to 1.83 U, below the circle's 2U. [computed] |
| Vortex-core raft | prereg_vortex_raft_2026-11-12 | 16 comparisons. Same-sign cores do not form a raft by overlap alone (the log term needs confinement); mixed-sign neutral sets keep the hard-disc contact maxima. One amendment (trap k=0.02). [computed] |
| Gross-Pitaevskii flow past Reuleaux vs disc | prereg_gp_obstacle_2026-11-12 | P1 to P4 pass. Critical speeds: disc 0.45, Reuleaux vertex-up 0.40, nose-first 0.45 (sound-speed units). Rounding the corners (w=0.8) brings both to 0.40, so the corner effect shrinks with rounding and survives grid refinement. [computed] |
| GP robustness and dipole gate | prereg_gp_gate_2026-11-12 | R1, R2 pass; G0 control and G1 pass. A dipole (width 4) gets through a gap of 10 (disc), 9 (vertex-facing Reuleaux), 10 (arc-facing) on the offline grid. Walls absorb vortices by image attraction. Three amendments recorded (non-periodic imprint, dt instability, dx=0.125 resonance); first runs discarded. [computed] |
| Dipole re-formation survey | gate_survey_2026-11-13 | Negative: no true re-formation in 49 fast-grid and 3 fine-grid runs. Flags at width 3 were grid-detection artifacts. [null] |
| Aaron's HyperFieldEquations review | aaron_hfe_review_2026-11-13 | See section 4. |

Interactive pages (artifacts, also stored in the project):
- `claude/vortex_raft_lab.html`: parents with A/B/C sites, D and Z modes, rigid-body dynamics, tracers, 3D lift view.
- `claude/superfluid_gate.html`: stand-alone live GP gate. Fast 128 and fine 256 grids, three shapes, gap and dipole width controls, ripple/density/phase views, vortex trails, capture button, vortex event log, sweep table.

## 3. Findings so far (what is firm, what is not)
- Firm [computed]: the corner exponent, the GP critical-speed ordering, the gate thresholds and the wall-absorption mechanism, and the mixed-sign vs same-sign raft behaviour.
- Mean-field GP has no true vortex tunnelling (that needs quantum noise); matter-wave tunnelling is negligible at V0=10. So "tunnelling of a vortex" is not shown by this simulation. [computed/derived]
- A 2D flow result says nothing yet about whether the parents have corners or what the rounding scale eps is. The 3D body has edges and vertices with different exponents, not yet computed. [open]
- Live fast-grid thresholds sit exactly +1 above the offline fine grid (11, 10, 11 vs 10, 9, 10); not simply proportional to dipole width (width 6 passed at gap 14). [computed]

## 4. Aaron Schoenman's HyperFieldEquations (full detail in the review file)
- Leading coefficients 2/n! are repeated integration of 2pi. The "C_n" are r-dependent polynomials, not constants. C2 is fixed so T3 = 4 pi r^3/3 (the 3-ball volume). T4 = (pi/3) r^4 - (pi-2) r^2, against the true 4-ball (pi^2/2) r^4, so the handwritten page's "False" is correct. T5 does not match V5. [computed]
- The earlier null (Gamma coefficients vs core volumes) stands; no tier-to-chain role has been declared. [null]
- Gibbs claim: 2(pi-3)/pi = 0.09014 vs classical 0.08949. The match depends on a doubling and on floor(pi)=3, and a search of 2,240 simple forms finds only his, about the chance level. The 100.00505% sum mixes x100 and x10 scales, and the residual is not pi truncation (it survives 30-digit pi). Coincidence, not evidence. [computed]
- S^3 vs S^4 closure is a bookkeeping mismatch (his tiers are indexed by radial power, ours by sphere dimension); the project's ring closure is on S^3. [open]
- Navier-Stokes, Oort cloud, black-hole and "Euclid set pi=3" statements are his claims, not accepted or tested. [cited]
- Four questions to put to Aaron: the rule for C4 and beyond; what one tier counts in the chain; why T2 carries +(pi-2); a non-circular reason for floor(pi).

## 5. Process notes
- Mistake corrected: I asked about vortex signs that were already decided (A+, B-, C0, D, Z); found in prereg_charge_flow_2026-11-04 and corrected.
- Discarded or amended runs are recorded in the prereg files, not hidden. Comparison counts are declared per file.
- Background jobs died on a machine restart once; relaunched detached.

## 6. Open items and next steps
Pending role decisions (carry over): strong/mass length, leakage, tension carrier, warp, the 235 MeV scale; long-range Coulomb vs finite-range membrane.
Candidate next steps, none started:
1. Second dipole (head-on collision) in the gate page.
2. Offline scan of gap vs dipole width.
3. 3D vortex rings and 3D corner/edge/vertex exponents.
4. Many-parents Monte Carlo for the raft (stage 1).
5. Declare what a tier counts in the chain before any further Gamma comparison.
6. Update `state_of_play` and `session_note_2026-11-02` only on Chris's go.
7. Susan's paper numbers and patent issues (parked).
