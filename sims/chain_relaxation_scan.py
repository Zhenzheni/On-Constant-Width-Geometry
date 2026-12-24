import sys; sys.path.insert(0,'sims')
import numpy as np, chain_relaxation as c
c.NEI_N=41
for D in (1.45,1.4,1.35,1.3,1.25,1.2,1.1):
    x0,x=c.run(D); d=x-x0; cm=d.mean(0)
    sh=d-cm
    s=c.struts(x); m={k:round(float(np.mean(v)),3) for k,v in s.items()}
    print(D,'common shift z=%.2f xy=%.2f'%(cm[2],np.hypot(cm[0],cm[1])),'shape change max %.3f'%abs(sh).max(),m,'fifths mean %.3f'%np.mean(c.fifths(x)),flush=True)
