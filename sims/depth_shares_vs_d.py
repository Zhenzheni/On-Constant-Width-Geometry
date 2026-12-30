import numpy as np
rng=np.random.default_rng(11)
def tet(d):
    V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float); V/=np.linalg.norm(V[0]-V[1]); V*=d; return V-V.mean(0)
M=6_000_000
print('d (s) | depth4 | depth2+3 | depth1   (shares of the union volume)')
for d in (0.8,0.9,1.0,1.2003,1.4142):
    V=tet(d); q=rng.uniform(-2.2,2.2,(M,3))
    k=sum((np.linalg.norm(q-v,axis=1)<1).astype(int) for v in V)
    u=(k>=1).sum()
    print('%.4f | %.3f | %.3f | %.3f'%(d,(k==4).sum()/u,((k==2)|(k==3)).sum()/u,(k==1).sum()/u))
print('commonly quoted LCDM: 0.049 | 0.268 (dark matter) | 0.683 (dark energy)')
