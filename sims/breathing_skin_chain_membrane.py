import numpy as np
rng=np.random.default_rng(5)
def tet(d):
    V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float); V/=np.linalg.norm(V[0]-V[1]); V*=d; return V-V.mean(0)
def sheets(V,N=600000):
    n=len(V); buried=0; tot=0
    for i in range(n):
        u=rng.normal(size=(N,3)); u/=np.linalg.norm(u,axis=1)[:,None]; p=V[i]+u
        ins=np.zeros(N,bool)
        for j in range(n):
            if j!=i: ins|=np.linalg.norm(p-V[j],axis=1)<1
        buried+=ins.sum(); tot+=N
    return buried/tot
print('single parent, breathing: edge d (in s) -> skin sheet fraction, exposed (membrane) fraction')
for d in (1.0,1.2003,1.4142,1.5):
    f=sheets(tet(d)); print('  d=%.4f  skin %.3f  membrane %.3f'%(d,f,1-f))
th=np.arccos(-2/3); r=3*np.sqrt(3)/10; h=1/np.sqrt(10)
P=lambda k: np.array([r*np.cos(k*th),r*np.sin(k*th),k*h])
print('chain of N parents (N+3 balls): exposed fraction of ball surface')
for N in (1,2,3,5,10,20):
    V=np.array([P(k) for k in range(N+3)]); f=sheets(V,200000); print('  N=%2d  skin %.3f  membrane %.3f'%(N,f,1-f))
