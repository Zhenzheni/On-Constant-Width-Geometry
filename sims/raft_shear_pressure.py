"""Shear of a raft of BC chains. See preregistrations/prereg_raft_shear_2026-12-31.md"""
import math,sys,numpy as np
from scipy.optimize import minimize
TH=math.acos(-2/3); R=3*math.sqrt(3)/10; H=1/math.sqrt(10); NB=9
KS=20.0; KC=float(sys.argv[1]) if len(sys.argv)>1 else 1.0; D=2.2
SQ=1.0
F=float(sys.argv[2]) if len(sys.argv)>2 else 2.0
L=cols_=4*D
rows,cols=5,4
def helix(x0,y0):
    n=np.arange(NB); return np.c_[x0+R*np.cos(n*TH),y0+R*np.sin(n*TH),(n-(NB-1)/2)*H]
C=[];rowof=[]
for j in range(rows):
    for i in range(cols):
        C.append((D*(i+0.5*(j%2)),D*j*math.sqrt(3)/2*SQ)); rowof.append(j)
NC=len(C); rowof=np.array(rowof)
X0=np.concatenate([helix(*c) for c in C])
chain=np.repeat(np.arange(NC),NB)
intra=[(c*NB+i,c*NB+j) for c in range(NC) for i in range(NB) for j in range(i+1,min(NB,i+4))]
ia=np.array([p[0] for p in intra]); ib=np.array([p[1] for p in intra])
fixed=np.isin(rowof[chain],[0,rows-1]); free=~fixed
def energy_parts(P):
    d=P[ia]-P[ib]; r=np.linalg.norm(d,axis=1); Ei=0.5*KS*((r-1)**2).sum()
    dd=P[:,None,:]-P[None,:,:]; dd[:,:,0]-=L*np.round(dd[:,:,0]/L); rr=np.linalg.norm(dd,axis=2)
    m=(rr<2)&(chain[:,None]<chain[None,:]); e=np.where(m,1-rr/2,0)
    return Ei,0.5*KC*(e**2).sum()
def fg(v,Pfull):
    P=Pfull.copy(); P[free]=v.reshape(-1,3)
    G=np.zeros_like(P)
    d=P[ia]-P[ib]; r=np.linalg.norm(d,axis=1); e=r-1; g=(KS*e/r)[:,None]*d
    np.add.at(G,ia,g); np.add.at(G,ib,-g)
    dd=P[:,None,:]-P[None,:,:]; dd[:,:,0]-=L*np.round(dd[:,:,0]/L); rr=np.linalg.norm(dd,axis=2)+np.eye(len(P))
    m=(rr<2)&(chain[:,None]!=chain[None,:]); e=np.where(m,1-rr/2,0)
    gg=-(KC*e/(2*rr))[:,:,None]*dd   # dE/dPi from pair counted once per ordered pair /2*2
    G+=gg.sum(1)
    Ei,Ec=energy_parts(P)
    return Ei+Ec,G[free].ravel()

top=(rowof[chain]==rows-1); bot=(rowof[chain]==0); free=~(top|bot)
def fgp(v,u):
    P=X0.copy(); P[free]=v[:-1].reshape(-1,3); dy=v[-1]; P[top]=X0[top]+np.array([u,dy,0])
    G=np.zeros_like(P)
    d=P[ia]-P[ib]; r=np.linalg.norm(d,axis=1); e=r-1; g=(KS*e/r)[:,None]*d
    np.add.at(G,ia,g); np.add.at(G,ib,-g)
    dd=P[:,None,:]-P[None,:,:]; dd[:,:,0]-=L*np.round(dd[:,:,0]/L); rr=np.linalg.norm(dd,axis=2)+np.eye(len(P))
    m=(rr<2)&(chain[:,None]!=chain[None,:]); e=np.where(m,1-rr/2,0)
    G+=(-(KC*e/(2*rr))[:,:,None]*dd).sum(1)
    Ei,Ec=energy_parts(P)
    return Ei+Ec+F*dy,np.r_[G[free].ravel(),G[top,1].sum()+F]
v=np.r_[X0[free].ravel(),0.0]; out=[]; Pcur=X0.copy()
us=np.arange(0,2.2+1e-9,0.1)
for u in us:
    res=minimize(fgp,v,args=(u,),jac=True,method='L-BFGS-B',options={'maxiter':8000,'ftol':1e-22,'gtol':1e-10}); v=res.x
    P=X0.copy(); P[free]=v[:-1].reshape(-1,3); P[top]=X0[top]+np.array([u,v[-1],0])
    Xr=[(P[rowof[chain]==j,0]-X0[rowof[chain]==j,0]).mean() for j in range(rows)]
    dU=np.diff(Xr); Ei,Ec=energy_parts(P); out.append((u,dU,Ei,Ec,v[-1]))
    if round(u*10)%5==0 or abs(u-2.2)<1e-9: print('u %.2f dy %.3f jumps %s  E_intra %.3f E_contact %.3f'%(u,v[-1],np.round(dU,3),Ei,Ec))
u,dU,Ei,Ec,dy=out[-1]
dev=abs(np.linalg.norm(P[ia]-P[ib],axis=1)-1).max()
cont=[]
for j in range(rows-1):
    A=P[rowof[chain]==j]; B=P[rowof[chain]==j+1]
    q=A[:,None,:]-B[None,:,:]; q[:,:,0]-=L*np.round(q[:,:,0]/L); r=np.linalg.norm(q,axis=2); cont.append(int((r<2).sum()))
E0=out[0][2]+out[0][3]+0; E1=Ei+Ec
print('FINAL u=%.2f F=%g jump shares %s  max share %.3f (interface %d)  max|bond-1| %.4f intra share %.4f'%(u,F,np.round(dU/u,3),dU.max()/u,dU.argmax(),dev,Ei/(Ei+Ec)))
print('contacts per interface',cont,' piston dy at u=0 %.3f, end %.3f'%(out[0][4],dy),' contact+intra energy u=0 %.3f end %.3f change %.1f%%'%(E0,E1,100*(E1-E0)/E0))
valid=all(c>0 for c in cont) and abs(E1-E0)/E0>0.10
print('VALID' if valid else 'NOT VALID')
if valid: print('P1','HIT' if dU.max()/u>=0.5 else 'MISS','; P2','HIT' if dev<=0.10 and Ei/(Ei+Ec)<0.10 else 'MISS')
