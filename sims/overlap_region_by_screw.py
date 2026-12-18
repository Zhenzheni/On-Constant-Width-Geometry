import numpy as np
from math import *
from scipy.spatial import cKDTree
from scipy import ndimage as ndi
R=3*sqrt(3)/10; H=1/sqrt(10); dx=0.04; RM=0.9
g=np.arange(-RM,RM+dx/2,dx); zs=np.arange(-4*H,4*H,dx)
X,Y,Z=np.meshgrid(g,g,zs,indexing='ij'); inside=np.hypot(X,Y)<=RM
P=np.c_[X[inside],Y[inside],Z[inside]]
def run(deg):
    t=radians(deg); n=np.arange(240)-120; T=cKDTree(np.c_[R*np.cos(n*t),R*np.sin(n*t),n*H])
    d=np.zeros(X.shape,int); d[inside]=[len(x) for x in T.query_ball_point(P,1.0)]
    out=[f"screw {deg:7.2f}: min depth {d[inside].min()}"]
    for k in (1,2):
        S=(d<=k)&inside&(d>=1); lab,nc=ndi.label(S)   # 6-connected
        if nc==0: out.append(f"depth<={k}: none"); continue
        sz=ndi.sum(S,lab,range(1,nc+1)); big=int(np.argmax(sz))+1
        zext=np.where((lab==big).any(axis=(0,1)))[0]; span=(zext.max()-zext.min()+1)*dx/(zs[-1]-zs[0]+dx)
        out.append(f"depth<={k}: {S.sum()/inside.sum()*100:.1f}% of volume, {nc} pieces, largest {sz.max()/S.sum()*100:.0f}% of it, spans {span*100:.0f}% of the window")
    print(" | ".join(out))
for deg in (131.81,100,115,125,140,150,165): run(deg)
