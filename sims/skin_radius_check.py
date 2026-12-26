import numpy as np
rng=np.random.default_rng(0)
V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float); V=V/np.linalg.norm(V[0]-V[1])  # edge 1
c0=V.mean(0); V-=c0
N=4_000_000; s=0.8414
pts=[]
for i in range(4):
    u=rng.normal(size=(N,3)); u/=np.linalg.norm(u,axis=1)[:,None]; p=V[i]+u
    inside=np.zeros(N,bool)
    for j in range(4):
        if j!=i: inside|=np.linalg.norm(p-V[j],axis=1)<1
    pts.append(p[inside])
P=np.vstack(pts); r=np.linalg.norm(P,axis=1)
print('skin sheet fraction of ball surface',len(P)/(4*N))
print('sheets: mean r %.4f rms %.4f min %.4f max %.4f'%(r.mean(),np.sqrt((r**2).mean()),r.min(),r.max()))
print('in fm: rms %.4f max %.4f'%(np.sqrt((r**2).mean())*s,r.max()*s))
# shell reading: points inside >=1 ball region between heart and union? skin region = depth 1..3 (inside some but not all four balls AND..) approximated: volume where depth in {2,3}
M=6_000_000; q=rng.uniform(-1.7,1.7,(M,3)); d=np.zeros(M,int)
for j in range(4): d+=(np.linalg.norm(q-V[j],axis=1)<1)
sh=(d>=2)&(d<=3); rr=np.linalg.norm(q[sh],axis=1)
print('shell (depth 2-3): rms %.4f max %.4f ; fm rms %.4f'%(np.sqrt((rr**2).mean()),rr.max(),np.sqrt((rr**2).mean())*s))
