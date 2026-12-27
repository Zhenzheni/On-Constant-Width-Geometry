import numpy as np
rng=np.random.default_rng(3)
V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float); V/=np.linalg.norm(V[0]-V[1]); V-=V.mean(0)
M=8_000_000; q=rng.uniform(-1.6,1.6,(M,3)); box=3.2**3
d=sum((np.linalg.norm(q-v,axis=1)<1).astype(int) for v in V)
vol=lambda m: m.mean()*box
Vu=vol(d>=1); Vh=vol(d==4)
print('union volume %.4f s^3 ; heart (depth 4) %.4f s^3 ; ratio heart/union %.4f'%(Vu,Vh,Vh/Vu))
for k in (1,2,3,4): print(' depth',k,'volume %.4f fraction of union %.4f'%(vol(d==k),vol(d==k)/Vu))
print('single ball volume %.4f ; union/ball %.4f'%(4*np.pi/3,Vu/(4*np.pi/3)))
print('equal-volume sphere radius of union %.4f s ; of heart %.4f s'%((3*Vu/4/np.pi)**(1/3),(3*Vh/4/np.pi)**(1/3)))
print('two-sphere crease: normals angle 60 deg, interior wedge 120 deg (d=s)')
