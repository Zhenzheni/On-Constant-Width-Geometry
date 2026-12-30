import numpy as np
from scipy.optimize import brentq
def tet(d):
    V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float); V/=np.linalg.norm(V[0]-V[1]); V*=d; return V-V.mean(0)
def reach(V,u):
    u=u/np.linalg.norm(u); f=lambda t: max(np.linalg.norm(t*u-v) for v in V)-1
    return brentq(f,0,3) if f(0)<0 else 0.0
V0=tet(1.0)
dirs={'face':-V0[0],'edge':V0[0]+V0[1],'vertex':V0[0]}
print('heart reach (s) along face/edge/vertex directions')
for d in (0.9,1.0,1.2003,1.4142):
    V=tet(d); print(' d=%.4f'%d,{k:round(reach(V,u),4) for k,u in dirs.items()})
rng=np.random.default_rng(2); M=4_000_000; q=rng.uniform(-1.2,1.2,(M,3)); box=2.4**3
ins={}
for d in (0.9,1.0,1.2003,1.4142):
    V=tet(d); ins[d]=(np.stack([np.linalg.norm(q-v,axis=1)<1 for v in V]).all(0))
    print('heart volume d=%.4f: %.4f s^3'%(d,ins[d].mean()*box))
lo,hi=0.9,1.2003
band=(ins[lo]&~ins[hi]).mean()*box; core=(ins[lo]&ins[hi]).mean()*box
print('d 0.9 to 1.2003: always-heart %.4f ; sometimes-heart (tidal band) %.4f ; band share of heart(0.9) %.2f'%(core,band,band/(core+band)))
lo,hi=1.0,1.4142
print('d 1.0 to 1.4142: always-heart %.4f ; tidal %.4f'%((ins[lo]&ins[hi]).mean()*box,(ins[lo]&~ins[hi]).mean()*box))
