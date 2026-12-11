# Horn geometry helpers for the sound-room top study (horn-meh key).
# Computed values only; no simulation here.
import math
c=343.0
def conical_area(A0,x0,x): return A0*(1+x/x0)**2
def x0_for(A0,A1,L): return L/(math.sqrt(A1/A0)-1)
def keele_W(theta_deg,f): return 25300/(theta_deg*f)        # mouth dim (m) for pattern control to f
def keele_f(theta_deg,W): return 25300/(theta_deg*W)
def notch(d): return c/(4*d)                                   # quarter-wave closed-stub notch
def f_hm(fs,qts): return 2*fs/qts                              # Keele mass-corner of a horn-loaded cone
def helmholtz(S,V,L,r=None):
    if r is None: r=math.sqrt(S/math.pi)
    Le=L+1.7*r
    return c/(2*math.pi)*math.sqrt(S/(V*Le))
A0=math.pi*(0.0356/2)**2
print("1.4in throat area cm2 %.2f"%(A0*1e4))
# MEH-2: conical 0.55 m to 0.635x0.40
L=0.55;A1=0.635*0.40;x0=x0_for(A0,A1,L)
print("MEH2 x0 %.4f m, A(0.07)=%.1f cm2 A(0.10)=%.1f"%(x0,conical_area(A0,x0,0.07)*1e4,conical_area(A0,x0,0.10)*1e4))
for d in (0.05,0.07,0.10,0.15,0.20,0.25,0.30): print(" notch stub d=%.2f -> %.0f Hz"%(d,notch(d)))
for th,W in ((60,0.635),(40,0.40),(90,0.64),(40,0.66),(60,0.62),(45,0.45)): print(" pattern control %d deg with %.3f m -> %.0f Hz"%(th,W,keele_f(th,W)))
for n,fs,q in (("6NSM51",280,0.6),("8MDN51",70,0.2),("10NW64",59,0.26),("12NDL76",50,0.2),("15NW76",42,0.22)): print(" f_HM %s = %.0f Hz"%(n,f_hm(fs,q)))
# room geometry for coverage: stack at front-left corner (0,0) aimed 45 deg; listening area x 0.5-5.7, y 1.5-5.0; mouth centre height
for hm in (1.6,1.75):
  for (x,y) in ((0.5,1.5),(5.7,1.5),(0.5,5.0),(5.7,5.0),(3.1,3.25),(3.1,1.5)):
    az=math.degrees(math.atan2(y,x))-45; r=math.hypot(x,y)
    els=[math.degrees(math.atan2(hm-e,r)) for e in (0.3,0.9,1.6)]
    print(" hm %.2f pt(%.1f,%.1f) r=%.2f az_off=%+.0f el_down lying/seated/standing = %.0f/%.0f/%.0f"%(hm,x,y,r,az,*els))
