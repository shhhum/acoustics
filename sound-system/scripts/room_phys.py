import numpy as np

def brentq(fn,a,b):
    fa=fn(a)
    for _ in range(100):
        m=(a+b)/2; fm=fn(m)
        if (fm>0)==(fa>0): a,fa=m,fm
        else: b=m
    return (a+b)/2

c=343.;rho=1.2;Lx,Ly,Lz=6.2,5.8,2.9;V=Lx*Ly*Lz
Sx=Ly*Lz;Sy=Lx*Lz;Sz=Lx*Ly
def alpha_wall(f):
    # diffuse absorption = 1-R (given), plus apertures folded in separately
    if f<30: return 0.40
    if f<50: return 0.45
    if f<100: return 0.59
    if f<150: return 0.79
    return 0.89
def paris(z):
    th=np.linspace(0,np.pi/2,2001); a=4*z*np.cos(th)/(z*np.cos(th)+1)**2
    return np.trapezoid(a*np.sin(2*th),th)
def rebeta_from_alpha(a):
    # resistive locally-reacting fit, choose z>1.6 branch (high-impedance)
    z=brentq(lambda z: paris(z)-a,1.6,500); return 1/z, z
for a in [0.40,0.45,0.59,0.79]:
    b,z=rebeta_from_alpha(a); print(f"alpha_st={a}: z={z:.2f} Re(beta)={b:.3f} alpha_n={4*z/(z+1)**2:.2f}")
ap_frac=0.09; beta_ap=0.12
def rb_wall(f):
    return (1-ap_frac*0.75)*rebeta_from_alpha(min(alpha_wall(f),0.9))[0]+ap_frac*0.75*beta_ap
def delta(n,f,rigid=False,afloor=0.03):
    nx,ny,nz=n
    bw = 0.05/8 if rigid else rb_wall(f)
    bf = (0.05 if rigid else afloor)/8
    r=lambda k: 2 if k else 1
    return c/(2*V)*(bw*2*Sx*r(nx)+bw*2*Sy*r(ny)+bf*2*Sz*r(nz))
modes=[]
for nx in range(0,8):
  for ny in range(0,8):
    for nz in range(0,4):
      if nx==ny==nz==0: continue
      f=c/2*np.sqrt((nx/Lx)**2+(ny/Ly)**2+(nz/Lz)**2)
      modes.append((f,(nx,ny,nz)))
modes.sort()
print("\nMode list <120 Hz: f, index, type, damped delta, Q, T60 | rigid Q,T60 | ray-bound for axial")
for f,n in modes:
  if f>120: break
  t={1:'axial',2:'tang',3:'obl'}[sum(1 for k in n if k)]
  d=delta(n,f); dr=delta(n,f,True)
  print(f"{f:6.1f} {n} {t:5s} d={d:5.1f} Q={2*np.pi*f/(2*d):5.1f} T60={6.91/d:4.2f}s | rigid Q={2*np.pi*f/(2*dr):5.0f} T60={6.91/dr:4.2f}s")
# vertical ray bound
for af in [0.02,0.05]:
  R=1-af; d=c*(-np.log(R*R))/(4*Lz); print(f"vertical axial ray bound floor/ceil alpha={af}: delta={d:.2f} T60={6.91/d:.1f}s Q={2*np.pi*59.1/(2*d):.0f}")
# sabine/eyring per band
S=2*(Sx+Sy+Sz); Sw=2*(Sx+Sy)
for f,a_ap in [(25,0.2),(40,0.3),(70,0.5),(120,0.8)]:
  aw=alpha_wall(f); A=Sw*(1-ap_frac)*aw+Sw*ap_frac*a_ap+2*Sz*0.03
  am=A/S; Ts=0.161*V/A; Te=0.161*V/(-S*np.log(1-am))
  print(f"{f}Hz: A={A:.1f} m2 abar={am:.2f} T_sab={Ts:.2f} T_eyr={Te:.2f} fs={2000*np.sqrt(Ts/V):.0f}/{2000*np.sqrt(Te/V):.0f}")
# modal overlap
for f in [40,60,80,100,120,150]:
  ns=[d for fm,d in [(fm,delta(n,fm)) for fm,n in modes] if abs(fm-f)<10]
  dm=np.mean([delta(n,fm) for fm,n in modes if abs(fm-f)<10])
  nd=4*np.pi*V*f**2/c**3+np.pi*S*f/(2*c**2)+ (4*(Lx+Ly+Lz))/(8*c)
  print(f"f={f}: modal density {nd:.3f}/Hz, mean delta {dm:.1f}, B=delta/pi {dm/np.pi:.1f} Hz, M={nd*dm/np.pi:.2f}, count +-10Hz={len(ns)}")
