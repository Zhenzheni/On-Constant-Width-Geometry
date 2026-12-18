import numpy as np
from math import *
from scipy.spatial import ConvexHull
def unit(n):
    # regular n-gon whose longest diagonal (skipping (n-1)/2 vertices) is s = 1; apex D at distance s from every vertex
    k=(n-1)//2; rho=1/(2*sin(k*pi/n)); h=sqrt(1-rho**2)
    V=np.array([[rho*cos(2*pi*i/n),rho*sin(2*pi*i/n),0.0] for i in range(n)]); D=np.array([0,0,h])
    return np.vstack([V,D]),rho,h
def core_support(C,u,M=300000):
    g=np.random.default_rng(1); d=g.normal(size=(M,3)); d/=np.linalg.norm(d,axis=1)[:,None]
    c=C.mean(axis=0); t=np.full(M,1e9)
    for ci in C:
        b=d@(c-ci); q=np.linalg.norm(c-ci)**2-1.0; t=np.minimum(t,-b+np.sqrt(np.maximum(b*b-q,0)))
    X=c+t[:,None]*d; return (X@u).max(), t.min(), t.max()
for n in (3,5,7):
    C,rho,h=unit(n) if n>3 else (np.array([[0.57735,0,0],[-0.288675,0.5,0],[-0.288675,-0.5,0],[0,0,sqrt(2/3)]]),1/sqrt(3),sqrt(2/3))
    hull=ConvexHull(C); seen={}
    for eq in hull.equations:
        u=eq[:3]; off=-eq[3]; key=round(float(off),4)+0.0, round(float(u[2]),3)
        sup,tmin,tmax=core_support(C,u); seen[key]=(sup-off)
    print(f"n={n}: circumradius {rho:.4f}s, apex height {h:.4f}s, base edge {2*rho*sin(pi/n):.4f}s; core radius from the centroid {tmin:.3f}s to {tmax:.3f}s")
    for (off,uz),b in seen.items(): print(f"    hull face (distance from origin {off:.3f}, normal z {uz:+.3f}): core bulges {b:+.4f}s past it")
