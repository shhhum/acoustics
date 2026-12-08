import numpy as np
exec(open('room_phys.py').read().split("modes=[]")[0])
# mode list up to 400 Hz
ML=[]
for nx in range(0,16):
  for ny in range(0,15):
    for nz in range(0,8):
      if nx==ny==nz==0: continue
      fn=c/2*np.sqrt((nx/Lx)**2+(ny/Ly)**2+(nz/Lz)**2)
      if fn<450: ML.append((fn,nx,ny,nz))
ML=np.array(ML)
# precompute delta per mode, evaluated at mode freq (damped and rigid)
dD=np.array([delta((int(a),int(b),int(cc)),f) for f,a,b,cc in ML])
dR=np.array([delta((int(a),int(b),int(cc)),f,True) for f,a,b,cc in ML])
Lam=np.prod(np.where(ML[:,1:]>0,0.5,1.0),axis=1)
def psi(p):
    x,y,z=p
    return np.cos(ML[:,1]*np.pi*x/Lx)*np.cos(ML[:,2]*np.pi*y/Ly)*np.cos(ML[:,3]*np.pi*z/Lz)
S=2*(Sx+Sy+Sz); Sw=2*(Sx+Sy)
# zero-order (pressure-chamber) mode with leak: lumped
Sap_each=6.3/3; a_eq=np.sqrt(Sap_each/np.pi); leff=0.234+2*0.85*a_eq
def Y0(f,rigid=False):
    w=2*np.pi*f; C=V/(rho*c**2)
    if rigid: return 1j*w*C + (0.05/8)*S/(rho*c)
    k=w/c; Rr=rho*c*(k*a_eq)**2/2/Sap_each  # outer radiation resistance (acoustic ohms)
    Zap=Rr+1j*w*rho*leff/Sap_each
    Gw=rb_wall(f)*(Sw*(1-ap_frac*0.75))/(rho*c) + 2*Sz*(0.03/8)/(rho*c)
    return 1j*w*C + 3/Zap + Gw
fH=c/(2*np.pi)*np.sqrt(3*Sap_each/(V*leff))
print(f"Helmholtz (room+3 openings) fH={fH:.1f} Hz, leff={leff:.2f} m")
def p_room(f,srcs,rcv,rigid=False,U=1.0):
    w=2*np.pi*f; d=dR if rigid else dD
    tot=0
    for s,g in srcs:
        num=psi(s)*psi(rcv)/Lam
        modal=(rho*c**2/V)*1j*w*U*g*np.sum(num/(ML[:,0]**2*(2*np.pi)**2-w**2+2j*d*w))
        tot+=modal+U*g/Y0(f,rigid)
    return tot
def p_half(f,r,U=1.0):
    w=2*np.pi*f; return rho*w*U/(2*np.pi*r)
# listening grid (front wall x=0 is 5.8 m wide face; tops at (0.3,0.3) & (0.3,5.5))
xs=np.linspace(1.8,5.2,7); ys=np.linspace(1.0,4.8,7)
def grid(z): return [(x,y,z) for x in xs for y in ys]
F=np.arange(18,121,1.0)
srcz=0.35
P={
 'A 1 sub front-wall centre':[((0.35,2.9,srcz),1)],
 'B 2 subs front corners':[((0.35,0.35,srcz),.5),((0.35,5.45,srcz),.5)],
 'C 2 subs front+back wall centres':[((0.35,2.9,srcz),.5),((5.85,2.9,srcz),.5)],
 'D 4 subs wall midpoints':[((0.35,2.9,srcz),.25),((5.85,2.9,srcz),.25),((3.1,0.35,srcz),.25),((3.1,5.45,srcz),.25)],
 'E 4 subs corners':[((0.35,0.35,srcz),.25),((0.35,5.45,srcz),.25),((5.85,0.35,srcz),.25),((5.85,5.45,srcz),.25)],
 'F 2 subs front, quarter-width':[((0.35,1.45,srcz),.5),((0.35,4.35,srcz),.5)],
 'G 2 subs front centre stacked z=.725/2.175':[((0.35,2.9,0.725),.5),((0.35,2.9,2.175),.5)],
}
for rigid in [False,True]:
  print("\n==== RIGID (alpha 0.05)" if rigid else "\n==== DAMPED (given wall data)")
  for zrec,lab in [(1.6,'standing ear 1.6m'),(0.9,'seated ear 0.9m')]:
    print(f"-- receivers {lab}; total U normalised; gain = spatial-mean in-room SPL minus half-space SPL at 3 m")
    for name,srcs in P.items():
      L=np.array([[20*np.log10(abs(p_room(f,srcs,r,rigid))) for f in F] for r in grid(zrec)])
      ref=20*np.log10(p_half(F,3.0))
      pm=10*np.log10(np.mean(10**(L/10),axis=0))-ref
      sd=np.std(L,axis=0)
      band=lambda a,b: (F>=a)&(F<=b)
      def rng(a,b):
          m=L[:,band(a,b)].mean(axis=0) # unused
      out=[]
      for a,b in [(20,25),(28,32),(38,42),(48,52),(58,62),(78,82)]:
          out.append(f"{np.mean(pm[band(a,b)]):+5.1f}")
      # seat-to-seat: std over seats of per-seat mean level 30-80Hz; and mean std across freqs
      sdm=np.mean(sd[band(30,80)])
      # spatial-avg flatness 30-80
      flat=np.std(pm[band(30,80)])
      print(f"{name:42s} gain@20-25,30,40,50,60,80: {' '.join(out)} | seat-sd(30-80) {sdm:4.1f} dB | avg-resp sd(30-80) {flat:4.1f} dB")
