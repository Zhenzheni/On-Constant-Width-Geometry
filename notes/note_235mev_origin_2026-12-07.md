# Note: origin of the 235 MeV figure (7 Dec 2026)

Status: record only. No existing project document was edited.

## Finding
- Source: `URF_Current_Working_State.pdf` (July 2026), section 5, "Absolute Scale Closure".
- Chain as written there: s is fixed at the proton charge radius, s ≈ 0.84 fm. Mass scale m ~ ħ/(c s) is then ~235 MeV/c². ħc/s = 197.3/0.84 = 234.9 MeV (234.5 MeV at s = 0.8414 fm).
- So 235 MeV is an output of "s = proton radius" plus ħc put in by hand. It was never an independent anchor. It does not come from an old Higgs-packing attempt. [derived from the URF write-up; label: assumed input]

## Consistent with 6 Dec decisions
- 235 MeV dropped as an anchor; the charge radius is the scale, not a test (see prereg_proton_radius_2026-12-06.md).
- Same write-up gives |σ_res| = C·ħc/s² with C ≈ 47 (leading eigenboundary linking rule), which that write-up lists as open. That is the unresolved energy-law step.

## Other things in the uploaded URF set (not verified, labelled)
- Pure geometry (fork law, shortfall, helix s/√10, elastic ratios Y, K, G): derived.
- Five optical modes in `URF_raytrace_shortfall.html` / `urf_raytrace_metrics.csv`: classification thresholds are hand-tuned in code (comment: "Tuned thresholds so all five modes appear"). Not evidence for five modes.
- Nucleation and residual sims: scripted cycles and a coded threshold.
- Natural Physics claims (SPARC void fraction 76.07%; Planck A_L = 1.180): a free parameter α is scanned (0.82–1.42) and the median fit reported; not a prediction.
- `SourcePerturbedEnvelopes_v1_2.pdf`: standard Z_p-equivariant cusp unfolding of the times-table envelope; self-described as expository.
- The ray trace starts rays at the centroid with a symmetric field, so it cannot test whether C is a focus.
