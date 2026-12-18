"""Spine check (companion to hopf_check.py). Exact check (arithmetic in Q(sqrt5), no floating point): in every Boerdijk-Coxeter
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

def matmul(A,B): return [[sum((A[i][k]*B[k][j] for k in range(4)),Z) for j in range(4)] for i in range(4)]
def tr(A): return sum((A[i][i] for i in range(4)),Z)
def inv(A):
    n=4; M=[list(A[i])+[ONE if i==j else Z for j in range(4)] for i in range(4)]
    for c in range(n):
        p=next(i for i in range(c,n) if M[i][c]!=Z); M[c],M[p]=M[p],M[c]; k=M[c][c].inv(); M[c]=[x*k for x in M[c]]
        for i in range(n):
            if i!=c: f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[c])]
    return [r[4:] for r in M]
def sc(a,x): return N(a)*x
done,n=set(),0
E1,E2=N(F(-1,2),F(1,2)),N(F(1,2),F(-1,2))   # 2cos12+2cos132 = (sqrt5-1)/2 ; e2 = (1-sqrt5)/2
for cell in cells:
    for order in permutations(cell):
        if order in done: continue
        ring=list(order)
        while len(ring)<34:
            x,=(nb[ring[-3]]&nb[ring[-2]]&nb[ring[-1]])-{ring[-4]}; ring.append(x)
        r=ring[:30]
        for k in range(30): done.add(tuple(r[(k+i)%30] for i in range(4)))
        B0=[[r[j][i] for j in range(4)] for i in range(4)]; B1=[[r[j+1][i] for j in range(4)] for i in range(4)]
        M=matmul(B1,inv(B0))
        assert all(sum((M[i][j]*r[k][j] for j in range(4)),Z)==r[(k+1)%30][i] for k in range(30) for i in range(4))
        Mt=[[M[j][i] for j in range(4)] for i in range(4)]
        I=matmul(Mt,M); assert all(I[i][j]==(ONE if i==j else Z) for i in range(4) for j in range(4))
        P=[M]; 
        for _ in range(3): P.append(matmul(P[-1],M))
        p1,p2,p3,p4=[tr(x) for x in P]
        e1=p1; e2=sc(F(1,2),e1*e1-p2)
        e3=sc(F(1,6),e1*e1*e1-sc(3,e1*p2)+sc(2,p3))
        e4=sc(F(1,24),e1*e1*e1*e1-sc(6,e1*e1*p2)+sc(3,p2*p2)+sc(8,e1*p3)-sc(6,p4))
        assert e1==E1 and e2==E2 and e3==E1 and e4==ONE
        n+=1
print('rings checked:',n,'- step-by-1 map is an exact rotation of order 30 with angles 12 and 132 degrees')
