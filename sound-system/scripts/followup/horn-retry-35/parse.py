"""Parse a saved 00 Simulator get_simulation_results (curve/full profile) JSON file.
Usage: python3 parse.py <file> [Vref=90] [P_used_W=2454.5]
Assumes inputPower 2454.5 W == 90 Vrms at the coil (verified vs vent2.py lumped model: REF 39 Hz
126.42 dB / 13.79 mm sim vs 126.38 dB / 13.95 mm-peak lumped at 90 V)."""
import json, sys, math
import numpy as np

def segvol(s):
    L,a1,a2=s['length'],s['throatArea'],s['mouthArea']; p=s.get('profile','conical')
    if abs(a1-a2)<1e-9: return L*a1
    if p=='exponential': return L*(a2-a1)/math.log(a2/a1)
    if p=='parabolic': return L*(a1+a2)/2
    return L/3*(a1+math.sqrt(a1*a2)+a2)
def netvol(enc):
    segs=enc.get('hornSegments') or []
    v=sum(segvol(s) for s in segs); L=sum(s['length'] for s in segs)
    aux=((enc.get('hornParaflex') or {}).get('segments')) or []
    va=sum(segvol(s) for s in aux)
    return v,va,L

fn=sys.argv[1]
d=json.load(open(fn))
FQ=[25,30,35,40,45,50,60,80,100]
for r in d['results']:
    res=r['result']; fr=res['frequencyResponse']
    f=np.array([p['frequency'] for p in fr]); spl=np.array([p['spl'] for p in fr])
    x=np.array([p['excursion'] for p in fr])*1e3; gd=np.array([p.get('groupDelay') or np.nan for p in fr])
    z=np.array([p.get('impedance') or np.nan for p in fr])
    P=res['config']['inputPower']; Re=res['config']['driver']['Re']; V=math.sqrt(P*Re); XL=11.5 if '21DS115' in res['config']['driver']['model'] else 15.0
    eq=res['config'].get('eq')
    print(f"\n=== {r['enclosureName']}  (drive {V:.1f} V; eq={[ (q['filterType'],q['frequency']) for q in (eq or {}).get('filters',[]) if q.get('enabled')]})")
    enc=res['config'].get('enclosure',{})
    if enc.get('type')=='horn':
        v,va,L=netvol(enc); print("  path %.2f m, net main %.0f L + aux %.0f L = %.0f L; taps f=%s r=%s"%(L,v*1e3,va*1e3,(v+va)*1e3,enc.get('hornFrontTapPosition'),enc.get('hornRearTapPosition')))
    s=r['summary']; print("  summary f3=%.1f f10=%.1f peakX=%.1fmm"%(s.get('f3',np.nan),s.get('f10',np.nan),s.get('peakExcursion',0)*1e3))
    it=lambda arr,q: float(np.interp(math.log(q),np.log(f),arr))
    print("  f    SPL90  x90mm  V@Xlim(%.1fmm)  M=min(SPL90,SPL@Xlim)  GDms   |Z|"%XL)
    for q in FQ:
        sp=it(spl,q); xx=it(x,q); g=it(gd,q); zz=it(z,q)
        v15=V*XL/xx; sl=sp+20*math.log10(min(1,XL/xx))
        print(f"  {q:3d} {sp:6.1f} {xx:6.1f} {v15:6.1f} {sl:7.1f} {g:7.1f} {zz:6.1f}")
    # ripple 35-90
    m=(f>=35)&(f<=90); print("  ripple35-90 = %.1f dB (max %.1f @%.0f, min %.1f @%.0f)"%(spl[m].max()-spl[m].min(),spl[m].max(),f[m][spl[m].argmax()],spl[m].min(),f[m][spl[m].argmin()]))
    m=(f>=30)&(f<=90); print("  ripple30-90 = %.1f dB"%(spl[m].max()-spl[m].min()))
    # f3/f10 relative to mean 40-80
    ref=np.mean(spl[(f>=40)&(f<=80)])
    def fx(db):
        idx=np.where(spl>=ref-db)[0]; return f[idx[0]] if len(idx) else np.nan
    print("  ref(40-80 mean)=%.1f  F3'=%.1f F6'=%.1f F10'=%.1f"%(ref,fx(3),fx(6),fx(10)))
    mz=(f>=20)&(f<=200); print("  Zmin(20-200)=%.2f ohm @%.0f Hz"%(np.nanmin(z[mz]),f[mz][np.nanargmin(z[mz])]))
    # out-of-band: peaks above 90 Hz
    mo=(f>90); 
    if mo.any():
        ff=f[mo]; ss=spl[mo]
        pk=[(ff[i],ss[i]) for i in range(1,len(ss)-1) if ss[i]>ss[i-1] and ss[i]>ss[i+1]]
        nt=[(ff[i],ss[i]) for i in range(1,len(ss)-1) if ss[i]<ss[i-1] and ss[i]<ss[i+1]]
        print("  peaks>90:",[(round(a),round(b,1)) for a,b in pk][:6]); print("  notches>90:",[(round(a),round(b,1)) for a,b in nt][:6])
    # max x below 30 Hz
    mb=f<30; print("  max x below 30 Hz = %.1f mm @%.0f Hz"%(x[mb].max(), f[mb][x[mb].argmax()]))
