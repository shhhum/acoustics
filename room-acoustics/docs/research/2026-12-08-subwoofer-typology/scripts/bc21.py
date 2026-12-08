import math
rho=1.204; c=343
D={ # name: Fs,Re,Qes,Qms,Qts,Vas_L,Sd_cm2,Xmax_mm,Xvar_mm,Bl,Mms_g,Le_mH,AES_W,sens
'21DS115-4':(32,2.1,0.22,9.8,0.21,219,1620,15,11.5,28.6,409,2.3,1700,100),
'21DS115-8':(34,5.1,0.28,10.2,0.27,204,1620,16.5,13.5,39.3,404,4.9,1700,99),
'21SW115-4':(33,3.6,0.37,7.7,0.36,278,1680,14,15,24.8,335,1.7,1700,97),
'21SW115-8':(30,5.4,0.39,10.9,0.37,318,1680,14,16,30.1,342,2.1,1700,97),
'21SW150-4':(29,3.0,0.27,8.1,0.26,254,1680,15,16,32.6,494,1.3,1500,95),
'21SW152-8':(32,6.0,0.38,6.4,0.36,200,1680,15,16,39.0,450,2.2,2000,96),
'21SW152-4':(32,3.3,0.31,7.0,0.30,200,1680,15,16,32.5,460,1.5,2000,96),
'21IPAL-1':(37,0.7,0.22,4.9,0.21,155,1680,22,15,19.1,487,0.5,2500,99),
'18DS115-8':(30,5.0,0.21,4.3,0.20,168,1210,16.5,14,39.0,330,3.85,1700,98),
'18SW115-8':(32,5.3,0.32,5.6,0.30,187,1210,14,16,30.3,275,1.9,1700,97),
'18TBW100-8':(35,5.3,0.41,8.0,0.39,175,1210,12,14,26.4,245,2.45,1500,96),
}
def spl(Vd_m3,f,r=1.0,half=True):
    p=rho*(2*math.pi*f)**2*Vd_m3/((2 if half else 4)*math.pi*r)
    return 20*math.log10(p/math.sqrt(2)/2e-5)
print(f"{'model':12s} EBP  Bl2/Re  Bl/sqrtRe  Vd(Xmax)L Vd(min)L SPL30 SPL40 (Xmax, half,1m) SPL30/40 @min(Xmax,Xvar)  Mmd/Sd  Fs*Qts-check")
for k,v in D.items():
    Fs,Re,Qes,Qms,Qts,Vas,Sd,X,Xv,Bl,Mms,Le,P,s=v
    Sd_m=Sd*1e-4; Vd=Sd_m*X*1e-3; Vdm=Sd_m*min(X,Xv)*1e-3
    # consistency: Fs from Mms & Cms(Vas)
    Cms=Vas*1e-3/(rho*c**2*Sd_m**2); Fs_c=1/(2*math.pi*math.sqrt(Mms*1e-3*Cms))
    Qes_c=2*math.pi*Fs*Mms*1e-3*Re/Bl**2
    print(f"{k:12s} {Fs/Qes:5.0f} {Bl**2/Re:6.0f} {Bl/math.sqrt(Re):6.1f} {Vd*1e3:6.2f} {Vdm*1e3:6.2f}  {spl(Vd,30):5.1f} {spl(Vd,40):5.1f}   {spl(Vdm,30):5.1f} {spl(Vdm,40):5.1f}  Fs_calc={Fs_c:4.1f} Qes_calc={Qes_c:4.2f}  Mms/Sd={Mms/Sd*1e1:4.2f}kg/m2")
