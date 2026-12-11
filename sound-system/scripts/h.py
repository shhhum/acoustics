import numpy as np
exec(open('modal_sum.py').read().split("for rigid in")[0])
xs2=np.linspace(1.8,5.2,5); ys2=np.linspace(1.0,4.8,5)
G=[(x,y,1.6) for x in xs2 for y in ys2]
H=[((0.35,1.45,srcz),.25),((0.35,4.35,srcz),.25),((5.85,1.45,srcz),.25),((5.85,4.35,srcz),.25)]
F2=P['F 2 subs front, quarter-width']
def run(lbl,srcs_fn):
  for f in [25,28,32,40,50,59,70,80]:
    srcs=srcs_fn(f)
    L=np.array([20*np.log10(abs(p_room(f,srcs,r)))-20*np.log10(p_half(f,3.0)) for r in G])
    pm=10*np.log10(np.mean(10**(L/10)))
    print(f"{lbl} {f}Hz: spatial-mean {pm:+.1f}, median {np.median(L):+.0f}, range {L.min():+.0f}..{L.max():+.0f}")
run("F front quarter pair (U split 2)",lambda f:F2)
run("H 4 at front+back quarter pts",lambda f:H)
dt=5.5/343
run("H-DBA rear inverted+delayed",lambda f:[(s,g) for s,g in H[:2]]+[(s,-g*np.exp(-1j*2*np.pi*f*dt)) for s,g in H[2:]])
