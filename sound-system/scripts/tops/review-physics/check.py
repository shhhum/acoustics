"""Adversarial physics re-derivations for the tops study. All outputs are [C] computed; inputs labelled inline."""
import json, math, numpy as np
c=343.0; L10=math.log10; out={}
# ---------- 1. maps.json re-derivation ----------
M=json.load(open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/coverage/maps.json'))
x=M['x0']+M['dx']*np.arange(M['nx']); y=M['y0']+M['dx']*np.arange(M['ny']); X,Y=np.meshgrid(x,y)
LA=(X>=0.5-1e-9)&(X<=5.7+1e-9)&(Y>=1.5-1e-9)&(Y<=5.0+1e-9)
src2=[(0.55,0.55),(5.65,0.55)]; src4=src2+[(0.55,5.25),(5.65,5.25)]   # coverage report geometry
def dist(p): return np.hypot(X-p[0],Y-p[1])
far_rear=np.minimum(dist(src4[2]),dist(src4[3]))
res={}
for lay in ['2pt','4pt']:
    for key in ['broad','4k']:
        m=np.array(M['maps'][f'{lay}_{key}'],float)
        for lab,mask in [('LA',LA),('LA_excl_1.5m_rear',LA&(far_rear>=1.5))]:
            v=m[mask]; v=v-v.mean()
            res[f'{lay}_{key}_{lab}']=dict(n=int(mask.sum()),std=round(float(v.std()),2),p95_p5=round(float(np.percentile(v,95)-np.percentile(v,5)),2),max_re_mean=round(float(v.max()),2))
    d=np.array(M['maps'][f'{lay}_delay_ms'],float)
    res[f'{lay}_delay_LA_max_map']=round(float(d[LA].max()),2)
# own geometric arrival spread (horizontal, ear = source height)
for lay,src in [('2pt',src2),('4pt',src4)]:
    T=np.array([dist(p) for p in src])/c*1e3
    sp=T.max(0)-T.min(0)
    res[f'{lay}_delay_LA_max_geom_all_sources']=round(float(sp[LA].max()),2)
    res[f'{lay}_delay_LA_max_geom_excl_0.75m']=round(float(sp[LA&(np.min([dist(p) for p in src],0)>=0.75)].max()),2)
res['LA_area_m2']=round(float(LA.sum())*0.04,2); res['LA_area_within_1.5m_of_rear_stack_m2']=round(float((LA&(far_rear<1.5)).sum())*0.04,2)
out['maps']=res
# ---------- 2. toed-in top geometry ----------
w,dpt=0.70,0.72; a=w/math.sqrt(2)/1.0   # back edge endpoints at (a,0),(0,a) with a*sqrt2 = w
a=w/math.sqrt(2); back_mid=a/2; front_mid=back_mid+dpt/math.sqrt(2)
out['toe_in']=dict(bounding_square_m=round((w+dpt)/math.sqrt(2),3),front_face_centre_from_each_wall_m=round(front_mid,3),
  overhang_beyond_1m_sub_front_corner_m=round((w+dpt)/math.sqrt(2)-0.705,3),rear_stack_face_y=round(5.8-front_mid,2))
# ---------- 3. floor / ceiling first notch for K3 band centres ----------
def notch(hs,he,d,H=2.84,ceiling=False):
    rd=math.hypot(d,hs-he); rr=math.hypot(d,(2*H-hs-he) if ceiling else hs+he); return round(c/(2*(rr-rd)))
nt={}
for name,hs in [('K3 2x12 centre 1.24 m',1.24),('K3 coax 1.73 m',1.73),('coverage src 1.6',1.6)]:
    for he in (0.3,0.9,1.6):
        nt[f'{name} / ear {he} / d3.5 floor']=notch(hs,he,3.5); nt[f'{name} / ear {he} / d3.5 ceiling']=notch(hs,he,3.5,ceiling=True)
out['notch_Hz']=nt
# ---------- 4. K3 vertical summation 12"-pair vs coax MF through LR4 at fc=400 ----------
def lr4(f,fc):
    s=1j*f/fc; bw=1/(s*s+math.sqrt(2)*s+1); return bw*bw, (s*s*bw)**2
def k3_sum(f,he,dh,dv,src_lo=1.24,fc=400,aim=(3.17,0.9)):
    hi=src_lo+dv
    # align both on the aim point (DSP delay), then evaluate at listener
    t_al=(math.hypot(aim[0],hi-aim[1])-math.hypot(aim[0],src_lo-aim[1]))/c
    rl=math.hypot(dh,src_lo-he); rh=math.hypot(dh,hi-he)
    LP,HP=lr4(f,fc); w2=2*math.pi*f
    p=LP*np.exp(-1j*w2*(rl/c+t_al))/rl+HP*np.exp(-1j*w2*rh/c)/rh
    ref=abs(LP/rl+HP/rh)  # perfectly coherent reference with same magnitudes
    return round(20*L10(abs(p)/ref),1)
vs={}
for dv in (0.41,0.49):
    for he,dh in [(0.3,1.5),(0.9,1.5),(0.3,3.0),(1.6,1.5)]:
        vs[f'dv{dv} ear{he} d{dh}']={f:k3_sum(f,he,dh,dv) for f in (315,400,500,630)}
out['K3_xover_sum_re_coherent_dB']=vs
# ---------- 5. hiss chain ----------
def dbu2v(d): return 0.775*10**(d/20)
def hiss(S,n_dbu,pad=0,r=1.5): return round(S+20*L10(dbu2v(n_dbu)/2.83)-pad-20*L10(r),1)
chain=10*L10(10**((-90+32)/10)+10**(-76/10))
out['hiss']=dict(chain_out_dBu=round(chain,1),DCX_MF_pad9_r1p5=hiss(111.1,chain,9),DCX_MF_amp76_pad9=hiss(111.1,-76,9),
  chain_lowgain14_dBu=round(10*L10(10**((-90+14)/10)+10**(-85/10)),1),
  DSP_out_dBu_needed_MF_61Vpk_at_14dB=round(20*L10(61/math.sqrt(2)/0.775)-14,1),
  two_stacks_two_CD_channels_add_dB=round(10*L10(4),1))
# ---------- 6. amp sizing ----------
out['amp']=dict(V_need=152.8,V_lim=178.9,rms_W8_for_V_lim=round(178.9**2/2/8),rms_W8_for_V_need=round(152.8**2/2/8),
  margin_if_1600W8=round(20*L10(math.sqrt(2*1600*8)/152.8),2))
pk=2*152.8**2/8+21.7**2/8+9.8**2/8
out['mains']=dict(peak_W_per_stack_need=round(pk),avg_amp_out_2stacks_12dBcrest=round(2*pk/16),wall_at_65pct=round(2*pk/16/0.65),
  wall_at_limiter_V=round(2*(2*178.9**2/8+59.3**2/8+50.6**2/8)/16/0.65))
# ---------- 7. Thuras throat D2 for DCX464 on ME464 (fc 300 Hz nominal, upper bound) ----------
def Q(h,v): return 180/math.degrees(math.asin(math.sin(math.radians(h/2))*math.sin(math.radians(v/2))))
q=Q(70,55); At=math.pi*(0.0356/2)**2*1e4  # cm2
d2={}
for f,L in [(1000,124.7),(2000,122.7),(4000,119.9)]:
    p=20e-6*10**(L/20); W=4*math.pi*p*p/415/q; It=W/At
    for fc in (300,800):
        d2[f'{f}Hz fc{fc} peak']=round(1.73*f/fc*math.sqrt(It),1); d2[f'{f}Hz fc{fc} Leq(-15dB)']=round(1.73*f/fc*math.sqrt(It*10**-1.5),2)
out['throat_D2_pct']=dict(Q_70x55=round(q,1),**d2)
# ---------- 8. fit: K3 low-mid chamber, port ----------
ti=0.018; Hi=1.0-3*ti-0.505; gross=(0.70-2*ti)*(0.72-2*ti)*Hi*1e3
Sp=2*math.pi*0.05**2; Lv=c*c*Sp/(4*math.pi**2*52**2*0.110)-1.46*0.05*2/2*1  # two 100 mm ports, end corr ~1.46 r total
out['fit']=dict(lm_chamber_internal_h_m=round(Hi,3),gross_L=round(gross),est_net_L_after_drivers_ports_bracing=round(gross*0.9-12),
  two_12in_width_mm=2*315,internal_width_mm=round((0.70-2*ti)*1e3),port_len_2x100mm_m=round(Lv,3),
  spacing_if_woofers_centred_m=round(0.505/2+ti+Hi/2,3),spacing_if_woofers_high_m=round(0.505/2+ti+0.1575,3))
# ---------- 9. simple FF check of per-top need ----------
out['ff_need_1m']={f'{n} tops, {r} m, 118 dB':round(118+20*L10(r)-10*L10(n),1) for n in (1,2) for r in (3,4,5,6.5)}
# ---------- 10. ka / Keele ----------
out['keele_ME464']=dict(H=round(25300/(70*0.575)),V=round(25300/(55*0.505)))
out['ka1_12in_eff_r0.13']=round(c/(2*math.pi*0.13))
json.dump(out,open('/private/tmp/claude-501/s/233873943112/scratchpad/tops/review-physics/check.json','w'),indent=1)
print(json.dumps(out,indent=1))
