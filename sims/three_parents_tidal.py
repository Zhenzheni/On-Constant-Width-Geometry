import numpy as np
th=np.arccos(-2/3); r0=3*np.sqrt(3)/10; h=1/np.sqrt(10)
P=lambda k: np.array([r0*np.cos(k*th),r0*np.sin(k*th),k*h])
rng=np.random.default_rng(21)
def run(N,d,Q):
    C=np.array([P(k) for k in range(N+3)])*d; C=C-np.array([0,0,(N+2)*h*d/2])
    ins=np.stack([np.linalg.norm(Q-(c-0),axis=1)<1 for c in C])   # (balls, pts)
    hearts=[ins[j:j+4].all(0) for j in range(N)]
    land=np.any(hearts,axis=0); cover=ins.sum(0); union=cover>=1
    ov2=np.sum(hearts,axis=0)>=2
    return dict(land=land,union=union,cover=cover,hearts=hearts,ov2=ov2)
def box_for(N,dmax):
    C=np.array([P(k) for k in range(N+3)])*dmax; C=C-np.array([0,0,(N+2)*h*dmax/2])
    lo=C.min(0)-1.0; hi=C.max(0)+1.0; return lo,hi
dmax=np.sqrt(2)
for N in (1,2,3):
    lo,hi=box_for(N,dmax); M=3_000_000
    Q=rng.uniform(lo,hi,(M,3)); bv=np.prod(hi-lo)
    R={d:run(N,d,Q) for d in (1.0,1.2003,dmax)}
    print('N=%d parents (%d balls)'%(N,N+3))
    for d,r in R.items():
        U=r['union'].sum(); L=r['land'].sum()
        mid=((r['cover']>=2)&~r['land']).sum(); one=(r['cover']==1).sum()
        hv=[x.sum()/M*bv for x in r['hearts']]
        print('  d=%.4f union %.2f s3 | land %.3f | each heart %s | hearts overlapping %.3f | land/mid/depth1 shares %.1f/%.1f/%.1f %%'%(d,U/M*bv,L/M*bv,[round(x,3) for x in hv],r['ov2'].sum()/M*bv,100*L/U,100*mid/U,100*one/U))
    al=np.ones(M,bool); an=np.zeros(M,bool)
    for k in range(10):
        L=run(N,1+(dmax-1)*k/9,Q)['land']; al&=L; an|=L
    core=al.sum()/M*bv; band=(an&~al).sum()/M*bv
    print('  breath 1 to sqrt2: always-land core %.3f ; transient band %.3f'%(core,band))
