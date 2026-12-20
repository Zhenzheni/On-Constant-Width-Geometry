"""Checks B1-B6 of preregistrations/prereg_bubble_rules_2026-12-21.md.
Line-for-line port of computeBubble / fifthSolve / buildBalls in sims/sphere_lab.html (defaults ec 0.6, er 0.8, kp 0.15)."""
import math, numpy as np
TH=131.8103149; H=1/math.sqrt(10)
def build(q,N=6,order=1):
    th=math.radians(TH); den=2*(1-math.cos(th)); R=math.sqrt((1-H*H)/den); nb=N+3
    B=[[q*R*math.cos(k*th),q*k*H,q*R*math.sin(k*th)] for k in range(nb)]
    my=sum(b[1] for b in B)/nb
    for b in B: b[1]-=my
    return np.array(B)
def fifth(cs,rs,IT=6000):
    x=cs.mean(0); f=lambda p:max((np.linalg.norm(p-cs[i])-rs[i],i) for i in range(len(cs)))
    best=x.copy(); bv=f(x)[0]
    for it in range(IT):
        v,k=f(x)
        if v<bv: bv=v;best=x.copy()
        d=x-cs[k]; l=np.linalg.norm(d) or 1
        x=x-0.05/math.sqrt(it+1)*d/l
    return -bv
def bubble(B,ec=0.6,er=0.8,kp=0.15,IT=6000):
    nb=len(B); er=max(er,ec+0.01); dead=[False]*nb; rad=[1.0]*nb
    D=np.linalg.norm(B[:,None]-B[None],axis=2)
    for it in range(6):
        eps=np.zeros((nb,nb)); strain=[0.0]*nb
        for i in range(nb):
            for j in range(i+1,nb):
                e=max(0,1-D[i,j]/(rad[i]+rad[j])); eps[i,j]=eps[j,i]=e
                if e>0: strain[i]+=e; strain[j]+=e
        nr=[1.0]*nb
        for i in range(nb):
            for j in range(i+1,nb):
                e=eps[i,j]
                if e<=0 or dead[i] or dead[j]: continue
                rest=0.5 if (j-i)<4 else 0.0
                x=max(0,e-rest)*kp; nr[i]-=x; nr[j]-=x
        for i in range(nb): rad[i]=0.5*rad[i]+0.5*max(0.2,nr[i])
        for i in range(nb):
            for j in range(i+1,nb):
                if eps[i,j]>=er:
                    v=i if strain[i]>=strain[j] else j; dead[v]=True
    fifths=[]
    for k in range(nb-3):
        idx=[k,k+1,k+2,k+3]
        if any(dead[i] for i in idx): fifths.append(('lost','ruptured')); continue
        r=fifth(B[idx],[rad[i] for i in idx],IT)
        fifths.append(('lost','none') if r<0.01 else ('ok',r))
    return rad,dead,fifths
out=[]
def rpt(n,ok,msg): out.append((n,ok,msg)); print(n,'PASS' if ok else 'FAIL',msg)
qs=[round(1.9-0.05*i,2) for i in range(33)]
# B1
bad=[];
for q in qs:
    rad,dead,f=bubble(build(q),kp=0.0)
    if not any(dead):
        for t in f:
            if t[0]!='ok' or abs(t[1]-0.3876)>0.002: bad.append((q,t)); break
rpt('B1',not bad,f'stiffness 0: {len(bad)} squeeze values off 0.3876 by >0.002 {bad[:2]}')
# B2, B3
prev=-1; mono=True; b3=True; nr=[]
for q in qs:
    rad,dead,f=bubble(build(q),IT=1500)
    n=sum(dead); nr.append(n)
    if n<prev: mono=False
    prev=n
    for k,t in enumerate(f):
        anyd=any(dead[i] for i in range(k,k+4))
        if anyd and t[0]!='lost': b3=False
        if (not anyd) and t[0]=='lost' and t[1]!='none': b3=False
rpt('B2',mono,'ruptured counts by squeeze 1.9 -> 0.3: '+str(nr))
rpt('B3',b3,'fifth spheres lost exactly when a ball ruptured (or radius < 0.01)')
# B4
B=build(1.0); r0,_,_=bubble(B,IT=500)
B2=B.copy(); B2[4]+=np.array([0.05,0,0]); r1,_,_=bubble(B2,IT=500)
far=[abs(r1[i]-r0[i]) for i in range(9) if abs(i-4)>=4]
rpt('B4',max(far)>1e-4,f'max radius change of balls >=4 away: {max(far):.2e}')
# B5
rad,dead,f=bubble(build(1.0)); v=[t[1] for t in f]
rpt('B5',abs(v[0]-v[2])>0.002 and abs(v[-1]-v[2])>0.002,'fifth spheres '+str([round(x,4) for x in v]))
# B6
B=build(1.0); radA,_,_=bubble(B,IT=500); radB,_,_=bubble(B[::-1].copy(),IT=500)
rpt('B6',max(abs(a-b) for a,b in zip(radA,radB[::-1]))<1e-6,'max radius difference under reversal: %.2e'%max(abs(a-b) for a,b in zip(radA,radB[::-1])))
print('judged',len(out),'passed',sum(o[1] for o in out))
