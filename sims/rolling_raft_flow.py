"""Rolling rigid parents under breathing pressure, sheared. See preregistrations/prereg_rolling_raft_2026-12-31.md"""
import sys,math,numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Rot
d=float(sys.argv[1]) if len(sys.argv)>1 else 1.2003
KC=1.0; D=2.2; rows,cols=4,4; L=cols*D
rho=math.sqrt(6)/4*d
T=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/math.sqrt(3)*rho   # tetra vertices, centroid at origin
cen0=[];rowof=[]
for j in range(rows):
    for i in range(cols): cen0.append((D*(i+0.5*(j%2)),D*j*math.sqrt(3)/2)); rowof.append(j)
cen0=np.array(cen0); rowof=np.array(rowof); NC=len(cen0)
rng=np.random.default_rng(7); rv0=Rot.random(NC,random_state=7).as_rotvec()
bot=rowof==0; top=rowof==rows-1; midm=~(bot|top)
def balls(cen,rv):
    R=Rot.from_rotvec(rv); B=R.apply(np.tile(T,(NC,1)).reshape(NC,4,3).reshape(-1,3)) if False else np.stack([R.apply(T[k]) for k in range(4)],axis=1)  # NC,4,3
    B[:,:,0]+=cen[:,0:1]; B[:,:,1]+=cen[:,1:2]; return B
def energy(cen,rv):
    B=balls(cen,rv).reshape(-1,3); body=np.repeat(np.arange(NC),4)
    dd=B[:,None,:]-B[None,:,:]; dd[:,:,0]-=L*np.round(dd[:,:,0]/L); r=np.linalg.norm(dd,axis=2)
    m=(r<2)&(body[:,None]<body[None,:]); e=np.where(m,1-r/2,0); return 0.5*KC*(e**2).sum()

def unpack(v,u):
    cen=cen0.copy(); rv=rv0.copy(); nm=midm.sum(); nt=top.sum()
    cen[midm]=v[:2*nm].reshape(nm,2); rv[midm]=v[2*nm:5*nm].reshape(nm,3); rv[top]=v[5*nm:].reshape(nt,3); cen[top,0]+=u; return cen,rv
def f(v,u): return energy(*unpack(v,u))
nm=midm.sum(); v=np.r_[cen0[midm].ravel(),rv0[midm].ravel(),rv0[top].ravel()]; out=[]
for u in np.arange(0,2.2+1e-9,0.1):
    res=minimize(f,v,args=(u,),method='L-BFGS-B',options={'maxiter':500,'ftol':1e-14,'gtol':1e-8}); v=res.x
    cen,rv=unpack(v,u); eps=1e-4; c2=cen.copy(); c2[top,0]+=eps; c3=cen.copy(); c3[top,0]-=eps
    F=(energy(c2,rv)-energy(c3,rv))/(2*eps)
    Xr=[(cen[rowof==j,0]-cen0[rowof==j,0]).mean() for j in range(rows)]
    out.append((u,np.diff(Xr),res.fun,F))
us=np.array([o[0] for o in out]); Fs=np.array([o[3] for o in out]); dU=out[-1][1]
last=us>=1.5-1e-9; Fl=Fs[last]
print('d=%g  F(u) every 2nd:'%d,np.round(Fs[::2],3))
print('last-third mean F %.4f spread %.1f%% of mean'%(Fl.mean(),100*(Fl.max()-Fl.min())/abs(Fl.mean())),' F(0)=%.4f'%Fs[0],' E0 %.3f'%out[0][2])
print('final jump shares',np.round(dU/us[-1],3),'slip interface',int(dU.argmax()))
print('RESULT',d,Fl.mean(),(Fl.max()-Fl.min())/abs(Fl.mean()),int(dU.argmax()))
