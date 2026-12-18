"""Single parent: split each ball's surface into membrane (exposed, outside every other ball) and skin (buried inside at least one other ball).
Also the part of the skin that bounds the heart (inside all three other balls)."""
import numpy as np
c=1/(2*np.sqrt(2)); V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)*c
rng=np.random.default_rng(5); N=4_000_000
U=rng.normal(size=(N,3)); U/=np.linalg.norm(U,axis=1)[:,None]
tot=expo=bur=heart=0.0; one=4*np.pi
S=U+V[0]
d=np.stack([np.linalg.norm(S-V[j],axis=1) for j in (1,2,3)])
inside=(d<=1)
exp_f=(~inside.any(0)).mean(); bur_f=inside.any(0).mean(); hf=inside.all(0).mean()
print(f"one ball surface = {one:.4f} s^2")
print(f"exposed (membrane) {exp_f:.4f} of it = {exp_f*one:.4f} s^2 ; buried (skin) {bur_f:.4f} = {bur_f*one:.4f} s^2 ; of which bounds the heart {hf:.4f} = {hf*one:.4f} s^2")
print(f"four balls: membrane {4*exp_f*one:.3f} s^2, skin {4*bur_f*one:.3f} s^2, heart boundary {4*hf*one:.3f} s^2")
