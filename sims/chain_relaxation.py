"""Overdamped relaxation of a 6-parent BC chain (9 unit balls) in a hexagon of six fixed neighbour chains. See preregistrations/prereg_chain_relaxation_2026-12-25.md"""
import math, numpy as np, itertools
from scipy.optimize import minimize
TH=math.acos(-2/3); R=3*math.sqrt(3)/10; H=1/math.sqrt(10); NB=9
def helix(x0=0.0,y0=0.0,n_balls=None):
    nn=NB if n_balls is None else n_balls
    n=np.arange(nn); return np.c_[x0+R*np.cos(n*TH),y0+R*np.sin(n*TH),(n-(nn-1)/2)*H]
KC=1.0; KS=20.0
def energy(v,nei):
    P=v.reshape(NB,3); E=0; G=np.zeros_like(P)
    for i in range(NB):
        for j in range(i+1,min(NB,i+4)):
            d=P[i]-P[j]; r=np.linalg.norm(d); e=r-1; E+=0.5*KS*e*e; g=KS*e*d/r; G[i]+=g; G[j]-=g
    for Q in nei:
        for i in range(NB):
            d=P[i][None]-Q; r=np.linalg.norm(d,axis=1)
            m=r<2
            if m.any():
                e=1-r[m]/2; E+=0.5*KC*(e**2).sum()
                g=-(KC*e/(2*r[m]))[:,None]*d[m]; G[i]+=g.sum(0)
    return E,G.ravel()
def meb(P):
    P=[np.array(p) for p in P]; best=None
    for m in range(1,5):
        for S in itertools.combinations(range(len(P)),m):
            Q=[P[i] for i in S]
            if m==1: c=Q[0]
            else:
                V=np.array([q-Q[0] for q in Q[1:]]); Gm=V@V.T
                try: lam=np.linalg.solve(2*Gm,np.array([(q-Q[0])@(q-Q[0]) for q in Q[1:]]))
                except np.linalg.LinAlgError: continue
                c=Q[0]+lam@V
            r=max(np.linalg.norm(c-p) for p in Q)
            if all(np.linalg.norm(c-p)<=r+1e-9 for p in P) and (best is None or r<best): best=r
    return best
def fifths(P): return [1-meb(P[k:k+4]) for k in range(NB-3)]
def struts(P):
    return {k:[np.linalg.norm(P[i]-P[i+k]) for i in range(NB-k)] for k in (1,2,3)}
NEI_N=None
def run(D):
    nei=[helix(D*math.cos(a*math.pi/3),D*math.sin(a*math.pi/3),NEI_N) for a in range(6)]
    x0=helix(); res=minimize(lambda v:energy(v,nei),x0.ravel(),jac=True,method='L-BFGS-B',options={'maxiter':20000,'ftol':1e-24,'gtol':1e-12})
    return x0,res.x.reshape(NB,3)
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: NEI_N=int(sys.argv[1]); print('neighbour chains of',NEI_N,'balls')
    # R1
    x0,x=run(10.0); f=fifths(x)
    print('R1 max disp',abs(x-x0).max(),'fifths',[round(a,4) for a in f])
    ok1=abs(x-x0).max()<1e-6 and all(abs(a-0.3876)<0.001 for a in f); print('R1','PASS' if ok1 else 'FAIL')
    for D in (2.5,2.0,1.5,1.2):
        x0,x=run(D); f=fifths(x); s=struts(x)
        mean={k:np.mean(v) for k,v in s.items()}; spread=(max(mean.values())-min(mean.values()))/np.mean(list(mean.values()))
        print('D',D,'displacement max %.3f'%abs(x-x0).max(),'strut class means',{k:round(v,4) for k,v in mean.items()},'spread %.3f'%spread,'fifths',[round(a,3) for a in f])
        if D==1.5:
            print('R2','PASS' if spread<0.05 else 'FAIL', 'spread',round(spread,4))
            print('R3','PASS' if all(0.2<a<0.3876 for a in f) else 'FAIL')
            print('R4','PASS' if max(f[1:5])-min(f[1:5])<0.01 else 'FAIL', 'interior range',round(max(f[1:5])-min(f[1:5]),4))
