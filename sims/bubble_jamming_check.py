import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
rng=np.random.default_rng(1)
N=256; R=1.0
def energy(x,L):
    P=x.reshape(N,3)
    t=cKDTree(P%L,boxsize=L); pr=t.query_pairs(2*R,output_type='ndarray')
    if len(pr)==0: return 0.0,np.zeros_like(x),0
    d=P[pr[:,0]]-P[pr[:,1]]; d-=L*np.round(d/L); r=np.linalg.norm(d,axis=1)
    e=1-r/(2*R); E=0.5*(e**2).sum()
    g=-(e/(2*R*r))[:,None]*d   # dE/dxi
    G=np.zeros((N,3)); np.add.at(G,pr[:,0],g); np.add.at(G,pr[:,1],-g)
    return E,G.ravel(),len(pr)
def pack(phi):
    return (N*4/3*np.pi*R**3/phi)**(1/3)
x=rng.uniform(0,pack(0.5),(N,3)).ravel(); Lcur=pack(0.5)
out=[]
for phi in np.arange(0.50,0.70,0.005):
    L=pack(phi); x=x*(L/Lcur); Lcur=L
    res=minimize(lambda v:energy(v,L)[:2],x,jac=True,method='L-BFGS-B',options={'maxiter':4000,'ftol':1e-20,'gtol':1e-12})
    x=res.x; E,G,nc=energy(x,L)
    out.append((phi,E/N,nc*2/N)); print(round(phi,3),'E/N=%.3e'%(E/N),'z=%.2f'%(nc*2/N),flush=True)
