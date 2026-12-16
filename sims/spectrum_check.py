#!/usr/bin/env python3
"""Harmonic content of the 600-cell vertex set and of single BC rings on S^3.

Needs numpy and ring_data.json (120 vertices in the frame where ring 0 steps 12 and 132 degrees
on radii 0.947274 and 0.320426, plus the 20-ring partition as vertex index lists).
Run:  python3 spectrum_check.py
"""
import json, numpy as np

d = json.load(open('ring_data.json'))
V = np.array(d['V']); R = d['rings']


def zonal(G, l):
    """Zonal harmonic on S^3: U_l(cos chi) = sin((l+1)chi)/sin(chi), with the limit at chi = 0, pi."""
    th = np.arccos(np.clip(G, -1, 1)); s = np.sin(th)
    return np.where(np.abs(s) > 1e-9, np.sin((l + 1) * th) / np.where(np.abs(s) > 1e-9, s, 1), (l + 1) * np.sign(G) ** l)


def spectrum(idx, L=61):
    X = V[idx]; G = X @ X.T; n = len(idx)
    return np.array([zonal(G, l).sum() / n ** 2 for l in range(L)])


def nonzero(s, tol=0.05):
    return [l for l in range(1, len(s)) if abs(s[l]) > tol]


print('all 120 vertices   :', nonzero(spectrum(list(range(120)))))
print('ring 0 (30)        :', nonzero(spectrum(R[0]))[:12], '...')
print('rail 0 of ring 0   :', nonzero(spectrum(R[0][0::3]))[:12], '...')

# Phase of single monomials on ring 0 (twisted = conjugate z2)
r = R[0]
z1 = V[r][:, 0] + 1j * V[r][:, 1]; z2 = V[r][:, 2] + 1j * V[r][:, 3]
for a, b, tw in [(8, 2, 0), (5, 5, 0), (2, 8, 0), (11, 1, 1), (6, 6, 1), (1, 11, 1)]:
    f = z1 ** a * (np.conj(z2) if tw else z2) ** b
    print('(%d,%d)%s  degree %d  phase spread %.1e  amplitude spread %.1e' %
          (a, b, ' twisted' if tw else '', a + b, np.ptp(np.angle(f)), np.ptp(abs(f))))
