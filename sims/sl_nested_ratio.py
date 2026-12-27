import numpy as np
from scipy.optimize import minimize
th=np.arccos(-2/3); r=3*np.sqrt(3)/10; h=1/np.sqrt(10)
P=lambda k: np.array([r*np.cos(k*th),r*np.sin(k*th),k*h])
def rad(m):
    pts=np.array([P(k) for k in range(m)]); f=lambda c: np.max(np.linalg.norm(pts-c,axis=1))
    o=min((minimize(f,pts.mean(0)+np.random.default_rng(i).normal(size=3)*.05,method='Nelder-Mead',options=dict(xatol=1e-14,fatol=1e-15,maxiter=40000)) for i in range(20)),key=lambda o:o.fun)
    return 1-o.fun
rs=[(m,rad(m)) for m in range(4,10)]
for m,x in rs: print('order',m,'radius %.5f'%x,'nonempty' if x>0 else 'EMPTY')
last=[x for m,x in rs if x>0][-1]
print('model R_max/R_min = 1/%.5f = %.1f'%(last,1/last))
real=45/0.5; print('real ~%.0f ; window 20%%: %.0f to %.0f ; ratio model/real %.2f'%(real,0.8*real,1.2*real,1/last/real))
