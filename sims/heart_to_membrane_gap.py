"""Distance from a point on the heart surface to the nearest point of the membrane (outer edge of the union), by exit direction. One parent, unit balls, edge 1."""
import numpy as np, math
rng=np.random.default_rng(3)
B=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/math.sqrt(3)*math.sqrt(6)/4
def exits(u):
    w=-B; wu=u@w.T; return -wu+np.sqrt(np.maximum(wu**2-(w**2).sum(1)[None,:]+1,0))
U=rng.normal(size=(400000,3)); U/=np.linalg.norm(U,axis=1)[:,None]
ex=exits(U); rh=ex.min(1); rm=ex.max(1)
H=U*rh[:,None]; M=U*rm[:,None]
# nearest membrane point (from the sampled membrane cloud), for a subset of heart-surface points
from scipy.spatial import cKDTree
t=cKDTree(M); idx=rng.choice(len(U),20000,replace=False); d,_=t.query(H[idx])
dirs={'vertex':-B[0]/np.linalg.norm(B[0]) if False else B[0]/np.linalg.norm(B[0]),'face (opposite the vertex)':-B[0]/np.linalg.norm(B[0]),'edge':(B[0]+B[1])/np.linalg.norm(B[0]+B[1])}
print('gap (heart surface to nearest membrane point): min %.3f  max %.3f  mean %.3f'%(d.min(),d.max(),d.mean()))
for k,u in dirs.items():
    u=u[None,:]; e=exits(u); h=e.min(1)[0]; m=e.max(1)[0]; g,_=t.query(u*h)
    print('%-28s radial zone %.3f   nearest-membrane gap from the heart surface %.3f'%(k,m-h,g[0]))
# where are the largest / smallest gaps: angle to nearest vertex direction
V=B/np.linalg.norm(B,axis=1)[:,None]; ang=np.degrees(np.arccos(np.clip((U[idx]@V.T).max(1),-1,1)))
for lo,hi in [(0,15),(15,35),(35,55),(55,75),(75,110)]:
    s=(ang>=lo)&(ang<hi); print('angle to nearest vertex %3d-%3d deg: gap mean %.3f (n=%d)'%(lo,hi,d[s].mean(),s.sum()))
