import numpy as np
from math import *
from scipy.spatial import cKDTree
R=3*sqrt(3)/10; H=1/sqrt(10)
def prof(deg,rs=(0.6,0.9,1.1,1.3)):
    t=radians(deg); n=np.arange(240)-120; C=np.c_[R*np.cos(n*t),R*np.sin(n*t),n*H]; T=cKDTree(C); row=[]
    for r in rs:
        mn=1e9; mean=0; K=0
        for z in np.linspace(0,H,6,endpoint=False):
            ph=np.linspace(0,2*pi,360,endpoint=False); P=np.c_[r*np.cos(ph),r*np.sin(ph),np.full(360,z)]
            d=np.array([len(x) for x in T.query_ball_point(P,1.0)]); mn=min(mn,d.min()); mean+=d.mean(); K+=1
        row.append(f"r={r}: min {mn}, mean {mean/K:.2f}")
    print(f"screw {deg:7.2f} deg | "+" | ".join(row))
for deg in (131.81,100,115,125,140,150,165): prof(deg)
