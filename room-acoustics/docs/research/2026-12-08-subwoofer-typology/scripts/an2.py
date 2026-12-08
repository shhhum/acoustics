import json,sys,math
d=json.loads(open(sys.argv[1]).read())
print('run',d['runId'],'rev',d['revision'])
def at(fr,key,f):
    x=min(fr,key=lambda x:abs(math.log(x['frequency']/f)))
    v=x.get(key); return v
for r in d['results']:
    fr=r['result']['frequencyResponse']; s=r['summary']
    print('\n==',r['enclosureName'])
    print(' summary',{k:(round(v,3) if isinstance(v,float) else v) for k,v in s.items()})
    if r.get('portVolumeIssues'): print(' portVolumeIssues',r['portVolumeIssues'])
    print('  f   spl  maxSpl mech  therm  x(mm) gd(ms) Z    pv   rpv')
    for f in (20,25,28,30,32,35,40,45,50,60,70,80,100,120,150):
        g=lambda k: at(fr,k,f)
        pv=g('portVelocity'); rpv=g('rearPortVelocity')
        print(' %3d %5.1f %5.1f %5.1f %5.1f %5.1f %5.1f %5.1f %s %s'%(f,g('spl'),g('maxSpl'),g('maxSplMechanical'),g('maxSplThermal'),g('excursion')*1000,g('groupDelay'),g('impedance'),'-' if pv is None else '%.1f'%pv,'-' if rpv is None else '%.1f'%rpv))
    sub=[x for x in fr if x['frequency']<=200]
    zmin=min(sub,key=lambda x:x['impedance'])
    zmin2=min([x for x in fr if x['frequency']<=120],key=lambda x:x['impedance'])
    xm=max(fr,key=lambda x:x['excursion'])
    print(' Zmin<=200: %.2f@%.0f ; Zmin<=120: %.2f@%.0f ; peak x %.1fmm@%.1f'%(zmin['impedance'],zmin['frequency'],zmin2['impedance'],zmin2['frequency'],xm['excursion']*1000,xm['frequency']))
    for key in ('portVelocity','rearPortVelocity'):
        if fr[0].get(key) is not None:
            m=max(fr,key=lambda x:x.get(key) or 0); print(' peak %s %.1f m/s @%.1f'%(key,m[key],m['frequency']))
    band=[x for x in fr if 25<=x['frequency']<=100]
    mn=min(band,key=lambda x:x['maxSpl']); mx=max(band,key=lambda x:x['maxSpl'])
    print(' maxSpl 25-100 min %.1f@%.0f max %.1f@%.0f'%(mn['maxSpl'],mn['frequency'],mx['maxSpl'],mx['frequency']))
    # SPL range 30-100
    b2=[x['spl'] for x in fr if 30<=x['frequency']<=100]; print(' SPL@setpower 30-100 span %.1f..%.1f'%(min(b2),max(b2)))
    # F3 high: from passband ref = max over 40-100
    ref=max(x['spl'] for x in fr if 35<=x['frequency']<=100)
    hi=[x['frequency'] for x in fr if x['frequency']>40 and x['spl']>=ref-3]
    lo=[x['frequency'] for x in fr if x['spl']>=ref-3]
    print(' -3dB rel. max(35-100): %.1f .. %.1f Hz'%(min(lo),max(hi)))
