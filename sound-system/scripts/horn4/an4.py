import json,sys,math
d=json.load(open(sys.argv[1]))
only=sys.argv[2:] 
def interp(fr,key,f):
    for a,b in zip(fr,fr[1:]):
        if a['frequency']<=f<=b['frequency']:
            t=(f-a['frequency'])/(b['frequency']-a['frequency'])
            va,vb=a.get(key),b.get(key)
            if va is None or vb is None: return None
            return va+(vb-va)*t
print('run',d.get('runId'),'rev',d.get('revision'))
for res in d['results']:
    if only and not any(o in res['enclosureName'] for o in only): continue
    r=res['result']; s=r['summary']; fr=r['frequencyResponse']; cfg=r['config']
    P=cfg['inputPower']
    print('==',res['enclosureName'],'| P=',P,'W | N=',cfg.get('driverCount'),'| issues:',res.get('portVolumeIssues'))
    print(' summary', {k:(round(v,2) if isinstance(v,float) else v) for k,v in s.items()})
    for f in (20,25,28,30,32,35,40,45,50,60,70,80,100,120,150,200):
        sp=interp(fr,'spl',f); mx=interp(fr,'maxSpl',f); mm=interp(fr,'maxSplMechanical',f); mt=interp(fr,'maxSplThermal',f)
        ex=interp(fr,'excursion',f); gd=interp(fr,'groupDelay',f); z=interp(fr,'impedance',f); pv=interp(fr,'portVelocity',f)
        lim='X' if mm<mt else 'T'
        print('  %4.0fHz 1Wn %5.1f maxSPL %5.1f[%s] exc@P %4.1fmm gd %5.1fms Z %5.2f'%(f,sp-10*math.log10(P),mx,lim,ex*1000,gd,z) + (' pv@P %.1f'%pv if pv else ''))
    band=[p for p in fr if 25<=p['frequency']<=100]
    m=min(band,key=lambda p:p['maxSpl']); print(' maxSPL 25-100 min %.1f@%.0f; 30-100 min %.1f'%(m['maxSpl'],m['frequency'],min(p['maxSpl'] for p in fr if 30<=p['frequency']<=100)))
    pb=[p['spl'] for p in fr if 35<=p['frequency']<=100]; print(' ripple 35-100: %.1f dB'%(max(pb)-min(pb)))
    pb=[p['spl'] for p in fr if 30<=p['frequency']<=100]; print(' ripple 30-100: %.1f dB'%(max(pb)-min(pb)))
    zz=[p for p in fr if 15<=p['frequency']<=300]; zm=min(zz,key=lambda p:p['impedance']); print(' Zmin %.2f@%.0f'%(zm['impedance'],zm['frequency']))
    up=[p for p in fr if 100<p['frequency']<=500]; um=max(up,key=lambda p:p['spl']); print(' peak>100 1Wn %.1f@%.0f'%(um['spl']-10*math.log10(P),um['frequency']))
    xm=[p['frequency'] for p in fr if p['excursion']>0.015 and p['frequency']<60]
    print(' exc>Xmax@P below60:', ('%.1f-%.1f'%(min(xm),max(xm))) if xm else 'none')
    g=max(((p['frequency'],p['groupDelay']) for p in fr if 20<=p['frequency']<=120),key=lambda x:x[1]); print(' maxGD20-120 %.1fms@%.0f'%(g[1],g[0]))
    if any(p.get('portVelocity') for p in fr):
        pv=max((p['portVelocity'] or 0,p['frequency']) for p in fr if p['frequency']>=15); print(' max port vel@P %.1f m/s @%.0f'%pv)
