import sys; sys.path.insert(0,'sims')
import numpy as np, chain_rupture as c
st=c.S(); st.dead=[False]*c.NB; st.rad=[1.0]*c.NB; st.coal=set(); st.events=[]; st.D=3.5
P0=c.helix(0,0,c.NB)
for D in (3.5,3.1,3.0):
    P=c.relax(st,D,P0.copy()); f=c.fifths(P,st)
    print(D,'maxdisp %.1e'%abs(P-P0).max(),'rad',[round(r,3) for r in st.rad],'fifths',[round(x,4) for x in f])
