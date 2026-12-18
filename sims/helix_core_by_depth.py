import numpy as np
from math import *
from scipy.spatial import cKDTree
R=3*sqrt(3)/10; H=1/sqrt(10); t=acos(-2/3)
n=np.arange(-40,41); T=cKDTree(np.c_[R*np.cos(n*t),R*np.sin(n*t),n*H])
dx=0.02; g=np.arange(-0.8,0.8001,dx); zs=np.arange(-H,H+1e-9,dx*0.5)
X,Y,Z=np.meshgrid(g,g,zs,indexing='ij'); P=np.c_[X.ravel(),Y.ravel(),Z.ravel()]
d=np.array([len(a) for a in T.query_ball_point(P,1.0)]).reshape(X.shape)
r=np.hypot(X,Y); th=np.arctan2(Y,X)
print("depth min/max in window:",d.min(),d.max())
for k in range(1,int(d.max())+1):
    m=d>=k
    if not m.any(): break
    rmax=r[m].max()
    # radial extent vs angle (max over z) in 5 degree bins -> count lobes
    bins=np.floor((th[m]+pi)/radians(5)).astype(int)%72; ext=np.zeros(72)
    np.maximum.at(ext,bins,r[m])
    sm=np.convolve(np.r_[ext[-3:],ext,ext[:3]],np.ones(5)/5,'same')[3:-3]
    pk=[i for i in range(72) if sm[i]>=sm[i-1] and sm[i]>sm[(i+1)%72] and sm[i]>0.5*rmax]
    print(f"depth>={k:2d}: volume fraction {m.mean():.3f}  max r {rmax:.3f}  lobes (peaks) {len(pk)}  min/max extent {ext.min():.3f}/{ext.max():.3f}")
