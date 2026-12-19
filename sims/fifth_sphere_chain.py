"""Fifth spheres along the BC helix (unit balls on every vertex, s = 1).
Run: python3 -I sims/fifth_sphere_chain.py
Prints the centroid-path radius, centre distances between fifth spheres k parents apart,
whether they overlap, and how many fifth spheres contain each point of the axis."""
import numpy as np
th=np.arccos(-2/3); R=3*np.sqrt(3)/10; H=1/np.sqrt(10); r5=1-np.sqrt(6)/4
P=np.array([[R*np.cos(k*th),k*H,R*np.sin(k*th)] for k in range(40)])
C=np.array([P[k:k+4].mean(0) for k in range(37)])      # centroid of each parent = fifth-sphere centre
print('fifth-sphere radius',round(r5,4),' centroid-path radius',round(float(np.hypot(C[0,0],C[0,2])),4))
for j in range(1,7):
    d=float(np.linalg.norm(C[j]-C[0]))
    print('parents apart',j,' centre distance',round(d,4),' overlap' if d<2*r5 else ' apart')
ys=np.linspace(C[10][1],C[25][1],3000)
cnt=[sum(np.hypot(c[0],c[2])**2+(y-c[1])**2<r5**2 for c in C) for y in ys]
print('fifth spheres containing an axis point: min',min(cnt),' max',max(cnt))
