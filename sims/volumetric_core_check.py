"""Check the shells in sims/full_structure_volumetric.html against the 16 helix vertices stored in the same file.
Run from the repo root:  python3 -I sims/volumetric_core_check.py"""
import json, numpy as np
from scipy.spatial import cKDTree
t=open("sims/full_structure_volumetric.html").read().split("\n")
line=[l for l in t if "window.SDATA=" in l][0]
s=line[line.index("SDATA=")+6:].rstrip(); s=s[:-9] if s.endswith("</script>") else s
D=json.loads(s.rstrip().rstrip(";"))
V=np.array(D["vertices"]); T=cKDTree(V); R=D["const"]["R"]
print(f"{len(V)} helix vertices at radius {np.hypot(V[:,0],V[:,2]).mean():.4f} (R = 3*sqrt(3)/10 = {3*np.sqrt(3)/10:.4f})")
print("\nMesh shells of one helix segment: largest distance from the axis, and overlap depth at the mesh vertices")
for sh in D["bundle"]["shells"]:
    v=np.array(sh["mesh"]["v"]).reshape(-1,3); r=np.hypot(v[:,0],v[:,2])
    d=np.array([len(a) for a in T.query_ball_point(v,1.0+1e-9)])
    print(f"  {sh['name']:5s} radial max {r.max():.4f}   depth at mesh vertices {dict(zip(*[a.tolist() for a in np.unique(d,return_counts=True)]))}")
print("\nSame 16 balls, fine grid (0.012): largest distance from the axis of the region of overlap depth >= k")
dx=0.012; g=np.arange(-1,1.0001,dx); X,Y,Z=np.meshgrid(g,g,g,indexing='ij'); P=np.c_[X.ravel(),Y.ravel(),Z.ravel()]
dep=np.array([len(a) for a in T.query_ball_point(P,1.0)]).reshape(X.shape); r=np.hypot(X,Z)
for k in range(3,8): print(f"  depth >= {k}: {r[dep>=k].max():.4f}" if (dep>=k).any() else f"  depth >= {k}: none")
