"""(a) parse the SRL PDF text and compare every third-octave value with the auditor's table;
(b) finite-patch correction by a different route: wavenumber-domain radiation impedance of a baffled a x b patch
    carrying exp(-j kx x) (Zr = 1/(S 4pi^2) * int |V|^2 k/kz dK), against the auditor's space-domain integral."""
import re,sys; from pathlib import Path; import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1])); from common import *
txt=Path(sys.argv[1]).read_text().splitlines(); pages=[];cur=None
for l in txt:
    if "Sample Area" in l: cur={}; pages.append(cur)
    m=re.match(r"^\s+(\d{2,4})\s+([\d.]+)\s+([\d.]+)\s+(-?[\d.]+)",l)
    if cur is not None and m and int(m[1]) in TO.astype(int) and int(m[1]) not in cur: cur[int(m[1])]=float(m[4])
pages=[p for p in pages if len(p)>=18]; print("pages parsed",len(pages),[len(p) for p in pages])
used=[]
for n,v in SRL.items():
    e=[max(abs(p.get(int(t),9)-x) for t,x in zip(TO,v[3])) for p in pages]; i=int(np.argmin(e)); used.append(i); print(n.ljust(48),"best page",i,"max |diff|",round(e[i],3))
print("page not used by auditor:",[(i,p) for i,p in enumerate(pages) if i not in used])
def zr_wave(f,th,S,ratio=1/1.2,naz=6,N=500):
    b=np.sqrt(S/ratio);a=S/b;k=2*np.pi*f/AIR.c0;out=0
    # K=k sin(u), propagating u in[0,pi/2]; evanescent K=k cosh(v)
    x,w=np.polynomial.legendre.leggauss(N); psi=(np.arange(360)+.5)/360*2*np.pi; dp=2*np.pi/360
    for az in(np.arange(naz)+.5)/naz*np.pi/2:
        kx,ky=k*np.sin(th)*np.cos(az),k*np.sin(th)*np.sin(az)
        def V2(K): 
            X=K[:,None]*np.cos(psi)-kx;Y=K[:,None]*np.sin(psi)-ky
            return ((S*np.sinc(X*a/2/np.pi)*np.sinc(Y*b/2/np.pi))**2).sum(1)*dp
        u=(x+1)*np.pi/4; Ip=(V2(k*np.sin(u))*k*k*np.sin(u)*w).sum()*np.pi/4
        vm=np.arccosh(120/k+1); v=(x+1)*vm/2; Ie=(V2(k*np.cosh(v))*k*k*np.cosh(v)*w).sum()*vm/2
        out+=(Ip+1j*Ie)/(4*np.pi**2*S)/naz
    return out
print("Zr mean over azimuth: wavenumber | auditor space-domain")
for f in(63.,125.,250.,500.):
    for th in(.1,.8,1.4): print(int(f),th,np.round(zr_wave(f,th,10.8),3),np.round(zr_finite(np.array([f]),np.array([th]),10.8)[0,0].mean(),3))
