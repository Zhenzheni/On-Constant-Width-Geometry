import numpy as np
rng=np.random.default_rng(1)
V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float); V/=np.linalg.norm(V,axis=1)[:,None]
def sgn(x): return np.where(x>=0,1,-1)
def E(a,b,U): return np.mean(-sgn(U@a)*sgn(U@b)*-1*-1) if False else np.mean(sgn(U@a)*(-sgn(U@b)))
def chsh(a,a2,b,b2,U): return E(a,b,U)+E(a,b2,U)+E(a2,b,U)-E(a2,b2,U)
def best(U,n=4000):
    m=0
    for _ in range(n):
        v=rng.normal(size=(4,3)); v/=np.linalg.norm(v,axis=1)[:,None]
        m=max(m,abs(chsh(*v,U)))
    return m
Ucont=rng.normal(size=(20000,3)); Ucont/=np.linalg.norm(Ucont,axis=1)[:,None]
print('continuous random orientation (classic local model): max |CHSH| ~ %.3f'%best(Ucont))
print('4 tetrahedral orientations (declared skeleton directions): max |CHSH| ~ %.3f'%best(V,20000))
print('quantum singlet limit 2*sqrt(2) = %.3f ; local bound 2'%(2*np.sqrt(2)))
