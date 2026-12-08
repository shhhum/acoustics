import math, cmath
rho=1.204; c=343
D={
'21DS115-4':(32,2.1,0.22,9.8,219,1620,15,11.5,28.6,409,2.3,1700,4),
'21DS115-8':(34,5.1,0.28,10.2,204,1620,16.5,13.5,39.3,404,4.9,1700,8),
'21SW115-8':(30,5.4,0.39,10.9,318,1680,14,16,30.1,342,2.1,1700,8),
'21SW152-4':(32,3.3,0.31,7.0,200,1680,15,16,32.5,460,1.5,2000,4),
'21SW152-8':(32,6.0,0.38,6.4,200,1680,15,16,39.0,450,2.2,2000,8),
'21IPAL-1':(37,0.7,0.22,4.9,155,1680,22,15,19.1,487,0.5,2500,1),
'18DS115-8':(30,5.0,0.21,4.3,168,1210,16.5,14,39.0,330,3.85,1700,8),
'18SW115-8':(32,5.3,0.32,5.6,187,1210,14,16,30.3,275,1.9,1700,8),
'18TBW100-8':(35,5.3,0.41,8.0,175,1210,12,14,26.4,245,2.45,1500,8),
}
def sim(name,Vb_L,Fb,f,V,Ql=10):
    Fs,Re,Qes,Qms,Vas,Sd,X,Xv,Bl,Mms,Le,P,Zn=D[name]
    Sd*=1e-4; Mms*=1e-3; Vb=Vb_L*1e-3
    Cms=Vas*1e-3/(rho*c**2*Sd**2); Rms=2*math.pi*Fs*Mms/Qms
    w=2*math.pi*f; Ze=Re+1j*w*Le*1e-3*0.5  # crude: half of Le effective at LF (semi-inductance) -- minor below 100 Hz
    Cab=Vb/(rho*c**2)
    Zd=(Bl**2/Ze + Rms + 1j*w*Mms + 1/(1j*w*Cms))/Sd**2
    if Fb:
        Map=1/((2*math.pi*Fb)**2*Cab); Ral=Ql*2*math.pi*Fb*Map
        Yb=1j*w*Cab+1/(1j*w*Map)+1/Ral
    else:
        Yb=1j*w*Cab
    Zb=1/Yb
    Pg=V*Bl/(Ze*Sd)
    Ud=Pg/(Zd+Zb); Pb=Ud*Zb
    Urad=Ud-Pb*(1j*w*Cab)-(Pb/Ral if Fb else 0)
    p=rho*w*abs(Urad)/(2*math.pi*1.0)
    x=abs(Ud)/(w*Sd)
    return 20*math.log10(p/2e-5), x  # V treated as rms => p rms; x rms
def maxspl(name,Vb,Fb,f,useXvar=True):
    Fs,Re,Qes,Qms,Vas,Sd,X,Xv,Bl,Mms,Le,P,Zn=D[name]
    Xl=(min(X,Xv) if useXvar else X)*1e-3
    Vth=math.sqrt(P*Zn)
    s1,x1=sim(name,Vb,Fb,f,1.0)
    Vx=Xl/(x1*math.sqrt(2))  # sine: peak = sqrt2 * rms
    V=min(Vth,Vx)
    return s1+20*math.log10(V), ('X' if Vx<Vth else 'T'), s1+20*math.log10(2.83)
cases=[('21DS115-4',130,40),('21DS115-4',200,33),('21DS115-8',170,40),('21SW115-8',250,32),('21SW152-4',190,33),('21SW152-8',190,33),('21IPAL-1',200,40),
       ('18DS115-8',100,40),('18SW115-8',150,35),('18TBW100-8',200,32),('21SW115-8',150,None),('21SW152-8',150,None)]
fs=[25,28,30,35,40,50,63,80,100]
print("case".ljust(24)+"".join(f"{f:>9d}" for f in fs))
for n,Vb,Fb in cases:
    row=[]; row2=[]
    for f in fs:
        m,lim,s283=maxspl(n,Vb,Fb,f)
        row.append(f"{m:6.1f}{lim}  "); row2.append(f"{s283:6.1f}   ")
    print(f"{n} {Vb}L/{Fb}".ljust(24)+"".join(row))
    print("  2.83V sens".ljust(24)+"".join(row2))
