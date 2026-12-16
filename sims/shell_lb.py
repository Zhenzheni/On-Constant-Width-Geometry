import numpy as np, sys, itertools
from scipy.special import sph_harm_y
from scipy.linalg import eigh

Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12
kind = sys.argv[2] if len(sys.argv) > 2 else 'union'
NT, NP = 110, 220
import os
TOL = float(os.environ.get("TOL", "6e-4"))

k = np.sqrt(2) / 4
C = k * np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)  # edge = 1, |c| = sqrt6/4

x, wx = np.polynomial.legendre.leggauss(NT)
th1 = np.arccos(x)
ph1 = (np.arange(NP) + 0.5) * 2 * np.pi / NP
TH, PH = np.meshgrid(th1, ph1, indexing='ij')
W = (wx[:, None] * np.ones(NP)[None, :] * (2 * np.pi / NP)).ravel()
TH = TH.ravel(); PH = PH.ravel()
n = np.c_[np.sin(TH) * np.cos(PH), np.sin(TH) * np.sin(PH), np.cos(TH)]
eth = np.c_[np.cos(TH) * np.cos(PH), np.cos(TH) * np.sin(PH), -np.sin(TH)]
eph = np.c_[-np.sin(PH), np.cos(PH), np.zeros_like(PH)]

def radius(n):
    a = n @ C.T                       # (P,4)
    q = (C ** 2).sum(1)[None, :]
    root = np.sqrt(a * a - q + 1)
    t = a + root
    idx = np.argmax(t, 1) if kind == 'union' else np.argmin(t, 1)
    P = np.arange(len(n))
    ti = t[P, idx]
    dtda = 1 + a[P, idx] / root[P, idx]
    c = C[idx]
    tang = c - (a[P, idx])[:, None] * n
    return ti, dtda[:, None] * tang

R, gR = radius(n)
Gr = (gR ** 2).sum(1)
S = np.sqrt(R * R + Gr)
gRt = (gR * eth).sum(1); gRp = (gR * eph).sum(1)

def real_sh(l, m, th, ph):
    if m == 0:
        return sph_harm_y(l, 0, th, ph).real
    y = sph_harm_y(l, abs(m), th, ph)
    return np.sqrt(2) * (y.real if m > 0 else y.imag)

lm = [(l, m) for l in range(Lmax + 1) for m in range(-l, l + 1)]
NB = len(lm)
h = 1e-6
B = np.empty((len(TH), NB)); Ut = np.empty_like(B); Up = np.empty_like(B)
for j, (l, m) in enumerate(lm):
    B[:, j] = real_sh(l, m, TH, PH)
    Ut[:, j] = (real_sh(l, m, TH + h, PH) - real_sh(l, m, TH - h, PH)) / (2 * h)
    Up[:, j] = (real_sh(l, m, TH, PH + h) - real_sh(l, m, TH, PH - h)) / (2 * h) / np.sin(TH)
D = gRt[:, None] * Ut + gRp[:, None] * Up
c1 = W * S / R
c2 = W / (R * S)
K = Ut.T @ (c1[:, None] * Ut) + Up.T @ (c1[:, None] * Up) - D.T @ (c2[:, None] * D)
M = B.T @ ((W * R * S)[:, None] * B)
K = (K + K.T) / 2; M = (M + M.T) / 2
area = (W * R * S).sum()
Req = np.sqrt(area / (4 * np.pi))
lam, X = eigh(K, M)
print('Lmax', Lmax, kind, 'area', area, 'Req', Req, 'mean R', (W * R).sum() / (4 * np.pi) / 1.0, 'minR', R.min(), 'maxR', R.max())

# Td operations: signed permutations with even number of sign flips
ops = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product([1, -1], repeat=3):
        if sg[0] * sg[1] * sg[2] == 1:
            g = np.zeros((3, 3))
            for i in range(3):
                g[i, perm[i]] = sg[i]
            ops.append(g)
assert len(ops) == 24
def cls(g):
    tr = round(np.trace(g)); dt = round(np.linalg.det(g))
    return {(3, 1): 'E', (0, 1): 'C3', (-1, 1): 'C2', (1, -1): 'sd', (-1, -1): 'S4'}[(tr, dt)]
CH = {'A1': dict(E=1, C3=1, C2=1, S4=1, sd=1), 'A2': dict(E=1, C3=1, C2=1, S4=-1, sd=-1),
      'E': dict(E=2, C3=-1, C2=2, S4=0, sd=0), 'T1': dict(E=3, C3=0, C2=-1, S4=1, sd=-1),
      'T2': dict(E=3, C3=0, C2=-1, S4=-1, sd=1)}

def basis_at(pts):
    th = np.arccos(np.clip(pts[:, 2], -1, 1)); ph = np.arctan2(pts[:, 1], pts[:, 0])
    return np.column_stack([real_sh(l, m, th, ph) for (l, m) in lm])

Bg = [basis_at(n @ g.T) for g in ops]
Wa = W * R * S
res = []
i = 0
nev = min(len(lam), 200)
while i < nev:
    j = i + 1
    while j < len(lam) and abs(lam[j] - lam[i]) < TOL * max(1, abs(lam[i])) and j < nev + 4:
        j += 1
    Xc = X[:, i:j]
    P0 = B @ Xc
    chi = {}
    for g, Bgi in zip(ops, Bg):
        Pg = Bgi @ Xc
        chi.setdefault(cls(g), []).append((Wa[:, None] * P0 * Pg).sum())
    cnt = {nm: sum(CH[nm][c] * v for c, vs in chi.items() for v in vs) / 24 for nm in CH}
    lab = '+'.join((str(round(v)) if round(v) > 1 else '') + nm for nm, v in cnt.items() if round(v) > 0)
    res.append((np.sqrt(max(lam[i], 0)) * Req, j - i, lab))
    i = j
for w, d, lab in res[:70]:
    print(f'{w:8.3f}  dim {d}  {lab}')
