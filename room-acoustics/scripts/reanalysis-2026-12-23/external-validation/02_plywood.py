"""Single-leaf plywood TL: simulator PlateLayer vs published values."""
from common import *
import csv
def simR(h,m,E=8e9,eta=.03,centres=TO,frac=3,lim=78.):
    f=np.concatenate([c*2**((np.arange(12)+.5)/12/frac-1/(2*frac)) for c in centres])
    D=mat.plate_bending_stiffness(E,h,.3,eta); th,w=tmm.paris_angles(512,lim)
    tau=(np.abs(tmm.transmission_coefficient([tmm.PlateLayer(m,D)],f,th))**2)@w
    return -10*np.log10(tau.reshape(len(centres),-1).mean(1)), mat.critical_frequency(m,D)
def rating(c,R):  # ISO 717-1 Rw on 100-3150
    ref=np.array([33,36,39,42,45,48,51,52,53,54,55,56,56,56,56,56]);b=np.array([100,125,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500,3150])
    r=np.array([R[list(c).index(x)] for x in b])
    return max(k+52 for k in range(-52,30) if np.maximum(ref+k-np.round(r,1),0).sum()<=32)
rows=[]
# K21 birch, 14.5 kg/m2, 2.6 m2, ISO 10140-2; read off Fig 3 by eye, +-0.5 dB (Kinnari, Inter-Noise 2014)
c=TO[3:]; K21=np.array([23.6,22.5,23.3,21.7,21.3,24.1,26.2,26.6,27.3,28.2,27.3,23.7,25.4,28.1,30.8,32.7,35.9,38.2])
R,fc=simR(.021,14.5,centres=c); Rf,fcf=simR(.021,14.5,E=8e9*(808/1250)**2,centres=c)
print("Rw check digitised:",rating(c,K21),"(paper 28); sim",rating(c,R)); print("fc sim",round(fc),"paper 1250")
print("K21 f   ",c.astype(int)); print("meas    ",K21); print("sim     ",R.round(1)); print("diff    ",(R-K21).round(1))
# E that reproduces fc=1250
E125=8e9*(fc/1250)**2; R2,fc2=simR(.021,14.5,E=E125,centres=c); print(f"E for fc=1250: {E125/1e9:.2f} GPa -> diff",(R2-K21).round(1))
S=2.6; sew=-10*np.log10(np.log(2*np.pi*c/343*np.sqrt(S))); ml=20*np.log10(14.5*c)-42+sew
print("mass law + Sewell(2.6m2) - meas",(ml-K21)[:9].round(1)); m=c<=630; print("bias 100-630: sim",(R-K21)[m].mean().round(1),"rms",np.sqrt(((R-K21)[m]**2).mean()).round(1),"| 800-5000 default E",(R-K21)[~m].mean().round(1),"| E fitted",(R2-K21)[~m].mean().round(1))
rows+= [["K21 21mm 14.5kg/m2",int(a),b,round(x,1)] for a,b,x in zip(c,K21,R)]
# Birch 100-3200 mean of single panels (manufacturer)
for h,ref in((.0065,20.0),(.018,23.8),(.024,25.3)):
    cc=TO[3:19]
    for rho in(600,690):
        R,fc=simR(h,rho*h,centres=cc); print(f"birch {h*1e3} mm rho {rho}: mean R 100-3150 sim {R.mean():.1f} vs {ref}, fc {fc:.0f}")
    rows.append([f"birch {h*1e3} mm mean100-3200","-",ref,round(R.mean(),1)])
o=np.array([31.5,63,125,250,500,1000,2000,4000])
for h,m,ref in((.00635,4.88,[0,2,7,12,17,18,19,22]),(.0127,9.77,[2,7,12,17,18,19,22,30])):
    R,fc=simR(h,m,centres=o,frac=1); print("UFC table",h,"ref",ref,"sim",R.round(1),"fc",round(fc)); rows+=[[f"UFC C-13 {h*1e3:.1f}mm",a,b,round(x,1)] for a,b,x in zip(o,ref,R)]
print("fc*t: sim rho600 E8 =",round(mat.critical_frequency(6,mat.plate_bending_stiffness(8e9,.01,.3))*10)," Hz.mm ; CBD-239 21700 ; Kinnari 21mm birch",1250*21)
csv.writer(open(OUT/"plywood_TL.csv","w",newline="")).writerows([["panel","f","published","sim"]]+rows)
