import numpy as np, scipy.fft as sf, sys
from matplotlib.path import Path
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from potential_flow_panel import reuleaux_rounded
LX,LY=96.0,60.0
def make_V(shape,dx,V0=10.0,rot=0.0,w=8.0,r=0.6,delta=0.5):
    nx,ny=int(LX/dx),int(LY/dx); x=(np.arange(nx)-nx//2)*dx; y=(np.arange(ny)-ny//2)*dx; X,Y=np.meshgrid(x,y,indexing='ij')
    if shape=='none': return X,Y,np.zeros_like(X)
    if shape=='disc':
        # equal-area disc: area of rounded Reuleaux of width 1 is 0.7271 -> radius = w*sqrt(0.7271/pi)
        R=w*np.sqrt(0.7271/np.pi); d=np.hypot(X,Y)-R
    else:
        P=reuleaux_rounded(1.0,r/w,2400)*w; c,s=np.cos(rot),np.sin(rot); P=P@np.array([[c,-s],[s,c]]).T
        pts=np.c_[X.ravel(),Y.ravel()]; ins=Path(P).contains_points(pts).reshape(X.shape)
        # distance to boundary polyline (fine points)
        from scipy.spatial import cKDTree
        dist=cKDTree(P).query(pts)[0].reshape(X.shape); d=np.where(ins,-dist,dist)
    return X,Y,V0*0.5*(1-np.tanh(d/delta))
def run(shape,v,dx=0.5,rot=0.0,tmax=100.0,dt=None,Vcache={}):
    key=(shape,dx,round(rot,6))
    if key not in Vcache: Vcache[key]=make_V(shape,dx,rot=rot)
    X,Y,V=Vcache[key]; nx,ny=V.shape
    dt=dt or 0.05*dx
    kx=2*np.pi*sf.fftfreq(nx,dx)[:,None]; ky=2*np.pi*sf.fftfreq(ny,dx)[None,:]; k2=kx**2+ky**2
    psi=np.ones((nx,ny),complex); nsteps=int(round(tmax/dt)); chk=int(round(1.0/dt)); cnt_prev=0
    maskV=(V<0.05); mk=maskV&np.roll(maskV,-1,0)&np.roll(maskV,-1,1)&np.roll(np.roll(maskV,-1,0),-1,1)
    for n in range(nsteps):
        t=n*dt; vt=v*min(1.0,t/20.0); a=min(1.0,t/5.0)
        # Strang: half potential, full linear (kinetic + advection), half potential
        psi*=np.exp(-0.5j*dt*(a*V+np.abs(psi)**2-1.0))
        psi=sf.ifft2(sf.fft2(psi)*np.exp(-1j*dt*(0.5*k2-vt*kx)))
        psi*=np.exp(-0.5j*dt*(a*V+np.abs(psi)**2-1.0))
        if (n+1)%chk==0:
            th=np.angle(psi); 
            def wd(a_,b_): return (a_-b_+np.pi)%(2*np.pi)-np.pi
            t1=np.roll(th,-1,0); t2=np.roll(t1,-1,1); t3=np.roll(th,-1,1)
            w=(wd(t1,th)+wd(t2,t1)+wd(t3,t2)+wd(th,t3))/(2*np.pi)
            rho=np.abs(psi)**2; rm=(rho+np.roll(rho,-1,0)+np.roll(np.roll(rho,-1,0),-1,1)+np.roll(rho,-1,1))/4
            cnt=int(((np.abs(np.round(w))==1)&mk&(rm<0.75)).sum())
            if cnt>=2 and cnt_prev>=2: return (n+1)*dt   # onset time
            cnt_prev=cnt
    return None
def vc(shape,dx=0.5,rot=0.0,lo=0.10,hi=0.95,step=0.01):
    L=int(round(lo/step)); H=int(round(hi/step))
    if run(shape,H*step,dx,rot) is None: return None
    if run(shape,L*step,dx,rot) is not None: return 0.0
    while H-L>1:
        M=(L+H)//2
        if run(shape,M*step,dx,rot) is None: L=M
        else: H=M
    return H*step
if __name__=='__main__':
    import time; t0=time.time()
    print('C0 none @0.9:',run('none',0.9),' disc @0.2:',run('disc',0.2),round(time.time()-t0),'s',flush=True)
