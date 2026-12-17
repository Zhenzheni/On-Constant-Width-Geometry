"""Exact check (arithmetic in Q(sqrt5), no floating point): in every Boerdijk-Coxeter
ring of the 600-cell, the step-by-3 map is one-sided quaternion multiplication."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
class N:                                  # a + b*sqrt5
    def __init__(s,a=0,b=0): s.a,s.b=F(a),F(b)
    def __add__(s,o): return N(s.a+o.a,s.b+o.b)
    def __sub__(s,o): return N(s.a-o.a,s.b-o.b)
    def __neg__(s): return N(-s.a,-s.b)
    def __mul__(s,o): return N(s.a*o.a+5*s.b*o.b, s.a*o.b+s.b*o.a)
    def inv(s): d=s.a*s.a-5*s.b*s.b; return N(s.a/d,-s.b/d)
    def __eq__(s,o): return s.a==o.a and s.b==o.b
    def __hash__(s): return hash((s.a,s.b))
Z,H=N(),N(F(1,2)); ONE=N(1); PH=N(F(1,4),F(1,4)); IPH=N(F(-1,4),F(1,4))  # phi/2, 1/(2phi)
def even(p): return sum(p[i]>p[j] for i,j in combinations(range(4),2))%2==0
V=set()
for i in range(4):
    for s in (ONE,-ONE): V.add(tuple(s if j==i else Z for j in range(4)))
for s in product((H,-H),repeat=4): V.add(s)
for s in product((1,-1),repeat=3):
    base=[PH if s[0]>0 else -PH, H if s[1]>0 else -H, IPH if s[2]>0 else -IPH, Z]
    for p in permutations(range(4)):
        if even(p): V.add(tuple(base[p[i]] for i in range(4)))
V=list(V); assert len(V)==120
def mul(p,q):
    a,b,c,d=p; e,f,g,h=q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
conj=lambda p:(p[0],-p[1],-p[2],-p[3])
def dot(p,q):
    t=Z
    for x,y in zip(p,q): t=t+x*y
    return t
assert all(mul(x,y) in set(V) for x in V for y in V)
nb={v:{w for w in V if dot(v,w)==PH} for v in V}
cells={frozenset((a,b,c,d)) for a in V for b in nb[a] for c in nb[a]&nb[b] for d in nb[a]&nb[b]&nb[c]}
assert len(cells)==600
def rank(vs):
    M=[list(v) for v in vs]; r=0
    for c in range(4):
        piv=next((i for i in range(r,len(M)) if M[i][c]!=Z),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; k=M[r][c].inv()
        for i in range(r+1,len(M)):
            f=M[i][c]*k; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        r+=1
    return r
done,sides=set(),{'left':0,'right':0}
for cell in cells:
    for order in permutations(cell):
        if order in done: continue
        ring=list(order)
        while len(ring)<34:
            x,=(nb[ring[-3]]&nb[ring[-2]]&nb[ring[-1]])-{ring[-4]}
            ring.append(x)
        assert ring[30:]==ring[:4] and len(set(ring[:30]))==30
        r=ring[:30]
        for k in range(30): done.add(tuple(r[(k+i)%30] for i in range(4)))
        a=mul(r[3],conj(r[0])); left=all(mul(a,r[k])==r[(k+3)%30] for k in range(30))
        b=mul(conj(r[0]),r[3]); right=all(mul(r[k],b)==r[(k+3)%30] for k in range(30))
        assert left!=right
        q=a if left else b
        assert q[0]==PH*ONE or q[0]==N(F(1,4),F(1,4))          # cos 36 deg
        sides['left' if left else 'right']+=1
        for j in range(3):                                      # each rail: 10 points in one plane
            assert rank([r[(j+3*k)%30] for k in range(10)])==2
        for i,j in combinations(range(3),2):                    # three different great circles
            assert rank([r[i],r[i+3],r[j],r[j+3]])==4
print('directed rings checked:',sum(sides.values()),sides)
