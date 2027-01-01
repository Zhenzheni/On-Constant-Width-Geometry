"""Never-zero field with profile C (depth/4). See preregistrations/prereg_never_zero_C_2027-01-01.md"""
import math,numpy as np
TH=math.acos(-2/3); R=3*math.sqrt(3)/10; H=1/math.sqrt(10)
def balls(n): return np.array([[R*math.cos(i*TH),R*math.sin(i*TH),i*H] for i in range(n)])
def Ffield(P,N):
    B=balls(N+3); F=np.zeros(len(P))
    for i in range(N):
        d=np.zeros(len(P))
        for k in range(4): d+= (np.linalg.norm(P-B[i+k],axis=1)<=1.0)
        F+=d/4
    return F
def sample(N,rho,nr=40,nz=30,nphi=48):
    B=balls(N+3); zmin,zmax=B[:,2].min(),B[:,2].max(); span=zmax-zmin
    z=np.linspace(zmin+span/3,zmax-span/3,nz) if N>1 else np.linspace(B[:,2].mean()-0.15,B[:,2].mean()+0.15,nz)
    r=np.linspace(0,rho,nr); ph=np.linspace(0,2*math.pi,nphi,endpoint=False)
    Z,Rr,Ph=np.meshgrid(z,r,ph,indexing='ij'); return np.c_[(Rr*np.cos(Ph)).ravel(),(Rr*np.sin(Ph)).ravel(),Z.ravel()]
out={}; rs=np.round(np.arange(0.05,2.0001,0.05),2)
for N in (1,3,6,10):
    mins=np.array([Ffield(sample(N,rho),N).min() for rho in rs]); idx=np.where(mins<0.05)[0]; rstar=rs[idx[0]] if len(idx) else None
    m08=mins[rs==0.8][0]; out[N]=(rstar,m08)
    print('N=%2d  min F at rho=0.8: %.3f   rho*: %s   min F at rho=1.0: %.3f, 1.2: %.3f'%(N,m08,rstar,mins[rs==1.0][0],mins[rs==1.2][0]))
# mean field by rho (shell means) for N=1,6
for N in (1,6):
    P=sample(N,1.4,nr=56); rr=np.hypot(P[:,0],P[:,1]); F=Ffield(P,N)
    print('N=%d mean F in rho bands:'%N,[ (lo,round(F[(rr>=lo)&(rr<lo+0.2)].mean(),3)) for lo in np.arange(0,1.4,0.2).round(1)])
print('P1','HIT' if all(out[N][1]>0.05 for N in (3,6,10)) else 'MISS')
print('P2','HIT' if out[6][0] is not None and out[1][0] is not None and out[6][0]>=out[1][0]+0.05-1e-9 else 'MISS','rho*(1)=',out[1][0],'rho*(6)=',out[6][0])
print('P3','HIT' if out[1][1]>=0.25-1e-9 else 'MISS')
