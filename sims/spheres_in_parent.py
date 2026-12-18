"""Spheres inside a single parent (regular tetrahedron of edge s=1, four unit balls at its vertices).
Heart = overlap of all four balls. Union = the four balls together (membrane = its outer edge)."""
import numpy as np, itertools
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
s3,s2,s6=np.sqrt(3),np.sqrt(2),np.sqrt(6)
V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/(2*s2)   # edge 1, centroid at origin
R=s6/4
assert abs(np.linalg.norm(V[0])-R)<1e-12 and abs(np.linalg.norm(V[0]-V[1])-1)<1e-12
rin=s6/12; rmid=1/(2*s2)

# ---- A. radial profile from the centroid ------------------------------------------------
rng=np.random.default_rng(0)
U=rng.normal(size=(400000,3)); U/=np.linalg.norm(U,axis=1)[:,None]
def reach(U):                      # per-ball distance along U to that ball's surface
    pu=U@V.T                       # (N,4)
    return pu+np.sqrt(pu**2-R**2+1)
rh=reach(U).min(1); ru=reach(U).max(1)
print("A. radial profile from the centroid (s=1)")
print(f"  heart boundary: min {rh.min():.5f}  max {rh.max():.5f}")
print(f"  union boundary: min {ru.min():.5f}  max {ru.max():.5f}")
def at(dirv):
    d=np.array(dirv,float); d/=np.linalg.norm(d); r=reach(d[None,:])[0]; return r.min(),r.max()
vert=V[0]; face=-V[0]; edge=V[0]+V[1]
for name,d in (("vertex dir",vert),("face-centre dir",face),("edge-midpoint dir",edge)):
    a,b=at(d); print(f"  {name:18s} heart {a:.5f}  union {b:.5f}")
print("  closed forms: heart face 1-sqrt6/4 =",1-R," heart edge-arc sqrt3/2-sqrt2/4 =",s3/2-s2/4,
      " heart vertex sqrt6/4 =",R," union face 5sqrt6/12 =",5*s6/12)

# ---- B. spheres touching 4 of the 8 surfaces (4 balls, 4 face planes) --------------------
# plane j = face opposite vertex j; inward unit normal points toward vertex j
Nrm=V/np.linalg.norm(V,axis=1)[:,None]                 # toward vertex j
Qp=-V/3.0                                              # a point on face j (its centroid) : face centroid = -V[j]/3
def cons(x,r):
    f=[1-np.linalg.norm(x-V[i])-r for i in range(4)]                       # inside ball i, >=0
    f+=[Nrm[j]@(x-Qp[j])-r for j in range(4)]                              # inside face plane j, >=0
    return np.array(f)
sols=[]
for sub in itertools.combinations(range(8),4):
    for _ in range(15):
        x0=np.r_[rng.uniform(-.7,.7,3),rng.uniform(0.01,.5)]
        res=least_squares(lambda p:cons(p[:3],p[3])[list(sub)],x0,xtol=1e-14,ftol=1e-14,gtol=1e-14)
        if res.cost<1e-24 and res.x[3]>1e-6:
            f=cons(res.x[:3],res.x[3])
            if (f>-1e-9).all():
                key=tuple(np.round(np.r_[res.x[:3],res.x[3]],6))
                if key not in [k for k,_ in sols]: sols.append((key,sub))
print("\nB. spheres inside heart AND inside the flat tetrahedron touching 4 of the 8 surfaces (balls 0-3, faces 4-7)")
for k,sub in sols: print("  radius %.5f centre %s touches %s"%(k[3],np.round(k[:3],4),sub))
if not sols: print("  none")
# depth inside the heart at special points
def hdepth(x): return min(1-np.linalg.norm(x-V[i]) for i in range(4))
F=-V[0]/3; E=(V[0]+V[1])/2
print("\n  depth (largest sphere inside the heart centred there):")
print(f"    centroid {hdepth(np.zeros(3)):.5f} | face centre {hdepth(F):.5f} (=1-sqrt(3)/... face) | edge midpoint {hdepth(E):.5f}")
print(f"    sqrt3/2... check: face centre = 1 - |F-V0| = {1-np.linalg.norm(F-V[0]):.5f}; edge midpoint = 1-sqrt3/2 = {1-s3/2:.5f}")

# ---- C. biggest sphere inside the whole union (four balls) --------------------------------
M=300000; pts=[]
for i in range(4):
    k=np.arange(M)+.5; ph=np.arccos(1-2*k/M); th=np.pi*(1+5**.5)*k
    Sx=np.c_[np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)]+V[i]
    keep=np.ones(M,bool)
    for j in range(4):
        if j!=i: keep&=np.linalg.norm(Sx-V[j],axis=1)>1+1e-9
    pts.append(Sx[keep])
B=np.vstack(pts); T=cKDTree(B)
g=np.arange(-1.25,1.2501,0.025); X,Y,Z=np.meshgrid(g,g,g,indexing='ij'); G=np.c_[X.ravel(),Y.ravel(),Z.ravel()]
ins=(np.linalg.norm(G[:,None,:]-V[None],axis=2)<=1).any(1)
d=np.zeros(len(G)); d[ins],_=T.query(G[ins]); i=d.argmax()
print("\nC. largest sphere inside the union of the four balls (sampled)")
print(f"  radius {d[i]:.4f}  centre {np.round(G[i],3)}  (analytic guess at centroid: {min(ru.min(),1e9):.4f})")
# local maxima of the distance field
D=d.reshape(X.shape); from scipy import ndimage as ndi
mx=(D==ndi.maximum_filter(D,size=7))&(D>0.2)
print("  local maxima of distance-to-membrane (radius, centre):")
for a,b,c in zip(*np.nonzero(mx)): print(f"    {D[a,b,c]:.4f} at ({g[a]:+.3f},{g[b]:+.3f},{g[c]:+.3f})")

# ---- D. layer volumes (depth = number of balls containing the point) ----------------------
dep=np.zeros(0,int)
for _ in range(6):
    P=rng.uniform(-1.7,1.7,(500_000,3)); dep=np.r_[dep,(np.linalg.norm(P[:,None,:]-V[None],axis=2)<=1).sum(1)]
Vb=3.4**3
print("\nD. volumes by overlap depth (s^3), sampled")
for k in (4,3,2,1): print(f"   depth {k}: {(dep==k).mean()*Vb:.4f}")
print(f"   union {(dep>=1).mean()*Vb:.4f} ; flat tetrahedron {1/(6*s2):.4f}")
