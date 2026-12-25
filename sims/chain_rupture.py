"""Chain relaxation with coalescence and rupture. See preregistrations/prereg_chain_rupture_2026-12-25.md"""
import math, numpy as np, itertools
from scipy.optimize import minimize
TH=math.acos(-2/3); R0=3*math.sqrt(3)/10; H=1/math.sqrt(10); NB=9
EC,ER,KP,KS=0.6,0.8,0.15,20.0
def helix(x0,y0,n):
    k=np.arange(n); return np.c_[x0+R0*np.cos(k*TH),y0+R0*np.sin(k*TH),(k-(n-1)/2)*H]
def setup(D):
    return [helix(D*math.cos(a*math.pi/3),D*math.sin(a*math.pi/3),41) for a in range(6)]
class S: pass
def energy(v,st,nei):
    P=v.reshape(NB,3); E=0; G=np.zeros_like(P)
    for i in range(NB):
        if st.dead[i]: continue
        for j in range(i+1,min(NB,i+4)):
            if st.dead[j]: continue
            d=P[i]-P[j]; r=np.linalg.norm(d); e=r-1; E+=0.5*KS*e*e; g=KS*e*d/r; G[i]+=g; G[j]-=g
    for b,Q in enumerate(nei):
        for i in range(NB):
            if st.dead[i]: continue
            d=P[i][None]-Q; r=np.linalg.norm(d,axis=1); rr=st.rad[i]+1.0
            m=(r<rr)
            for jj in np.where(m)[0]:
                if (i,b,jj) in st.coal: continue
                e=1-r[jj]/rr; E+=0.5*e*e; g=-(e/rr/ r[jj])*d[jj]; G[i]+=g
    return E,G.ravel()
def contacts(P,st,nei):
    out={}
    for b,Q in enumerate(nei):
        for i in range(NB):
            if st.dead[i]: continue
            d=np.linalg.norm(P[i][None]-Q,axis=1); rr=st.rad[i]+1.0
            for jj in np.where(d<rr)[0]: out[(i,b,jj)]=1-d[jj]/rr
    return out
def update(P,st,nei):
    changed=False
    for _ in range(4):
        c=contacts(P,st,nei); load=np.zeros(NB)
        for (i,b,jj),e in c.items(): load[i]+=max(0,e)
        for i in range(NB):
            for j in range(NB):
                if i!=j and abs(i-j)<4 and not st.dead[i] and not st.dead[j]:
                    e=max(0,1-np.linalg.norm(P[i]-P[j])/(st.rad[i]+st.rad[j])); load[i]+=max(0,e-0.5)
        for i in range(NB):
            if not st.dead[i]: st.rad[i]=0.5*st.rad[i]+0.5*max(0.2,1-KP*load[i])
    c=contacts(P,st,nei)
    for key,e in c.items():
        if e>=ER:
            st.dead[key[0]]=True; changed=True; st.events.append(('rupture',key[0],st.D)); 
    c=contacts(P,st,nei)
    for key,e in c.items():
        if EC<=e<ER and key not in st.coal and not st.dead[key[0]]:
            st.coal.add(key); changed=True; st.events.append(('coal',key[0],st.D))
    return changed
def fifth(cs,rs):
    cs=np.array(cs); x0=cs.mean(0)
    f=lambda v:v[3]
    cons=[{'type':'ineq','fun':(lambda v,i=i:v[3]*0+ -(np.linalg.norm(v[:3]-cs[i])-rs[i])+(-v[3])*0 + (-(np.linalg.norm(v[:3]-cs[i])-rs[i])) )} for i in range(len(cs))]
    # minimise t subject to |x-ci|-ri <= t  ->  t-(|x-ci|-ri) >=0
    cons=[{'type':'ineq','fun':(lambda v,i=i: v[3]-(np.linalg.norm(v[:3]-cs[i])-rs[i]))} for i in range(len(cs))]
    r=minimize(f,np.r_[x0,0.0],constraints=cons,method='SLSQP',options={'maxiter':300,'ftol':1e-12})
    return -r.x[3]
def fifths(P,st):
    out=[]
    for k in range(NB-3):
        idx=range(k,k+4)
        if any(st.dead[i] for i in idx): out.append(0.0); continue
        r=fifth(P[list(idx)],[st.rad[i] for i in idx]); out.append(max(r,0.0))
    return out
def relax(st,D,P):
    st.D=D; nei=setup(D)
    for _ in range(12):
        res=minimize(lambda v:energy(v,st,nei),P.ravel(),jac=True,method='L-BFGS-B',options={'maxiter':8000,'ftol':1e-22,'gtol':1e-11})
        P=res.x.reshape(NB,3)
        if not update(P,st,nei): break
    return P
if __name__=='__main__':
    st=S(); st.dead=[False]*NB; st.rad=[1.0]*NB; st.coal=set(); st.events=[]; st.D=2.5
    P0=helix(0,0,NB); P=P0.copy(); log=[]
    Ds=[round(2.5-0.05*i,2) for i in range(33)]
    for D in Ds+Ds[::-1][1:]:
        P=relax(st,D,P); f=fifths(P,st)
        esc=[i for i in range(NB) if not st.dead[i] and np.linalg.norm(P[i]-P0[i])>3]
        log.append((D,sum(st.dead),len(st.coal),[round(x,3) for x in f],esc))
        print(D,'dead',sum(st.dead),'coal',len(st.coal),'rad',[round(r,2) for r in st.rad],'fifths',[round(x,3) for x in f],'escaped',esc,flush=True)
    print('events',st.events[:20])
