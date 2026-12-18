import numpy as np
from math import *
from scipy.spatial import cKDTree
from scipy.optimize import minimize
R=3*sqrt(3)/10; H=1/sqrt(10); t=acos(-2/3)
n=np.arange(-40,41); Vh=np.c_[R*np.cos(n*t),R*np.sin(n*t),n*H]; T=cKDTree(Vh)
dx=0.02; g=np.arange(-0.6,0.6001,dx); zs=np.arange(-H,H+1e-9,dx*0.5)
X,Y,Z=np.meshgrid(g,g,zs,indexing='ij'); P=np.c_[X.ravel(),Y.ravel(),Z.ravel()]
d=np.array([len(a) for a in T.query_ball_point(P,1.0)])
r=np.hypot(P[:,0],P[:,1])
for k in (5,6,7):
    m=d>=k; i=np.argmax(np.where(m,r,-1)); x0=P[i]
    S=T.query_ball_point(x0,1.0); Vs=Vh[S]
    cons=[{'type':'ineq','fun':(lambda x,v=v:1-np.linalg.norm(x-v))} for v in Vs]
    res=minimize(lambda x:-np.hypot(x[0],x[1]),x0,constraints=cons,method='SLSQP',options=dict(ftol=1e-15,maxiter=500))
    x=res.x; dist=np.linalg.norm(Vh-x,axis=1)
    act=np.sum(np.abs(dist-1)<1e-6); cnt=np.sum(dist<=1+1e-9)
    print(f"depth>={k}: grid tip r={r[i]:.4f} -> refined r={np.hypot(x[0],x[1]):.6f}, z={x[2]:+.4f}, angle={degrees(atan2(x[1],x[0])):+.2f}, balls containing it {cnt}, balls touching its surface {act}, {len(S)} in subset")
print("single-parent heart edge-arc midpoint radius sqrt3/2-sqrt2/4 =",sqrt(3)/2-sqrt(2)/4)
