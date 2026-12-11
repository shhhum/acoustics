import math,json,sys
def segvol(s):
    L,a1,a2=s['length'],s['throatArea'],s['mouthArea']; p=s.get('profile','conical')
    if abs(a1-a2)<1e-12: return L*a1
    if p=='exponential': return L*(a2-a1)/math.log(a2/a1)
    if p=='parabolic': return L*(a1+a2)/2
    return L/3*(a1+math.sqrt(a1*a2)+a2)
def vol(main,aux=()):
    v=sum(segvol(s) for s in main); va=sum(segvol(s) for s in aux); L=sum(s['length'] for s in main); La=sum(s['length'] for s in aux)
    return dict(L=round(L,3),La=round(La,3),Vmain_L=round(v*1e3),Vaux_L=round(va*1e3),Vtot_L=round((v+va)*1e3))
if __name__=='__main__':
    d=json.loads(sys.argv[1]); print(vol(d.get('main',[]),d.get('aux',[])))
