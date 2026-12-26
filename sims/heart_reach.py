import numpy as np
from scipy.optimize import minimize
th=np.arccos(-2/3); r=3*np.sqrt(3)/10; h=1/np.sqrt(10)
P=lambda k: np.array([r*np.cos(k*th),r*np.sin(k*th),k*h])
def meb(pts):
    f=lambda c: np.max(np.linalg.norm(pts-c,axis=1))
    best=min((minimize(f,pts.mean(0)+np.random.default_rng(i).normal(size=3)*.05,method='Nelder-Mead',options=dict(xatol=1e-12,fatol=1e-14,maxiter=20000)) for i in range(4)),key=lambda o:o.fun)
    return best.fun
for m in range(4,16):
    R=meb(np.array([P(k) for k in range(m)]))
    print('order %2d (hearts %2d parents apart): R_meb %.4f  fifth-type sphere radius 1-R = %.4f  %s'%(m,m-4,R,1-R,'overlap exists' if R<1 else 'EMPTY'))
