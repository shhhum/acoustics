"""Shared data + helpers. Sources are in SOURCES (see notes.md). Read-only use of sim/soundroom."""
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sim")); sys.path.insert(0, str(ROOT / "scripts"))
OUT = ROOT / "docs/research/figures/2026-12-23-reanalysis/external-validation"
from soundroom import porous, tmm, materials as mat
from soundroom.constants import AIR
Z0 = AIR.Z0

TO = np.array([50,63,80,100,125,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500,3150,4000,5000.])
# SRL report 82289-SRL-RP-XT-001-P1 (8 May 2025), ISO 354, type A mounting, alpha_s; <100 Hz not accredited
SRL = {  # name: (density, thickness, area m2, values)
 "RWA45 45k 100mm": (45,.100,10.8,[.03,.07,.28,.44,.51,1.01,1.01,1.25,1.21,1.34,1.23,1.17,1.06,1.05,1.08,1.08,1.09,1.10,1.13,1.10,1.13]),
 "RW3 60k 100mm":   (60,.100,10.8,[.05,.06,.29,.41,.54,1.02,1.02,1.16,1.19,1.30,1.24,1.12,1.00,1.01,1.06,1.07,1.10,1.12,1.13,1.09,1.12]),
 "RW4 80k 100mm":   (80,.100,10.8,[.06,.16,.34,.51,.63,1.03,.97,1.13,1.11,1.25,1.15,1.12,1.04,1.06,1.04,1.04,1.09,1.14,1.15,1.13,1.16]),
 "RW5 100k 100mm":  (100,.100,10.8,[.05,.18,.28,.42,.63,.97,.99,1.18,1.13,1.23,1.13,1.06,.98,1.02,1.03,1.07,1.09,1.12,1.14,1.16,1.15]),
 "RW6 140k 100mm":  (140,.100,10.8,[.07,.17,.40,.48,.66,.85,.79,.85,.98,1.06,1.00,1.03,.92,.96,.99,1.01,1.03,1.06,1.11,1.08,1.09]),
 "RWA45 45k 25mm":  (45,.025,10.8,[-.04,.02,.05,.03,.10,.12,.20,.25,.33,.44,.60,.73,.73,.77,.81,.88,.95,1.02,1.10,1.09,1.04]),
 "RW3 60k 25mm":    (60,.025,10.8,[.02,-.03,.04,.02,.07,.12,.16,.27,.34,.49,.62,.79,.83,.86,.88,.94,.96,1.03,1.06,1.04,1.03]),
 "RW5 100k 25mm":   (100,.025,10.8,[-.02,.05,.08,.04,.08,.12,.17,.28,.41,.58,.69,.83,.86,.91,.94,.96,1.02,1.09,1.14,1.09,1.07]),
 # density of the roll is NOT stated by the maker; 30 is an assumption
 "Cladding roll 180mm (density n/s, 30 assumed)": (30,.180,11.4,[.30,.46,.69,.59,.69,1.39,1.16,1.26,1.14,1.19,1.16,1.10,1.00,1.03,1.05,1.07,1.08,1.12,1.14,1.20,1.17]),
}
# ASTM C423 octave data (125..4000), manufacturer
C423 = {"Rockboard40 64k 51mm":(64,.0508,[.26,.68,1.12,1.10,1.03,1.04]),"Rockboard40 64k 76mm":(64,.0762,[.63,.95,1.14,1.01,1.03,1.04]),
 "Rockboard40 64k 102mm":(64,.1016,[1.03,1.07,1.12,1.04,1.07,1.08]),"Rockboard60 96k 51mm":(96,.0508,[.32,.81,1.06,1.02,.99,1.04]),
 "Rockboard60 96k 76mm":(96,.0762,[.78,.89,1.04,.98,1.01,1.02]),"Safe'n'Sound 40k 76mm (repo doc values)":(40,.0762,[.52,.96,1.18,1.07,1.05,1.05])}
KOMATSU = np.array([[29.7,10100],[32.1,13500],[38.4,15100],[40.2,15600],[42.8,21600],[46.2,25100],[78.4,46000],[88.4,63400],[97.0,69400]])
# compiled product values (Schulz blog, provenance unstated); last two via forum snippet
CATALOG = np.array([[32,9500],[40,10300],[50,13800],[60,14300],[30,7000],[23,8000],[35,10000],[40,10000],[40,10000],[40,10800],[50,14400],
 [46,16000],[50,16000],[70,20700],[55,22000],[60,28000],[80,42000],[100,43000],[100,50000],[120,49100],[150,54800]])
FLOORS = np.array([[30,5000],[45,10000],[50,15000],[100,60000],[140,60000],[150,40000]])  # datasheet minima AFr
def loglin(d):
    b,a = np.polyfit(np.log(d[:,0]),np.log(d[:,1]),1); r = np.log(d[:,1])-(a+b*np.log(d[:,0]))
    return np.exp(a), b, r.std(ddof=2)
KA,KB,KS = loglin(KOMATSU); CA,CB,CS = loglin(CATALOG)
LAWS = {"sim": mat.sigma_bies_hansen, "komatsu": lambda r: KA*r**KB, "catalogue": lambda r: CA*r**CB, "uts": lambda r: .164*r**2.748}

def komatsu_model(sig):
    def fn(f):
        L = 2-np.log10(np.asarray(f,float)/sig); w = 2*np.pi*np.asarray(f,float)/AIR.c0
        return Z0*(1+.00027*L**6.2-1j*.0047*L**4.1), w*(1+.0004*L**6.2)-1j*w*.0069*L**4.1
    return fn
def jca_fn(rho, sig=None, limp=False):
    p = mat.jca_from_density(rho, sigma=sig)
    def fn(f):
        r = porous.jca_density(f,p); K = porous.jca_bulk_modulus(f,p)
        if limp:  # limp frame, Panneton 2007 (from memory): M = rho1 + phi rho0
            M = rho+p.phi*AIR.rho0; r = (r*M-AIR.rho0**2)/(M+r-2*AIR.rho0)
        return porous.characteristic(r,K,f)
    return fn
def slab(rho,d,sig=None,limp=False): return tmm.FluidLayer(d=d, model=jca_fn(rho,sig,limp))
def third_grid(centres=TO,n=5):
    return np.concatenate([c*2**((np.arange(n)+.5)/n/3-1/6) for c in centres])
def random_alpha(layers,f,n=64,lim=90.,backing="rigid"):
    th,w = tmm.paris_angles(n,lim)
    return tmm.absorption(tmm.surface_impedance(layers,f,th,backing),th)@w
def zr_finite(f,th,S,ratio=1/1.2,naz=6):
    """Thomasson normalised radiation impedance of a baffled a x b patch, azimuth-resolved: (nf,nt,naz)."""
    b=np.sqrt(S/ratio); a=S/b; k=2*np.pi*f/AIR.c0
    az=(np.arange(naz)+.5)/naz*np.pi/2
    x,wx=np.polynomial.legendre.leggauss(40); xr,wr=np.polynomial.legendre.leggauss(96)
    phc=np.arctan2(b,a); P=[];W=[];RR=[]
    for lo,hi in((0,phc),(phc,np.pi/2)):
        ph=lo+(hi-lo)*(x+1)/2; wp=wx*(hi-lo)/2
        Rm=np.where(ph<phc,a/np.cos(ph),b/np.sin(ph))
        R=Rm[:,None]*(xr+1)/2; P.append(np.broadcast_to(ph[:,None],R.shape).ravel()); RR.append(R.ravel()); W.append((wp[:,None]*wr*Rm[:,None]/2).ravel())
    P=np.concatenate(P);RR=np.concatenate(RR);W=np.concatenate(W)
    X=RR*np.cos(P);Y=RR*np.sin(P); base=W*(a-X)*(b-Y)*4
    out=np.empty((f.size,th.size,naz),complex)
    for i,ki in enumerate(k):
        g=base*np.exp(-1j*ki*RR)*1j*ki/(2*np.pi*S)
        for m,ph0 in enumerate(az):
            out[i,:,m]=np.cos(ki*np.sin(th)[:,None]*np.cos(ph0)*X)*np.cos(ki*np.sin(th)[:,None]*np.sin(ph0)*Y)@g
    return out
def thomasson(layers,f,S,n=24,zr=None):
    """Finite-patch statistical alpha = 8 int Re z/|z+zr|^2 sin dtheta."""
    th=(np.arange(n)+.5)/n*np.pi/2
    zr=zr_finite(f,th,S) if zr is None else zr
    z=(tmm.surface_impedance(layers,f,th,"rigid")/Z0)[:,:,None]
    return ((8*z.real/np.abs(z+zr)**2).mean(2)*np.sin(th)).sum(1)*np.pi/2/n
