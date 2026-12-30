"""Closed BC ring (30 vertices of the 600-cell, edge 1) vs open BC helix (30 balls, R^3).
Balls: radius s=1 (= edge). Depth = number of balls containing a point.
Closed: points on S^3 (radius phi), chordal distance. Open: points in R^3 around the helix.
Modelling choice: chordal unit balls on S^3; the 600-cell facts (ring of 30, edge, radius phi) are exact."""
import json,numpy as np
rng=np.random.default_rng(1)
d=json.load(open('sims/ring_data.json')); V=np.array(d['V'],float); ring=d['rings'][0]
phi=(1+5**.5)/2
P=V[ring]; P=P/np.linalg.norm(P,axis=1)[:,None]*phi
e=np.linalg.norm(P[0]-P[1:],axis=1); print('nearest dists',np.sort(e)[:6].round(4))
# order ring by adjacency (edge=1)
adj=lambda a,b:abs(np.linalg.norm(P[a]-P[b])-1)<1e-3
order=[0];seen={0}
while len(order)<30:
    c=[j for j in range(30) if j not in seen and adj(order[-1],j)]
    # BC ring: each vertex has 6 neighbours in-ring; pick the one that keeps a path (nearest-next by step-1 angle)
    order.append(c[0]);seen.add(c[0]) if c else None
    if not c: break
print('path len',len(order))
# step-by-1 order via helix: use neighbours-of-3 structure instead: find cyclic order using step-3 map
import itertools
nb=[[j for j in range(30) if j!=i and adj(i,j)] for i in range(30)]
print('in-ring neighbours per vertex',sorted(set(map(len,nb))))
S=[set(x) for x in nb]
def build():
    for a in range(1):
        for b in nb[a]:
            for c in S[a]&S[b]:
                for dd in S[a]&S[b]&S[c]:
                    seq=[a,b,c,dd]
                    while len(seq)<30:
                        cand=[x for x in S[seq[-1]]&S[seq[-2]]&S[seq[-3]] if x not in seq]
                        if len(cand)!=1: break
                        seq.append(cand[0])
                    if len(seq)==30 and seq[0] in S[seq[-1]] and seq[1] in S[seq[-1]] and seq[2] in S[seq[-1]] and seq[0] in S[seq[-2]] and seq[1] in S[seq[-2]] and seq[0] in S[seq[-3]]:
                        return seq
seq=build(); print('cyclic order found',seq is not None)
Q=P[seq]
# open helix, edge 1: ball i at screw 131.8103deg, radius 3sqrt3/10, rise 1/sqrt10
th=np.arccos(-2/3); r=3*3**.5/10; h=1/10**.5
O=np.array([[r*np.cos(i*th),r*np.sin(i*th),i*h] for i in range(30)])
print('open step dist',np.linalg.norm(O[1]-O[0]).round(4),np.linalg.norm(O[3]-O[0]).round(4),'closed',np.linalg.norm(Q[1]-Q[0]).round(4),np.linalg.norm(Q[3]-Q[0]).round(4),np.linalg.norm(Q[4]-Q[0]).round(4),np.linalg.norm(O[4]-O[0]).round(4))
# closure: gap between ring ends
print('closed: dist ring vertex i to i+k',[round(np.linalg.norm(Q[0]-Q[k]),3) for k in range(1,16)])
# depth statistics on S^3 (volume-weighted by uniform sampling of S^3 within union)
n=2000000
X=rng.normal(size=(n,4));X=X/np.linalg.norm(X,axis=1)[:,None]*phi
D=np.linalg.norm(X[:,None,:]-Q[None,:,:],axis=2)<=1.0 if False else None
cnt=np.zeros(n,int); win=np.zeros(n,int)
ins=np.zeros((n,30),bool)
for i in range(30): ins[:,i]=np.linalg.norm(X-Q[i],axis=1)<=1.0
cnt=ins.sum(1)
u=cnt>0
print('S3 covered by union: %.4f'%u.mean(),' (frac of S3)')
for m in range(1,9): print('depth>=%d share of union %.4f'%(m,(cnt>=m).sum()/u.sum()))
# max run of consecutive balls containing a point
def maxrun(row):
    r=np.concatenate([row,row]);best=cur=0
    for v in r:
        cur=cur+1 if v else 0;best=max(best,cur)
    return min(best,30)
idx=np.where(cnt>=4)[0][:20000]
runs=np.array([maxrun(ins[i]) for i in idx]);
print('points depth>=4 (sample):',len(np.where(cnt>=4)[0]),'consecutive-run histogram',np.bincount(runs)[:12])
# heart = 4 consecutive balls
h4=np.zeros(n,bool)
for i in range(30): h4|=ins[:,i]&ins[:,(i+1)%30]&ins[:,(i+2)%30]&ins[:,(i+3)%30]
h5=np.zeros(n,bool)
for i in range(30): h5|=np.all(ins[:,[(i+k)%30 for k in range(5)]],axis=1)
print('closed: hearts(4-window) share of union %.4f ; 5-window %.4f'%(h4.sum()/u.sum(),h5.sum()/u.sum()))
# open helix
m_=3000000
lo=O.min(0)-1;hi=O.max(0)+1
Y=rng.uniform(lo,hi,size=(m_,3));cO=np.zeros((m_,30),bool)
for i in range(30): cO[:,i]=np.linalg.norm(Y-O[i],axis=1)<=1
uO=cO.any(1); print('open union vol %.2f'%(uO.mean()*np.prod(hi-lo)))
h4o=np.zeros(m_,bool)
for i in range(27): h4o|=cO[:,i:i+4].all(1)
h5o=np.zeros(m_,bool)
for i in range(26): h5o|=cO[:,i:i+5].all(1)
print('open: heart share %.4f ; 5-window %.4f'%(h4o.sum()/uO.sum(),h5o.sum()/uO.sum()))
cc=cO.sum(1)
for m in range(1,9): print('open depth>=%d share %.4f'%(m,(cc>=m).sum()/uO.sum()))
