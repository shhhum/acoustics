# Direct-field level map, 2-point vs 4-point tops (incoherent power sum, valid above ~300 Hz where walls absorb ~0.1).
# Source: top mouth at 1.6 m, in corners, aimed at room centre. Directivity: none (omni) and a 60x40 horn model
# (cos^n fitted to -6 dB at +/-30 deg H, +/-20 deg V, aimed at centre and tilted to aim at 0.9 m ear height at 4.5 m).
import math,json
W,D=6.2,5.8
srcs2=[(0,0),(W,0)]; srcs4=srcs2+[(0,D),(W,D)]
hm=1.6
def dirgain(sx,sy,px,py,pz,horn):
    if not horn: return 1.0
    ax=math.atan2(D/2-sy,W/2-sx); az=math.atan2(py-sy,px-sx)-ax
    az=(az+math.pi)%(2*math.pi)-math.pi
    r=math.hypot(px-sx,py-sy); tilt=math.atan2(hm-0.9,4.5); el=math.atan2(hm-pz,r)-tilt
    def lobe(a,half):  # -6 dB at half-angle (power 0.25)
        n=math.log(0.5)/math.log(math.cos(math.radians(half))) if half<90 else 0
        return max(math.cos(min(abs(a),math.pi/2-1e-3)),1e-3)**n
    return (lobe(az,30)*lobe(el,20))**2
def level(srcs,px,py,pz,horn):
    p=sum(dirgain(sx,sy,px,py,pz,horn)/((px-sx)**2+(py-sy)**2+(pz-hm)**2) for sx,sy in srcs)
    return 10*math.log10(p)   # dB re source 1 m level
res={}
for horn in (False,True):
  for name,S in (('2-point',srcs2),('4-point',srcs4)):
    L=[]
    for i in range(27):
      for j in range(15):
        x=0.5+5.2*i/26; y=1.5+3.5*j/14
        for z in (0.3,0.9,1.6):
          L.append(level(S,x,y,z,horn))
    need=118-min(L)   # 1 m level per top so the weakest seat reaches 118 dB
    res['%s %s'%(name,'60x40 horn' if horn else 'omni')]=dict(min_rel=round(min(L),1),max_rel=round(max(L),1),spread_dB=round(max(L)-min(L),1),per_top_1m_dB_for_118_worst_seat=round(need,1))
for k,v in res.items(): print(k,v)
json.dump(res,open('points_2v4.json','w'),indent=1)

# percentiles (added): per-top 1 m level for the median and 10th-percentile seat to reach 118 dB; P90-P10 spread
res2={}
for horn in (False,True):
  for name,S in (('2-point',srcs2),('4-point',srcs4)):
    L=sorted(level(S,0.5+5.2*i/26,1.5+3.5*j/14,z,horn) for i in range(27) for j in range(15) for z in (0.3,0.9,1.6))
    p10=L[len(L)//10]; p50=L[len(L)//2]; p90=L[9*len(L)//10]
    res2['%s %s'%(name,'60x40 horn' if horn else 'omni')]=dict(need_1m_P50=round(118-p50,1),need_1m_P10=round(118-p10,1),P90_minus_P10_dB=round(p90-p10,1))
for k,v in res2.items(): print(k,v)
json.dump(dict(worst=res,percentiles=res2),open('points_2v4.json','w'),indent=1)
