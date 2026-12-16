# Note: check of a pasted third-party reconstruction of the energy curves (3 Dec 2026)

Source: text plus two-panel plot (graph.png) pasted by Chris, author unknown. Checked against my own computation (pe.py: U = -∫P dV from L = 1, k·s³, s = 1). Corrected figure: scratchpad pe/check_their_plot.png (sent in chat).

## Agrees with our record
- V(L) = L²√(3−L²)/6 and A(L) = 3L√(1−L²/4); both peak at L = √2.
- Wall positions: case A defined on 0 < L < √3; case B on 0.866 ≤ L < √3.
- E_p″(√2) ≈ 5.657, γ_crit = E_p″/6 = 0.943 k·s.
- Stationarity of √2 for every γ (V′ = A′ = 0 there).
- Labelled values at √2: U_A = −0.243, U_B = −0.374.

## Disagrees
1. Fork angle given as 2·arccos(d/√3). Our law is θ(d) = 2π/3 − 2·arcsin(d/2). Both vanish at d = √3 but differ elsewhere (d = 1: 60° ours vs 109° theirs; d = 0: 120° vs 180°).
2. Case A is described as having a single wall. It also rises steeply at small L (U_A = +0.83 at L = 0.45, +0.52 at 0.6).
3. Second minimum is said to nucleate at larger L (γ ≈ 0.8–0.9). In our computation it appears at smaller L.
4. Left plot: curves dip below −0.42 near L ≈ 1.3, below the labelled minimum; the √2 dots sit on steep slopes. Ours: min at √2, U_A(1.3) = −0.215. Blue curve is above zero by L ≈ 1.0 (breaks U(1) = 0) and returns to 0 at the outer wall, where ours climbs to about +1.3 by L = 1.7.
5. Right plot: γ = 0 curve has humps near L ≈ 0.6 and 1.63; ours is one well with walls. The "inflection at √2" dot sits on a slope near a maximum, not at a stationary point. No visible second minimum at larger L, and γ = 1.1 does not show √2 as a maximum with a minimum on each side.

## Status
- Formulas usable; figures and the fork-angle formula not usable.
- 139.4° and "closer to 131.81°" rest on the assumed wring calibration (L = √2 at 139.4°); direction of "closer" is ambiguous.
- If shared with Glen or John, send the recomputed figure, not the pasted one.
