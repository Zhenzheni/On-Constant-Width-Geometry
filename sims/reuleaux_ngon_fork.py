"""Fork angle of the regular Reuleaux n-gon (n odd). Builds the circles explicitly and compares the angle between the two chords
with the formula theta_n(d) = (pi - pi/n) - 2*asin(d/2s). For n = 3 this is the fork law of the paper."""
import numpy as np
def fork(n,d):
    V=np.array([[np.cos(2*np.pi*k/n+np.pi/2),np.sin(2*np.pi*k/n+np.pi/2)] for k in range(n)])
    A=V[0]; B,C=V[(n-1)//2],V[(n+1)//2]; s=np.linalg.norm(A-B)
    def pt(cen,other):                       # point at distance d from A on circle(cen, s), on the side of `other`
        D=np.linalg.norm(A-cen); a=(D*D+d*d-s*s)/(2*D); h=np.sqrt(max(d*d-a*a,0)); e=(cen-A)/D
        m=A+a*e; nr=np.array([-e[1],e[0]]); c1,c2=m+h*nr,m-h*nr
        return c1 if np.linalg.norm(c1-other)<np.linalg.norm(c2-other) else c2
    u=(pt(B,C)-A)/d; v=(pt(C,B)-A)/d
    return np.arccos(np.clip(u@v,-1,1)),s
for n in (3,5,7,9):
    s=fork(n,1e-6)[1]; err=0
    for f in (0.05,0.3,0.6,0.9):
        d=f*s; th,_=fork(n,d); err=max(err,abs(th-((np.pi-np.pi/n)-2*np.arcsin(d/(2*s)))))
    print(f"n={n}: corner angle {np.degrees(np.pi-np.pi/n):.3f} deg (360/n would be {360/n:.3f}); max error {err:.1e} rad; arms meet at d = 2s cos(pi/2n) = {2*np.cos(np.pi/(2*n)):.4f} s")
