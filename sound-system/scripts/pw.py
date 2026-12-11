import json,sys,math
d=json.loads(open(sys.argv[1]).read())
for r in d['results']:
    fr=r['result']['frequencyResponse']
    out=[]
    for f in (25,30,35,40,50,60,80):
        x=min(fr,key=lambda x:abs(math.log(x['frequency']/f)))
        V=x['currentDraw']*x['impedance']
        Vl=V*10**((x['maxSpl']-x['spl'])/20)
        out.append('%d:%.0fV/%.0fW'%(f,Vl,x['powerAtLimit']))
    print(r['enclosureName'][:34].ljust(34),' '.join(out))
