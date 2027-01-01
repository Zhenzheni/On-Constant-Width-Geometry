"""Never-zero field test. See preregistrations/prereg_never_zero_field_2027-01-01.md"""
import math,numpy as np
TH=math.acos(-2/3); R=3*math.sqrt(3)/10; H=1/math.sqrt(10)
def balls(n): return np.array([[R*math.cos(i*TH),R*math.sin(i*TH),i*H] for i in range(n)])
def exits(c,u,B):
    w=c-B  # (4,3)
    wu=np.einsum('kj,nj->nk',w,u); disc=wu**2-(w**2).sum(1)[None,:]+1
    return -wu+np.sqrt(np.maximum(disc,0))
def fparent(P,B4):
    c=B4.mean(0); v=P-c; t=np.linalg.norm(v,axis=1); u=v/np.maximum(t,1e-12)[:,None]
    ex=exits(c,u,B4); rh=ex.min(1); rm=ex.max(1)
    f=np.where(t<=rh,1.0,np.where(t<rm,(rm-t)/np.maximum(rm-rh,1e-12),0.0)); return f
def Ffield(P,N):
    B=balls(N+3); return sum(fparent(P,B[i:i+4]) for i in range(N))
def sample(N,rho,nr=40,nz=30,nphi=48):
    B=balls(N+3); zmin,zmax=B[:,2].min(),B[:,2].max(); span=zmax-zmin
    z=np.linspace(zmin+span/3,zmax-span/3,nz) if N>1 else np.linspace(B[:,2].mean()-0.15,B[:,2].mean()+0.15,nz)
    r=np.linspace(0,rho,nr); ph=np.linspace(0,2*math.pi,nphi,endpoint=False)
    Z,Rr,Ph=np.meshgrid(z,r,ph,indexing='ij'); return np.c_[(Rr*np.cos(Ph)).ravel(),(Rr*np.sin(Ph)).ravel(),Z.ravel()]
out={}
for N in (1,3,6,10):
    mins=[];rs=np.round(np.arange(0.05,2.0001,0.05),2)
    for rho in rs: mins.append(Ffield(sample(N,rho),N).min())
    mins=np.array(mins); idx=np.where(mins<0.05)[0]; rstar=rs[idx[0]] if len(idx) else None
    m08=Ffield(sample(N,0.8),N).min(); out[N]=(rstar,m08)
    print('N=%2d  min F in cylinder rho=0.8: %.3f   rho* (first rho with min F<0.05): %s   min F at rho=1.0: %.3f, 1.2: %.3f'%(N,m08,rstar,mins[rs==1.0][0],mins[rs==1.2][0]))
p1=all(out[N][1]>0.05 for N in (3,6,10)); print('P1','HIT' if p1 else 'MISS')
p2=out[6][0] is not None and out[1][0] is not None and out[6][0]>=out[1][0]+0.05-1e-9; print('P2','HIT' if p2 else 'MISS', 'rho*(1)=',out[1][0],'rho*(6)=',out[6][0])
