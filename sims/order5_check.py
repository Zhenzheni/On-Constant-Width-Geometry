import numpy as np, itertools, math
R=3*math.sqrt(3)/10; H=1/math.sqrt(10); th=math.acos(-2/3)
def ball(k): return np.array([R*math.cos(k*th),R*math.sin(k*th),k*H])
def meb(P):
    P=[np.array(p) for p in P]; best=None
    # candidates: spheres through 1..4 points (exact), keep smallest containing all
    for m in range(1,5):
        for S in itertools.combinations(range(len(P)),m):
            Q=[P[i] for i in S]
            if m==1: c=Q[0]
            else:
                A=np.array([2*(q-Q[0]) for q in Q[1:]]); b=np.array([q@q-Q[0]@Q[0] for q in Q[1:]])
                # minimal-norm solution in affine hull of Q
                try:
                    V=np.array([q-Q[0] for q in Q[1:]]); G=V@V.T
                    lam=np.linalg.solve(2*G,np.array([ (q-Q[0])@(q-Q[0]) for q in Q[1:]]))
                    c=Q[0]+lam@V
                except np.linalg.LinAlgError: continue
            r=max(np.linalg.norm(c-p) for p in Q)
            if all(np.linalg.norm(c-p)<=r+1e-9 for p in P) and (best is None or r<best[0]): best=(r,c)
    return best
N=9; B=[ball(k) for k in range(N)]
res={}
for m in (4,5,6):
    out=[]
    for S in itertools.combinations(range(N),m):
        r,c=meb([B[i] for i in S]); out.append((1-r,S))
    out.sort(reverse=True); res[m]=out
    print(m,[(round(a,5),s) for a,s in out[:4]])
# consecutive 5 exact
r5=1-meb(B[:5])[0]
print("consecutive5 radius",r5, "bulge 0.3876-0.2041=",(1-math.sqrt(6)/4)-math.sqrt(6)/12, "1-sqrt6/4-sqrt(1/24)",1-math.sqrt(6)/4-1/math.sqrt(24))
print("sqrt6/12",math.sqrt(6)/12, "0.1835 target",(1-math.sqrt(6)/4)-math.sqrt(6)/12)
