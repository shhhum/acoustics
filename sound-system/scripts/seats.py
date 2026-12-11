import numpy as np
exec(open('modal_sum.py').read().split("for rigid in")[0])
xs2=np.linspace(1.8,5.2,5); ys2=np.linspace(1.0,4.8,5)
G=[(x,y,1.6) for x in xs2 for y in ys2]
for name in ['A 1 sub front-wall centre','B 2 subs front corners','D 4 subs wall midpoints','E 4 subs corners']:
  for f in [28,32,40,50,59,70]:
    L=np.array([20*np.log10(abs(p_room(f,P[name],r)))-20*np.log10(p_half(f,3.0)) for r in G])
    print(f"{name[:24]:24s} {f}Hz: min {L.min():+.0f} median {np.median(L):+.0f} max {L.max():+.0f} (range {L.max()-L.min():.0f})")
