# Combine 00 Simulator half-space 1 m curves (90 Vrms/driver) with the first-pass damped modal model
# (copied from scratchpad/modal_sum.py + room_phys.py, NOT edited; Lz changed 2.90 -> 2.84 m for the raised floor).
# G = spatial-mean in-room SPL minus half-space SPL at 3 m for the SAME total volume velocity.
# Seat SPL = SPL1m(one box) + 20log10(Nboxes) - 9.54 + G   (coherent boxes, total U = N x U1).
import numpy as np, json, sys, io, contextlib
S='/private/tmp/claude-501/s/233873943112/scratchpad/'
rp=open(S+'room_phys.py').read().split("modes=[]")[0].replace("Lx,Ly,Lz=6.2,5.8,2.9","Lx,Ly,Lz=6.2,5.8,2.84")
assert "2.84" in rp
with contextlib.redirect_stdout(io.StringIO()):
    exec(rp)
    ms='\n'.join(l for l in open(S+'modal_sum.py').read().split("for rigid in")[0].split('\n') if "room_phys.py" not in l)
    exec(ms)
xs2=np.linspace(1.8,5.2,5); ys2=np.linspace(1.0,4.8,5)
seats=[(x,y,z) for x in xs2 for y in ys2 for z in (0.3,0.9,1.2)]   # lying / seated / seated-high
FQ=[25,28,30,35,40,45,50,60,70,80]
def G(srcs):
    out={}
    for f in FQ:
        L=np.array([20*np.log10(abs(p_room(f,srcs,r)))-20*np.log10(p_half(f,3.0)) for r in seats])
        out[f]=(10*np.log10(np.mean(10**(L/10))),L.max()-L.min(),np.percentile(L,10),np.percentile(L,90))
    return out
zc=0.45  # driver centre height in a 1.0 m plinth (front-firing, low)
lay={
 'corners (0.35 m from both walls)':[((0.35,0.35,zc),.5),((0.35,5.45,zc),.5)],
 'corners, 1.2 m plinth zc=0.55':[((0.35,0.35,0.55),.5),((0.35,5.45,0.55),.5)],
}
Gs={k:G(v) for k,v in lay.items()}
for k,g in Gs.items():
    print(k); print("  f   "+"".join(f"{f:>7}" for f in FQ))
    print("  G   "+"".join(f"{g[f][0]:+7.1f}" for f in FQ))
    print("  rng "+"".join(f"{g[f][1]:7.1f}" for f in FQ))
    print("  p10 "+"".join(f"{g[f][2]:+7.1f}" for f in FQ))
# combine with simulator curves
def curves(fn):
    d=json.load(open(fn)); R={}
    for r in d['results']:
        fr=r['result']['frequencyResponse']; F=np.array([p['frequency'] for p in fr])
        R[r['enclosureName']]=(F,np.array([p['spl'] for p in fr]),np.array([p['excursion'] for p in fr])*1e3)
    return R
R={**curves('run1_1x.json'),**curves('run2_2x.json')}
g=Gs['corners (0.35 m from both walls)']
target=119.0
print(f"\nTwo corner boxes, seat-average SPL at 90 Vrms/driver, and Vrms needed for {target} dB seat-average (x at that V):")
for name,(F,spl,x) in R.items():
    row=[];row2=[]
    for f in [25,30,35,40,50,60,80]:
        s=np.interp(f,F,spl)+6.02-9.54+g[f][0] if f in g else np.nan
        xv=np.interp(f,F,x)
        Vn=90*10**((target-s)/20); row.append(f"{s:6.1f}"); row2.append(f"{Vn:5.0f}V/{xv*Vn/90:4.1f}")
    print(f"{name:30s} seatSPL@90V 25..80: {' '.join(row)}\n{'':30s} V/xmm for {target}: {' '.join(row2)}")
