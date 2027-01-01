"""Bulk rolling raft, long drive. See preregistrations/prereg_bulk_raft_long_2027-01-01.md"""
import sys,math,numpy as np,jax,jax.numpy as jnp
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Rot
jax.config.update('jax_enable_x64',True)
d=float(sys.argv[1]); seed=int(sys.argv[2])
KC=1.0; D=2.2; rows,cols=8,6; L=cols*D; NC=rows*cols
rho=math.sqrt(6)/4*d
T=jnp.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/math.sqrt(3)*rho
cen0=np.array([(D*(i+0.5*(j%2)),D*j*math.sqrt(3)/2) for j in range(rows) for i in range(cols)]); rowof=np.repeat(np.arange(rows),cols)
rv0=Rot.random(NC,random_state=seed).as_rotvec()
bot=rowof==0; top=rowof==rows-1; midm=~(bot|top); nm=int(midm.sum()); nt=int(top.sum())
iu=np.triu_indices(4*NC,1); body=jnp.repeat(jnp.arange(NC),4)
mask=jnp.array(body[iu[0]]!=body[iu[1]]); I=jnp.array(iu[0]); J=jnp.array(iu[1])
def rot(rv):
    th=jnp.sqrt((rv**2).sum(-1)+1e-30)[:,None]; k=rv/th; c=jnp.cos(th)[...,None]; s=jnp.sin(th)[...,None]
    def app(x): # x (4,3) for each body -> (NC,4,3)
        kx=k[:,None,:]; return x[None]*c+jnp.cross(kx,x[None])*s+kx*(kx*x[None]).sum(-1,keepdims=True)*(1-c)
    return app(T)
def energy(cen,rv):
    B=rot(rv); B=B.at[:,:,0].add(cen[:,0:1]).at[:,:,1].add(cen[:,1:2]); B=B.reshape(-1,3)
    dd=B[I]-B[J]; dd=dd.at[:,0].add(-L*jnp.round(dd[:,0]/L)); r=jnp.sqrt((dd**2).sum(-1)+1e-30)
    e=jnp.where(mask&(r<2),1-r/2,0.0); return 0.5*KC*(e**2).sum()
cen0j=jnp.array(cen0); rv0j=jnp.array(rv0)
def unpack(v,u):
    cen=cen0j; rv=rv0j
    cen=cen.at[midm].set(v[:2*nm].reshape(nm,2)); rv=rv.at[midm].set(v[2*nm:5*nm].reshape(nm,3)); rv=rv.at[top].set(v[5*nm:].reshape(nt,3))
    return cen.at[top,0].add(u),rv
fg=jax.jit(jax.value_and_grad(lambda v,u: energy(*unpack(v,u))))
shiftF=jax.jit(jax.grad(lambda s,v,u: energy(unpack(v,u)[0].at[top,0].add(s),unpack(v,u)[1])))
v=np.r_[cen0[midm].ravel(),rv0[midm].ravel(),rv0[top].ravel()]; us=np.arange(0,4.4+1e-9,0.05); Fs=[]; E=[]
for u in us:
    res=minimize(lambda x:[np.asarray(a,float) for a in fg(x,u)],v,jac=True,method='L-BFGS-B',options={'maxiter':800,'ftol':1e-16,'gtol':1e-9}); v=res.x
    Fs.append(float(shiftF(0.0,v,u))); E.append(res.fun)

Fs=np.array(Fs); rm=np.maximum.accumulate(Fs); ye=np.where((Fs<0.7*rm)&(rm>=0.05))[0]
def slipint(k):
    # re-relax is costly: use final state only for the interface at the end; first-yield interface from stored centres
    return None
cen,rv=unpack(v,us[-1]); cen=np.array(cen)
Xr=[(cen[rowof==j,0]-cen0[rowof==j,0]).mean() for j in range(rows)]; dU=np.diff(Xr)
if len(ye): print('d=%g seed=%d yield at u=%.2f  yield force %.3f  final largest-jump interface %d (share %.2f)  drops>30%% count %d'%(d,seed,us[ye[0]],rm[ye[0]],dU.argmax(),dU.max()/us[-1],int((np.diff(Fs)<-0.3*np.abs(rm[:-1])).sum())))
else: print('d=%g seed=%d NO yield in window, peak force %.3f'%(d,seed,Fs.max()))
print('RESULT',d,seed,(us[ye[0]] if len(ye) else -1),(rm[ye[0]] if len(ye) else -1))
