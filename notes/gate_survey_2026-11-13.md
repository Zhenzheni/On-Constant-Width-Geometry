# Gate survey: do dipoles re-form after absorption? (exploratory, 13 Nov 2026)
New document; nothing existing changed. Labels: computed, exploratory, open. Not pre-registered: no prediction was declared, and no hit count applies.

## What was run [computed]
- Page code of claude/superfluid_gate.html, headless. Event detector: the vortex count must hold for two consecutive checks (1 time unit apart); a change is logged as "lost" or "new", and a "new" after any "lost" is flagged RE-FORMED.
- Survey 1: fast grid (128, dx 0.5), width 4, shapes disc / vertex-facing / arc-facing, gaps 6 to 12, 21 runs to t = 400.
- Survey 2: fast grid, widths 3, 3.5, 5, gaps 6, 8, 10, 27 runs to t = 350.
- Survey 3: fine grid (256, dx 0.25), width 4 disc gap 8 to t = 200, and width 3 vertex-facing and arc-facing at gap 10 (to t = 250 and 120).

## Results
- Width 4, 21 runs: every non-transmitting run lost its pair once (t = 55 to 79, against the wall near x = -3, |y| near 3.3, depending on the gap) and nothing formed afterwards, up to t = 400. Transmitting runs stayed at two vortices with no events. Loss times grow with the gap (disc: 56 at gap 6, 79 at gap 10).
- Width 3.5 and 5 (18 runs): same pattern, no re-formation. Width 5 never transmits at gaps up to 10 (consistent with the width-6 live run needing 14).
- Width 3 (9 runs): three RE-FORMED flags (vertex-facing gap 10 at t = 191 and 298, arc-facing gap 10 at t = 55). Each sits where the pair has shrunk to a separation of about 0.6 (vortices at y = +/-0.3), about one grid cell. On the fine grid the same two cases show no loss and no new events; the pair stays resolved (separation 1.75) and circles the periodic box. These are detection artifacts of the fast grid, not nucleation.
- Fine grid, width 4, disc gap 8: pair lost at t = 64 at the wall, nothing re-forms to t = 200.

## Reading
- [computed] In this setup an absorbed dipole does not re-form: the sound burst it leaves is too weak to nucleate new vortices at the cores' corners or elsewhere, up to t = 400.
- [open] Untested ways to get re-formation: head-on collision of two dipoles (known to exchange partners in classical vortex dynamics, cited from memory), a faster flow past the cores (nucleation needs about 0.4 of the sound speed locally), a dipole released near the wall rather than the gate axis.
- [open] Everything is 2D mean-field; no 3D reconnection, no quantum noise.
