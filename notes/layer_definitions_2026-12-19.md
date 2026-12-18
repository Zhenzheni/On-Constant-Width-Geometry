# Layer definitions for a single parent (declared by Chris, 19 December 2026)

Parent = four unit balls (radius s) centred on the vertices of a regular tetrahedron of edge s.

- **Membrane:** the outer edge of the union of the four balls, i.e. the parts of each ball's surface that lie outside every other ball.
- **Skin:** the buried parts of each ball's surface, i.e. the parts that lie inside at least one other ball (the dashed arcs in the cross-section picture). It is a set of surfaces, not a shell of fixed thickness. Crossing one skin sheet changes the overlap depth by one.
- **Heart:** the region inside all four balls (overlap depth 4). Its boundary is made of skin sheets.
- **Skeleton:** the straight-edged flat tetrahedron A, B, C, D (declared 22 November 2026).

Declared by marking up the cross-section picture by hand and confirmed in chat. The earlier "layer rule by overlap depth" proposed by Claude (membrane = 1 ball) is withdrawn.

Sampled numbers for one parent (`sims/skin_membrane_area.py`, `sims/spheres_in_parent.py`):

| Quantity | Value |
|---|---|
| Membrane area (four balls) | 25.87 s^2 (51.5% of each ball's surface) |
| Skin area (four balls) | 24.39 s^2 (48.5%) |
| Part of the skin that bounds the heart | 2.98 s^2 |
| Volume by depth 4 / 3 / 2 / 1 | 0.42 / 1.00 / 2.32 / 7.43 s^3 |

Not yet decided: how these definitions extend to a helix of many parents (all balls together, or one chosen parent at a time).
