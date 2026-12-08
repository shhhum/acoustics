# Final computed tables for the horn-top study (key: horn-meh).
# Inputs: simulated runs run2.json (rev10 baseline set) and run4_sidebranch_meh3b.json (MEH3b override).
import json,math,cmath
from metrics import load,series
c=343.0
TARGET_1M=118+20*math.log10(3)   # 118 dB at 3 m -> 127.5 dB at 1 m (half-space, as simulated)
def band(s,lo,hi):
    pts=[p for p in s if lo<=p['f']<=hi]
    mean=10*math.log10(sum(10**(p['spl']/10) for p in pts)/len(pts))
    return pts,mean
R2={r['enclosureName']:r for r in load('run2.json')['results']}
R4={r['enclosureName']:r for r in load('run4_sidebranch_meh3b.json')['results']}
cases=[ # label, run, name, source, lo, hi, nominal load ohms, drivers in channel, Xmax mm, Pe total W
 ('MEH2 mids 4x6NSM51 (2s2p)',R2,'A MEH2 4x6NSM51 (throat muted)','mid',160,1000,8,4,2.8,1000),
 ('MEH3b low-mids 2x10NW64 (par)',R4,'B MEH3 4x6NSM51 + 2x10NW64','lowmid',100,250,4,2,6.0,600),
 ('MEH3b mids 4x6NSM51 (2s2p)',R4,'B MEH3 4x6NSM51 + 2x10NW64','mid',250,1000,8,4,2.8,1000),
 ('Kick bin 15NW76 FLH',R2,'C1 Kick bin 15NW76 FLH',None,100,400,8,1,8.0,600),
 ('Kick bin 12NDL76 FLH',R2,'C2 Kick bin 12NDL76 FLH',None,100,400,8,1,7.0,400),
 ('Horn mid 8MDN51 FLH',R2,'D Horn mid 8MDN51 FLH',None,300,1000,8,1,6.0,200),
 ('DR 12NDL76 vented 50L (2-way woofer)',R2,'E1 Baseline 12NDL76 vented 50L',None,90,1200,8,1,7.0,400),
 ('DR 15NW76 vented 90L (2-way woofer)',R2,'E2 Baseline 15NW76 vented 90L',None,90,1200,8,1,8.0,600),
 ('DR 10NW64 vented 25L (3-way low-mid)',R2,'E3 Baseline 10NW64 vented 25L',None,90,400,8,1,6.0,300),
 ('DR 8MDN51 sealed 6L (3-way mid)',R2,'E4 Baseline 8MDN51 sealed 6L',None,400,1500,8,1,6.0,200),
]
out=[]
print('%-38s %6s %6s %6s %7s %7s %7s %7s %6s %6s'%('band','sens','ripl','Zmin','V118','P118W','%Pe','x@lo mm','Xmax','gd@lo'))
for lab,R,name,sid,lo,hi,zl,n,xm,pe in cases:
    s=series(R[name],sid)
    pts,mean=band(s,lo,hi)
    rip=max(p['spl'] for p in pts)-min(p['spl'] for p in pts)
    zmin=min(p['Z'] for p in pts)
    g=10**((TARGET_1M-mean)/20)
    V=2.83*g; P=V**2/zl
    xlo=pts[0]['x']*1e3*g
    # verify drive voltage from I*|Z| at the band centre
    mid=pts[len(pts)//2]; vchk=(mid['I'] or 0)*mid['Z']
    print('%-38s %6.1f %6.1f %6.1f %7.1f %7.0f %6.0f%% %7.2f %6.1f %6.1f   (V check I*|Z| = %.2f V)'%(lab,mean,rip,zmin,V,P,100*P/pe,xlo,xm,pts[0]['gd'] or 0,vchk))
    out.append(dict(label=lab,band_Hz=[lo,hi],sens_dB_2V83_1m_halfspace=round(mean,1),ripple_dB=round(rip,1),Zmin_ohm=round(zmin,1),
                    V_for_118dB_at_3m=round(V,1),P_W_nominal=round(P),x_mm_at_band_low=round(xlo,2),Xmax_mm=xm,gd_ms_at_band_low=round(pts[0]['gd'] or 0,1)))
json.dump(out,open('band_table.json','w'),indent=1)

# ---------- vertical lobing / point-source coherence ----------
print('\nTwo-source crossover lobing (equal level, in phase on the far reference axis):')
def lobing(name,h_lo,h_hi,fx,h_mouth_ref=None):
    lam=c/fx; d=h_hi-h_lo
    th=math.degrees(math.asin(lam/(2*d))) if lam/(2*d)<=1 else None
    # listener check: align arrival at reference seat (4.5 m, ear 0.9 m)
    ref=(4.5,0.9)
    def r(h,p): return math.hypot(p[0],h-p[1])
    t0=r(h_hi,ref)-r(h_lo,ref)
    rows=[]
    for p in ((1.5,0.3),(1.5,0.9),(1.5,1.6),(3.0,0.3),(3.0,1.6),(5.0,0.3),(5.0,1.6),(7.5,0.9)):
        dd=(r(h_hi,p)-r(h_lo,p))-t0
        ph=2*math.pi*dd/lam
        s=20*math.log10(abs(1+cmath.exp(1j*ph))/2)
        rows.append((p,dd,s))
    print(' %-40s d=%.2f m XO %4.0f Hz first null +/-%s deg; seat errors: '%(name,d,fx,('%.0f'%th) if th else 'none')+
          ' '.join('(%.1f,%.1f):%+.1f'%(p[0],p[1],s) for p,dd,s in rows))
    return dict(name=name,spacing_m=d,xo_Hz=fx,first_null_deg=(round(th) if th else None),seat_sum_dB={('%.1fm/%.1fm'%p):round(s,1) for p,dd,s in rows})
lob=[]
lob.append(lobing('2-way DR: 12in + 1.4in horn (top on 1.2 m sub)',1.40,1.78,1200))
lob.append(lobing('3-way DR: 10in low-mid / 8in mid',1.35,1.62,400))
lob.append(lobing('3-way DR: 8in mid / CD horn',1.62,1.85,1500))
lob.append(lobing('Kick bin / mid-high horn (1.0 m sub)',1.27,1.75,300))
lob.append(lobing('Kick bin / mid-high horn (1.2 m sub, tight)',1.47,1.85,300))
lob.append(lobing('Horn mid 8in / CD horn (stacked mouths)',1.55,1.85,1000))
lob.append(lobing('MEH: entries in-line along axis (lateral offset ~0.05 m)',1.60,1.65,1000))
json.dump(lob,open('lobing.json','w'),indent=1)

# ---------- pattern control ----------
print('\nKeele pattern-control lower limit f = 25300/(theta*W):')
pc=[]
for lab,th,W in (('MEH2 60deg H, 0.635 m',60,0.635),('MEH2 40deg V, 0.40 m',40,0.40),('MEH3 60deg H, 0.62 m',60,0.62),('MEH3 40deg V, 0.66 m',40,0.66),
                 ('90deg H in 0.64 m (2-pt full-room)',90,0.64),('Danley SH50 50deg, 0.71 m (datasheet size)',50,0.71),('kick bin 0.62 m H (90deg)',90,0.62),
                 ('8in horn mid 0.45 m H (90deg)',90,0.45),('1.4in CD horn 0.30 m H (90deg)',90,0.30),('1.4in CD horn 0.20 m V (40deg)',40,0.20)):
    f=25300/(th*W); pc.append(dict(label=lab,f_Hz=round(f))); print(' %-45s %5.0f Hz'%(lab,f))
json.dump(pc,open('pattern_control.json','w'),indent=1)
