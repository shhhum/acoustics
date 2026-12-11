# Part 1: layouts at equal total volume velocity (sum|g|=1), Lz=2.84, 8x8 grid x1.8-5.2,y1.0-4.8, ears 1.6/0.9/0.2
import numpy as np,sys,json; sys.path.insert(0,'.')
from room import *
R=Room(2.84)
FT=np.array([25,28,30,35,40,45,50,55,59,63,70,80.])
FO=np.arange(25,60.01,0.5)
Z=[1.6,0.9,0.2]; GR={z:grid(z) for z in Z}
AP=apertures(2.84)
zs=0.5; xf=0.5; xr=6.2-0.5
C=[((xf,0.5,zs),1),((xf,5.3,zs),1)]
QP=[((xf,1.45,zs),1),((xf,4.35,zs),1)]
RQ=[((xr,1.45,zs),1),((xr,4.35,zs),1)]
RC=[((xr,0.5,zs),1),((xr,5.3,zs),1)]
def norm(srcs):
    t=sum(abs(g) for _,g in srcs); return [(p,g/t) for p,g in srcs]
L={
 'a corners 1/corner z.5':C,
 'b corners 2/corner z.30+.88':[((xf,0.5,.30),1),((xf,0.5,.88),1),((xf,5.3,.30),1),((xf,5.3,.88),1)],
 'b2 corners 2/corner z.5+1.4':[((xf,0.5,.5),1),((xf,0.5,1.4),1),((xf,5.3,.5),1),((xf,5.3,1.4),1)],
 'c front pair y1.45/4.35':QP,
 'd corners + rear pair y1.45/4.35':C+RQ,
 'd2 4 corners':C+RC,
 'e layout H':QP+RQ,
 'f corners + 1 rear y1.45':C+[((xr,1.45,zs),1)],
 'f2 corners + 1 rear y2.9(at aperture)':C+[((xr,2.9,zs),1)],
 'f3 corners + 1 rear corner':C+[((xr,0.5,zs),1)],
}
def stats(srcs,F,z):
    h=R.H(F,norm(srcs),GR[z]); Ld=20*np.log10(np.abs(h)/p_half(F)[:,None])
    G=10*np.log10(np.mean(10**(Ld/10),axis=1)); return G,Ld.max(1)-Ld.min(1),Ld.std(1)
def aplev(srcs,F):
    out={}
    for k,P in AP.items():
        h=R.H(F,norm(srcs),P); out[k]=10*np.log10(np.mean(np.abs(h)**2,axis=1)/p_half(F)**2)
    return out
def objective(srcs):
    # mean seat-sd + flatness sd of seat-avg, 25-60 Hz, standing+seated pooled
    h=np.concatenate([R.H(FO,norm(srcs),GR[z]) for z in (1.6,0.9)],axis=1)
    Ld=20*np.log10(np.abs(h)); G=10*np.log10(np.mean(10**(Ld/10),1))
    return Ld.std(1).mean(), G.std()
# canceller optimisation (g): front corners + rear pair, rear weight a*pol*exp(-jw tau)
res={}
for rname,RP in [('rear pair y1.45/4.35',RQ),('rear corners',RC)]:
    Hf={z:R.H(FO,C,GR[z]) for z in (1.6,0.9)}; Hr={z:R.H(FO,RP,GR[z]) for z in (1.6,0.9)}
    best=None
    for pol in (1,-1):
      for a in np.arange(0,1.21,0.05):
        for tau in np.arange(0,0.0301,0.0005):
          w=2*np.pi*FO; k=a*pol*np.exp(-1j*w*tau)
          h=np.concatenate([Hf[z]+k[:,None]*Hr[z] for z in (1.6,0.9)],axis=1)
          Ld=20*np.log10(np.abs(h)); G=10*np.log10(np.mean(10**(Ld/10),1))
          J=Ld.std(1).mean()+G.std()
          if best is None or J<best[0]: best=(J,pol,a,tau,Ld.std(1).mean(),G.std())
    print(f"canceller {rname}: best J={best[0]:.2f} pol={best[1]:+d} a={best[2]:.2f} tau={best[3]*1e3:.1f} ms (seat-sd {best[4]:.2f}, flat-sd {best[5]:.2f})")
    res[rname]=best
    pol,a,tau=best[1:4]
    L[f'g canceller {rname} a={a:.2f} pol{pol:+d} tau={tau*1e3:.1f}ms']=C+[(p,(lambda F,a=a,pol=pol,tau=tau: a*pol*np.exp(-1j*2*np.pi*F*tau))) for p,_ in RP]
    # also textbook DBA (a=1, inverted, tau = path/c)
    t0=(xr-xf)/c
    if rname=='rear corners':
        L[f'g0 textbook DBA rear corners a=1 inv tau={t0*1e3:.1f}ms']=C+[(p,(lambda F,t0=t0: -np.exp(-1j*2*np.pi*F*t0))) for p,_ in RP]
def norm(srcs):  # callable weights: normalise by sum of |g| evaluated at 40 Hz (constant magnitude anyway)
    t=sum(abs(g(np.array([40.]))[0]) if callable(g) else abs(g) for _,g in srcs)
    out=[]
    for p,g in srcs:
        out.append((p,(lambda F,g=g,t=t: g(F)/t) if callable(g) else g/t))
    return out
out={}
for name,srcs in L.items():
    print(f"\n### {name}")
    sd_o,fl_o=objective(srcs); print(f"  objective 25-60 (stand+seat): mean seat-sd {sd_o:.1f} dB, seat-avg flatness sd {fl_o:.1f} dB")
    out[name]={}
    for z in Z:
        G,rg,sd=stats(srcs,FT,z)
        print(f"  z={z}: G  "+' '.join(f"{g:+5.1f}" for g in G))
        print(f"         rng "+' '.join(f"{g:5.1f}" for g in rg))
        print(f"         sd  "+' '.join(f"{g:5.1f}" for g in sd))
        out[name][z]=dict(G=G.tolist(),rng=rg.tolist(),sd=sd.tolist())
    Fa=np.arange(25,80.1,1.)
    ap=aplev(srcs,np.concatenate([FT,Fa]))
    G16,_,_=stats(srcs,Fa,1.6)
    for k,v in ap.items():
        print(f"  aperture {k:11s}: "+' '.join(f"{x:+5.1f}" for x in v[:len(FT)])+f" | mean25-80 {10*np.log10(np.mean(10**(v[len(FT):]/10))):+.1f} (rel seat-avg z1.6: {10*np.log10(np.mean(10**(v[len(FT):]/10)))-10*np.log10(np.mean(10**(G16/10))):+.1f})")
print("freqs:",FT)
json.dump(out,open('layouts_out.json','w'))
