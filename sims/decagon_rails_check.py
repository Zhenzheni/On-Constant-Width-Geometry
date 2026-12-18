"""Rails of the 600-cell's Boerdijk-Coxeter rings are great decagons. Counts distinct decagons and classifies pairs, exactly.
Two distinct great circles of S^3 are disjoint iff their planes meet only at the origin; disjoint great circles always form a Hopf link."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hopf_check.py')).read().split('done,sides=')[0])
rails=set(); done=set(); planes={}
for cell in cells:
    for order in permutations(cell):
        if order in done: continue
        ring=list(order)
        while len(ring)<34:
            x,=(nb[ring[-3]]&nb[ring[-2]]&nb[ring[-1]])-{ring[-4]}; ring.append(x)
        r=ring[:30]
        for k in range(30): done.add(tuple(r[(k+i)%30] for i in range(4)))
        for j in range(3):
            key=frozenset(r[(j+3*k)%30] for k in range(10)); rails.add(key); planes[key]=(r[j],r[j+3])
R=list(rails); print('distinct rail decagons:',len(R),' sizes:',{len(x) for x in R})
dis=inter=0
for a,b in combinations(R,2):
    (p,q),(u,w)=planes[a],planes[b]
    if rank([p,q,u,w])==4: dis+=1
    else: inter+=1
print('pairs with disjoint circles (link once, by the theorem):',dis,' pairs of intersecting circles (linking undefined):',inter)
print('rails sharing a vertex but with circles disjoint:',sum(1 for a,b in combinations(R,2) if a&b and rank([*planes[a],*planes[b]])==4))
