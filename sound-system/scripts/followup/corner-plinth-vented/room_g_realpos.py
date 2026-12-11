# G for corner plinths at realistic acoustic-centre positions (cabinet 0.66 m deep, 0.1 m wall gap):
# source = box centroid-ish (0.45,0.42,0.35) and front-face/port (0.78,0.42,0.25). Modal model copied from
# first pass (Lz=2.84). Same normalisation as roomcombine.py.
import numpy as np, io, contextlib
S='/private/tmp/claude-501/s/233873943112/scratchpad/'
rp=open(S+'room_phys.py').read().split("modes=[]")[0].replace("Lx,Ly,Lz=6.2,5.8,2.9","Lx,Ly,Lz=6.2,5.8,2.84")
with contextlib.redirect_stdout(io.StringIO()):
    exec(rp); exec('\n'.join(l for l in open(S+'modal_sum.py').read().split("for rigid in")[0].split('\n') if "room_phys.py" not in l))
xs2=np.linspace(1.8,5.2,5); ys2=np.linspace(1.0,4.8,5)
seats=[(x,y,z) for x in xs2 for y in ys2 for z in (0.3,0.9,1.2)]
FQ=[25,28,30,35,40,45,50,60,70,80]
for lbl,(x,y,z) in [('centroid',(0.45,0.42,0.35)),('front face/port',(0.78,0.42,0.25))]:
    srcs=[((x,y,z),.5),((x,Ly-y,z),.5)]
    g=[];r=[];p=[]
    for f in FQ:
        L=np.array([20*np.log10(abs(p_room(f,srcs,s)))-20*np.log10(p_half(f,3.0)) for s in seats])
        g.append(10*np.log10(np.mean(10**(L/10)))); r.append(L.max()-L.min()); p.append(np.percentile(L,10))
    print(lbl,(x,y,z)); print("  f  "+"".join(f"{f:>6}" for f in FQ)); print("  G  "+"".join(f"{v:+6.1f}" for v in g)); print("  rng"+"".join(f"{v:6.1f}" for v in r)); print("  p10"+"".join(f"{v:+6.1f}" for v in p))
