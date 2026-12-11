import numpy as np
rho,c=1.2,343.0
drivers={
 '21DS115-4':dict(Re=2.1,Le=0.0023,Bl=28.6,Mms=0.409,Cms=6.011e-5,Rms=8.417,Sd=0.162,Xmax=0.015,Pe=1700,Zn=4),
 '21SW152-4':dict(Re=3.3,Le=0.0015,Bl=32.5,Mms=0.46,Cms=5.104e-5,Rms=13.56,Sd=0.168,Xmax=0.015,Pe=2000,Zn=4),
 '21IPAL-1':dict(Re=0.7,Le=0.0005,Bl=19.1,Mms=0.487,Cms=3.956e-5,Rms=22.64,Sd=0.168,Xmax=0.022,Pe=2500,Zn=1),
}
def resp(d,f,V,box):
    w=2*np.pi*f; Ze=d['Re']+1j*w*d['Le']
    pg=V*d['Bl']/(d['Sd']*Ze)
    Zae=d['Bl']**2/(d['Sd']**2*Ze)
    Zas=(d['Rms']+1j*w*d['Mms']+1/(1j*w*d['Cms']))/d['Sd']**2
    # front radiation mass approx (piston in baffle) 
    a=np.sqrt(d['Sd']/np.pi); Mar=0.85*rho/(np.pi*a)*0.5*2 # crude both sides ~ 
    Zr=1j*w*Mar
    if box[0]=='sealed':
        Cab=box[1]/(rho*c**2); Zb=1/(1j*w*Cab)
        Ud=pg/(Zae+Zas+Zb+Zr); Uout=Ud
    else:
        Vb,fb,QL=box[1],box[2],7
        Cab=Vb/(rho*c**2); wb=2*np.pi*fb; Map=1/(wb**2*Cab); Ral=QL*wb*Map
        Yb=1j*w*Cab+1/(1j*w*Map+1e-9)+1/Ral; Zb=1/Yb
        Ud=pg/(Zae+Zas+Zb+Zr); pb=Ud*Zb; Uout=pb*1j*w*Cab
    x=abs(Ud)/(w*d['Sd'])  # peak if V is peak
    I=abs((V-d['Bl']*Ud*d['Sd'])/Ze)
    p1=rho*w*abs(Uout)/(2*np.pi*1.0)  # half-space 1 m, peak
    return x,I,p1
def spl(ppk): return 20*np.log10(ppk/np.sqrt(2)/2e-5)
boxes={'sealed 200L':('sealed',0.200),'sealed 120L':('sealed',0.120),
       'reflex 250L fb33':('reflex',0.250,33),'reflex 200L fb36':('reflex',0.200,36)}
for dn,d in drivers.items():
    Vrated=np.sqrt(d['Pe']*d['Zn'])
    print(f"\n== {dn}  AES {d['Pe']}W into {d['Zn']}ohm nominal -> {Vrated:.1f} Vrms ({Vrated*1.414:.0f} Vpk); Re={d['Re']}")
    for bn,b in boxes.items():
        row=[]
        for f in (30,35,40,50):
            # find Vrms giving Xmax peak
            x1,_,_=resp(d,f,np.sqrt(2)*1.0,b)
            Vx=d['Xmax']/x1  # Vrms for Xmax
            Vuse=min(Vx,Vrated)
            x,I,p=resp(d,f,np.sqrt(2)*Vuse,b)
            Irms=I/np.sqrt(2); Pre=Irms**2*d['Re']; Pnom=Vuse**2/d['Zn']
            lim='Xmax' if Vx<Vrated else 'therm'
            row.append(f"{f}Hz: Vx={Vx:5.1f}Vrms (P@Znom={Vx**2/d['Zn']:6.0f}W) lim={lim} SPL1m={spl(p):5.1f} x={x*1000:4.1f}mm I2Re={Pre:5.0f}W")
        print(' ',bn); [print('    ',r) for r in row]
