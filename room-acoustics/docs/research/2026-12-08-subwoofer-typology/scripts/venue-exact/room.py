"""Vectorised re-implementation of first-pass modal_sum.py/room_phys.py with parametric height.
Physics identical to modal_sum.py (locally reacting walls from given alpha via Paris fit,
apertures folded into wall beta, lumped leaky zero-order mode). Only Lz is a parameter."""
import numpy as np
import os
c=343.;rho=1.2
# venue-exact: plan dimensions from the environment (defaults = study assumption)
Lx=float(os.environ.get('ROOM_LX','6.2')); Ly=float(os.environ.get('ROOM_LY','5.8'))
def brentq(fn,a,b):
    fa=fn(a)
    for _ in range(100):
        m=(a+b)/2; fm=fn(m)
        if (fm>0)==(fa>0): a,fa=m,fm
        else: b=m
    return (a+b)/2
def alpha_wall(f):
    if f<30: return 0.40
    if f<50: return 0.45
    if f<100: return 0.59
    if f<150: return 0.79
    return 0.89
_th=np.linspace(0,np.pi/2,2001)
def paris(z):
    a=4*z*np.cos(_th)/(z*np.cos(_th)+1)**2; return np.trapezoid(a*np.sin(2*_th),_th)
_cache={}
def rebeta(a):
    if a not in _cache: _cache[a]=1/brentq(lambda z: paris(z)-a,1.6,500)
    return _cache[a]
ap_frac=0.09; beta_ap=float(os.environ.get('BETA_AP','0.12'))  # venue-exact: sensitivity knob, default unchanged
def rb_wall(f): return (1-ap_frac*0.75)*rebeta(min(alpha_wall(f),0.9))+ap_frac*0.75*beta_ap
class Room:
    def __init__(s,Lz=2.9,afloor=0.03,fmax=450):
        s.Lz=Lz; s.V=Lx*Ly*Lz; Sx=Ly*Lz;Sy=Lx*Lz;Sz=Lx*Ly; s.Sx,s.Sy,s.Sz=Sx,Sy,Sz
        ML=[]
        for nx in range(16):
          for ny in range(15):
            for nz in range(9):
              if nx==ny==nz==0: continue
              fn=c/2*np.sqrt((nx/Lx)**2+(ny/Ly)**2+(nz/Lz)**2)
              if fn<fmax: ML.append((fn,nx,ny,nz))
        s.ML=np.array(ML)
        r=lambda k: np.where(k>0,2,1)
        bw=np.array([rb_wall(f) for f in s.ML[:,0]]); bf=afloor/8
        s.d=c/(2*s.V)*(bw*2*Sx*r(s.ML[:,1])+bw*2*Sy*r(s.ML[:,2])+bf*2*Sz*r(s.ML[:,3]))
        s.Lam=np.prod(np.where(s.ML[:,1:]>0,0.5,1.0),axis=1)
        S=2*(Sx+Sy+Sz); s.Sw=2*(Sx+Sy)
        s.Sap=6.3/3; s.a_eq=np.sqrt(s.Sap/np.pi); s.leff=0.234+2*0.85*s.a_eq
    def Q(s,n):
        i=np.where((s.ML[:,1]==n[0])&(s.ML[:,2]==n[1])&(s.ML[:,3]==n[2]))[0][0]
        return s.ML[i,0], 2*np.pi*s.ML[i,0]/(2*s.d[i])
    def psi(s,P):  # P: (N,3) -> (N,M)
        P=np.atleast_2d(P)
        return (np.cos(np.outer(P[:,0],s.ML[:,1])*np.pi/Lx)*np.cos(np.outer(P[:,1],s.ML[:,2])*np.pi/Ly)
                *np.cos(np.outer(P[:,2],s.ML[:,3])*np.pi/s.Lz))
    def Y0(s,f):
        w=2*np.pi*f; C=s.V/(rho*c**2); k=w/c
        Rr=rho*c*(k*s.a_eq)**2/2/s.Sap; Zap=Rr+1j*w*rho*s.leff/s.Sap
        rbw=np.array([rb_wall(x) for x in np.atleast_1d(f)])
        Gw=rbw*(s.Sw*(1-ap_frac*0.75))/(rho*c)+2*s.Sz*(0.03/8)/(rho*c)
        return 1j*w*C+3/Zap+Gw
    def H(s,F,srcs,rcv):
        """complex pressure per unit total volume velocity. srcs: list of (pos, complex weight or callable(f)).
        returns (nF, nR)"""
        F=np.atleast_1d(np.asarray(F,float)); R=np.atleast_2d(rcv)
        pr=s.psi(R)/s.Lam  # (nR,M)
        wn2=(2*np.pi*s.ML[:,0])**2
        out=np.zeros((len(F),len(R)),complex)
        y0=s.Y0(F)
        for pos,g in srcs:
            ps=s.psi(np.array(pos,float))[0]
            gv=g(F) if callable(g) else np.full(len(F),g,complex)
            for i0 in range(0,len(F),64):
                Fc=F[i0:i0+64]; w=2*np.pi*Fc
                den=1/(wn2[None,:]-w[:,None]**2+2j*s.d[None,:]*w[:,None])  # (nf,M)
                modal=(rho*c**2/s.V)*1j*w[:,None]*((den*ps[None,:])@pr.T)
                out[i0:i0+64]+=gv[i0:i0+64,None]*(modal+1/y0[i0:i0+64,None])
        return out
def p_half(f,r=3.0): return rho*2*np.pi*np.asarray(f,float)/(2*np.pi*r)
def grid(z,nx=8,ny=8,x0=1.8,x1=5.2,y0=1.0,y1=4.8):
    return np.array([(x,y,z) for x in np.linspace(x0,x1,nx) for y in np.linspace(y0,y1,ny)])
# aperture sample points (2.1 m2 each, assumed 1.0 m wide x 2.1 m high, sill at floor): centre +- spread
def apertures(Lz):
    zs=[0.5,1.05,1.6]; o=[-0.35,0,0.35]
    return {'side y=0':np.array([(3.1+d,0.02,z) for d in o for z in zs]),
            'side y=5.8':np.array([(3.1+d,5.78,z) for d in o for z in zs]),
            'rear x=6.2':np.array([(6.18,2.9+d,z) for d in o for z in zs])}
