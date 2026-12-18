import numpy as np
from math import *
from scipy.spatial import cKDTree
R=3*sqrt(3)/10; H=1/sqrt(10); PH=np.linspace(0,2*pi,720,endpoint=False)
def M3(deg,r):
    t=radians(deg); n=np.arange(240)-120; T=cKDTree(np.c_[R*np.cos(n*t),R*np.sin(n*t),n*H]); v=[]
    for z in (0,H/4,H/2,3*H/4):
        P=np.c_[r*np.cos(PH),r*np.sin(PH),np.full(720,z)]; d=np.array([len(x) for x in T.query_ball_point(P,1.0)])
        p=np.abs(np.fft.rfft(d-d.mean()))[1:13]**2; v.append(p[2]/p.sum() if p.sum()>0 else 0)
    return float(np.mean(v))
if __name__=='__main__':
    angs=list(range(90,171))+[131.81]
    for r in (1.1,0.9,1.3):
        m=np.array([M3(a,r) for a in angs]); bc=m[-1]; rank=int((m>bc).sum())+1
        print(f"r={r}: BC M3={bc:.3f}; rank {rank} of {len(m)}; scan median {np.median(m):.3f}, max {m[:-1].max():.3f} at {angs[int(np.argmax(m[:-1]))]} deg; M3 at 120 deg = {m[angs.index(120)]:.3f}; at 125 {m[angs.index(125)]:.3f}, 130 {m[angs.index(130)]:.3f}, 135 {m[angs.index(135)]:.3f}")
        print("   curve every 5 deg:",' '.join(f"{a}:{m[angs.index(a)]:.2f}" for a in range(90,171,5)))
