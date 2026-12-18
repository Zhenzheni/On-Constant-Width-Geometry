import numpy as np
from scipy.optimize import minimize
def unit(n):
    # n-gon corners at circumradius rho (base edge = 2 rho sin(pi/n) from fork law geometry:
    # corners of Reuleaux n-gon have non-adjacent corners at distance s=1; apex D at distance 1 from all corners)
    # circumradius rho from numbers in repo: n=3 ->1/sqrt3, 5->0.5257, 7->0.5129 ; solve: diagonal (k=(n-1)/2) = 1
    k=(n-1)//2
    rho=1/(2*np.sin(np.pi*k/n))
    h=np.sqrt(1-rho**2)
    P=[(rho*np.cos(2*np.pi*i/n),rho*np.sin(2*np.pi*i/n),0.0) for i in range(n)]+[(0,0,h)]
    return np.array(P),rho,h
for n in (3,5,7,9):
    P,rho,h=unit(n)
    f=lambda x:np.max(np.linalg.norm(P-x,axis=1))
    best=min((minimize(f,np.random.randn(3)*.3,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-13,maxiter=4000)) for _ in range(8)),key=lambda r:r.fun)
    R=best.fun; c=best.x
    # touching balls (active constraints)
    act=int(np.sum(np.abs(np.linalg.norm(P-c,axis=1)-R)<1e-6))
    # sampled: largest inscribed ball in intersection, brute force
    rng=np.random.default_rng(1); X=rng.uniform(-1,1,(2_000_000,3))
    d=np.max(np.linalg.norm(X[:,None,:]-P[None,:,:],axis=2),axis=1) if False else None
    print(f"n={n}: rho={rho:.4f} h={h:.4f} enclosing R={R:.5f} 1/(2h)={1/(2*h):.5f} centre z={c[2]:.4f} (h-R={h-R:.4f}) fifth radius s-R={1-R:.5f} active={act}")
# tetrahedron extras
R3=np.sqrt(6)/4; rin=np.sqrt(6)/12
print("tetra: s-R=",1-R3," insphere=",rin," difference=",1-R3-rin," outer R+s=",1+R3," ratio inner/outer=",(1-R3)/(1+R3), "inner/circumR=",(1-R3)/R3)
# Monte Carlo check for n=3: intersection of 4 balls, deepest point & volume & farthest point
P,_,_=unit(3); G=P.mean(0)
rng=np.random.default_rng(2); X=G+rng.uniform(-1,1,(4_000_000,3))
D=np.stack([np.linalg.norm(X-p,axis=1) for p in P])
inside=(D<=1).all(0)
depth=1-D.max(0)  # distance to boundary of intersection (lower bound)
print("MC: deepest point depth=",depth[inside].max()," at distance from G =",np.linalg.norm(X[inside][depth[inside].argmax()]-G))
print("MC: farthest point of heart from G =",np.linalg.norm(X[inside]-G,axis=1).max()," (vertex dist R=%.4f)"%R3)
print("MC: heart volume=",inside.mean()*8," ; tetra vol=",1/(6*np.sqrt(2)))
