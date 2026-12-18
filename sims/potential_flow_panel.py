import numpy as np
def reuleaux_rounded(w,r,N=1600):
    """Counter-clockwise boundary of a Reuleaux triangle of width w whose corners are rounded with radius r
    (offset by r of a Reuleaux of width w-2r). Points spaced evenly in arclength."""
    a=w-2*r; R=a/np.sqrt(3); al=np.radians([90,210,330]); V=R*np.c_[np.cos(al),np.sin(al)]
    segs=[]  # (centre, radius, phi0, phi1)
    for deg,kind,idx in [(0,'a',1),(60,'v',0),(120,'a',2),(180,'v',1),(240,'a',0),(300,'v',2)]:
        segs.append((V[idx],(a+r) if kind=='a' else r,np.radians(deg),np.radians(deg+60)))
    tot=sum(rad*np.pi/3 for _,rad,_,_ in segs); P=[]
    for c,rad,p0,p1 in segs:
        n=max(8,int(round(N*rad*np.pi/3/tot))); ph=p0+(p1-p0)*np.arange(n)/n
        P.append(c+rad*np.c_[np.cos(ph),np.sin(ph)])
    return np.vstack(P)
def max_speed(P,flow_angle=0.0):
    """Max surface speed / U for incompressible 2D flow past the closed body P (zero circulation), Hess-Smith source panels."""
    P=P[::-1]                                    # clockwise, so the left normal points out of the body
    Q=np.roll(P,-1,axis=0); d=Q-P; L=np.hypot(*d.T); t=d/L[:,None]; nn=np.c_[-t[:,1],t[:,0]]
    mid=(P+Q)/2; n=len(P); U=np.array([np.cos(flow_angle),np.sin(flow_angle)])
    A=np.zeros((n,n)); B=np.zeros((n,n))
    for j in range(n):
        x=mid-P[j]; xl=x@t[j]; yl=x@nn[j]
        u=np.log((xl**2+yl**2+1e-300)/((xl-L[j])**2+yl**2+1e-300))/(4*np.pi)
        v=(np.arctan2(yl,xl-L[j])-np.arctan2(yl,xl))/(2*np.pi)
        ux=u*t[j,0]+v*nn[j,0]; uy=u*t[j,1]+v*nn[j,1]
        A[:,j]=ux*nn[:,0]+uy*nn[:,1]; B[:,j]=ux*t[:,0]+uy*t[:,1]
        A[j,j]=0.5; B[j,j]=0.0
    s=np.linalg.solve(A,-(nn@U)); ut=B@s+t@U
    return np.abs(ut).max()
if __name__=='__main__':
    th=np.linspace(0,2*np.pi,800,endpoint=False)
    print('disc (exact 2):',max_speed(np.c_[np.cos(th),np.sin(th)]))
    for b in (0.5,2.0): print('ellipse b/a=%s exact %.4f:'%(b,1+b),max_speed(np.c_[np.cos(th),b*np.sin(th)]))
