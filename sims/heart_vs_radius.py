import numpy as np
rng=np.random.default_rng(7)
th=np.arccos(-2/3); r0=3*np.sqrt(3)/10; h=1/np.sqrt(10)
P=lambda k: np.array([r0*np.cos(k*th),r0*np.sin(k*th),k*h])
pts=np.array([P(k) for k in range(8)])
M=3_000_000
q=rng.uniform(-1.3,1.3,(M,3)); q[:,2]+= 3*h   # centre on middle of 8 points (z mid = 3.5h)
q[:,2]+=0.5*h
box=2.6**3
print('ball radius r (s) | heart of one parent (4 balls) volume | order-5 overlap (5 balls) volume')
for r in (0.65,0.8165,0.866,0.9954,1.0,1.1,1.2184):
    d=np.linalg.norm(q[:,None,:]-pts[None,:,:],axis=2)<r
    v4=d[:,0:4].all(1).mean()*box; v5=d[:,0:5].all(1).mean()*box
    print('%.4f | %.4f | %.5f'%(r,v4,v5))
