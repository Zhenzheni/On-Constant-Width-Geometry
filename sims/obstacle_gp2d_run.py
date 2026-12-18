import numpy as np, multiprocessing as mp, json
from obstacle_gp2d import vc
jobs=[('disc',0.0,0.5),('reul',np.radians(-30),0.5),('reul',0.0,0.5),('disc',0.0,0.375),('reul',np.radians(-30),0.375),('reul',0.0,0.375)]
def f(j): return (j[0],round(float(np.degrees(j[1]))),j[2],vc(j[0],j[2],j[1]))
if __name__=='__main__':
    with mp.Pool(6) as p: R=p.map(f,jobs)
    for r in R: print(r)
    json.dump(R,open('res.json','w'))
