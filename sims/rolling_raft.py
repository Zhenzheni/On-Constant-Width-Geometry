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
fixed=(rowof==0)|(rowof==rows-1); free=~fixed; top=rowof==rows-1
def balls(cen,rv):
    R=Rot.from_rotvec(rv); B=R.apply(np.tile(T,(NC,1)).reshape(NC,4,3).reshape(-1,3)) if False else np.stack([R.apply(T[k]) for k in range(4)],axis=1)  # NC,4,3
    B[:,:,0]+=cen[:,0:1]; B[:,:,1]+=cen[:,1:2]; return B
def energy(cen,rv):
    B=balls(cen,rv).reshape(-1,3); body=np.repeat(np.arange(NC),4)
    dd=B[:,None,:]-B[None,:,:]; dd[:,:,0]-=L*np.round(dd[:,:,0]/L); r=np.linalg.norm(dd,axis=2)
    m=(r<2)&(body[:,None]<body[None,:]); e=np.where(m,1-r/2,0); return 0.5*KC*(e**2).sum()
def unpack(v,u):
    cen=cen0.copy(); rv=rv0.copy(); n=free.sum()
    cen[free]=v[:2*n].reshape(n,2); rv[free]=v[2*n:].reshape(n,3); cen[top,0]+=u; return cen,rv
def f(v,u): return energy(*unpack(v,u))
n=free.sum(); v=np.r_[cen0[free].ravel(),rv0[free].ravel()]; out=[]
for u in np.arange(0,2.2+1e-9,0.1):
    res=minimize(f,v,args=(u,),method='L-BFGS-B',options={'maxiter':400,'ftol':1e-14,'gtol':1e-8}); v=res.x
    cen,rv=unpack(v,u); Xr=[(cen[rowof==j,0]-cen0[rowof==j,0]).mean() for j in range(rows)]
    out.append((u,np.diff(Xr),res.fun))
    if round(u*10)%5==0 or abs(u-2.2)<1e-9: print('u %.2f jumps %s E %.4f'%(u,np.round(out[-1][1],3),res.fun),flush=True)
u,dU,E1=out[-1]; E0=out[0][2]
B=balls(cen,rv); cont=[];
for j in range(rows-1):
    A=B[rowof==j].reshape(-1,3); C=B[rowof==j+1].reshape(-1,3)
    q=A[:,None,:]-C[None,:,:]; q[:,:,0]-=L*np.round(q[:,:,0]/L); r=np.linalg.norm(q,axis=2); cont.append(int((r<2).sum()))
print('d=%g FINAL u=%.2f jump shares %s max %.3f interface %d'%(d,u,np.round(dU/u,3),dU.max()/u,dU.argmax()))
print('contacts per interface',cont,'E0 %.4f E1 %.4f change %.1f%%'%(E0,E1,100*(E1-E0)/max(E0,1e-12)))
valid=all(c>0 for c in cont) and abs(E1-E0)/max(E0,1e-12)>0.10
print('VALID' if valid else 'NOT VALID')
# rotation per body
ang=np.array([np.linalg.norm((Rot.from_rotvec(rv[k])*Rot.from_rotvec(rv0[k]).inv()).as_rotvec()) for k in range(NC)])
jj=dU.argmax(); adj=[jj,jj+1]
inside=free&np.isin(rowof,adj); outside=free&~np.isin(rowof,adj)
print('mean rotation (deg) adjacent rows %.2f, other %.2f'%(np.degrees(ang[inside].mean()),np.degrees(ang[outside].mean()) if outside.any() else float('nan')))
# P3 vertex-facing share
def vshare(j):
    bi=np.where(rowof==j)[0]; bj=np.where(rowof==j+1)[0]; tot=0; vf=0
    for a in bi:
        for b in bj:
            for ka in range(4):
                for kb in range(4):
                    pa=B[a,ka]; pb=B[b,kb]; q=pa-pb; q[0]-=L*round(q[0]/L); r=np.linalg.norm(q)
                    if r<2:
                        tot+=1
                        # vertex of body a points at b if its offset from centroid is within 35deg of direction to ball b
                        ca=np.array([cen[a,0],cen[a,1],0]); w=pa-ca; w2=-q  # direction from pa to pb
                        c=w@w2/np.linalg.norm(w)/np.linalg.norm(w2); vf+= c>math.cos(math.radians(35))
    return vf/tot if tot else float('nan'),tot
sh=[vshare(j) for j in range(rows-1)]
print('vertex-facing share per interface',[(round(s,3),t) for s,t in sh])
if valid:
    print('P1','HIT' if dU.max()/u>=0.5 else 'MISS')
    print('P2','HIT' if outside.any() and ang[inside].mean()>ang[outside].mean() else 'MISS')
    oth=[s for k,(s,t) in enumerate(sh) if k!=jj and t>0]
    print('P3','HIT' if sh[jj][1]>0 and oth and sh[jj][0]>np.mean(oth) else 'MISS')
