import numpy as np
src=open('modal_sum.py').read().split("for rigid in")[0]
exec(src)
xs2=np.linspace(1.8,5.2,5); ys2=np.linspace(1.0,4.8,5)
G=[(x,y,1.6) for x in xs2 for y in ys2]
Ff=[15,18,20,22,25,27,28,30,32,35,38,40,45,50,55,59,63,70]
for name in ['A 1 sub front-wall centre','B 2 subs front corners','D 4 subs wall midpoints']:
  for rigid in [False,True]:
    row=[]
    for f in Ff:
      L=[20*np.log10(abs(p_room(f,P[name],r,rigid))) for r in G]
      row.append(10*np.log10(np.mean(10**(np.array(L)/10)))-20*np.log10(p_half(f,3.0)))
    print(f"{name[:26]:26s} {'rigid' if rigid else 'damped'}: "+' '.join(f"{f}:{g:+.0f}" for f,g in zip(Ff,row)))
# zero-mode only vs half-space at 3m
print("0-mode only (damped) gain vs half-space@3m: "+' '.join(f"{f}:{20*np.log10(abs(1/Y0(f))/p_half(f,3.0)):+.1f}" for f in Ff[:8]))
print("0-mode only (sealed lossless) : "+' '.join(f"{f}:{20*np.log10((rho*c**2/(2*np.pi*f*V))/p_half(f,3.0)):+.1f}" for f in Ff[:8]))
