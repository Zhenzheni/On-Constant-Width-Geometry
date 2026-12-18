"""Soap-bubble (Plateau) angles in the four-ball parent. Unit balls, centres a distance d apart."""
import numpy as np
def crease(d):                      # angle between two sphere surfaces where they cross
    g=np.degrees(np.arccos((2-d*d)/2)); return g,180-g   # (single-ball wedge, wedge outside both = wedge inside both)
for d in (1.0,2**.5,3**.5):
    g,o=crease(d); print(f"centre spacing {d:.4f} s: wedge outside both balls {o:.1f} deg, inside both {o:.1f}, inside one only {g:.1f}")
# flat wall on the bisector plane meets the cap of the sphere at what interior angle? (centres at +-d/2 from the wall)
for d in (1.0,2**.5):
    h=d/2; P=np.array([h,np.sqrt(1-h*h)]); wall=np.array([0,-1.0]); tang=np.array([-P[1],P[0]]); tang=tang if tang[0]<0 else -tang
    print(f"d={d:.4f}: interior angle between flat wall and cap = {np.degrees(np.arccos(wall@tang)):.2f} deg")
V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
u=-V/np.linalg.norm(V,axis=1)[:,None]
print("angle between the four Plateau borders at the centroid:",round(np.degrees(np.arccos(u[0]@u[1])),2),"deg (tetrahedral angle 109.47)")
