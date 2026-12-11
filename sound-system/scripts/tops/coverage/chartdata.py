import json, numpy as np
R = {p: json.load(open(f'results_{p}_1.6_-10.json')) for p in ['60x40','90x40','90x60','100x100','DR']}
S = json.load(open('sweep.json')); X = json.load(open('extras.json')); P = json.load(open('perband.json'))
r = R['90x60']
def row(k, lab):
    q = r[k]; st = q.get('stereo_LR') or q.get('stereo_diagonal')
    return dict(label=lab, std_bbA_1p6=round(q['bbA_1.6']['std'],2), p95_p5_1p6=round(q['bbA_1.6']['p95']-q['bbA_1.6']['p5'],1),
                std_bbA_0p9=round(q['bbA_0.9']['std'],2), LA_max_re_mean=round(q['LA_max_re_mean'],1), LA_min_re_mean=round(q['LA_min_re_mean'],1),
                req_front_spl1m_dBA=round(q['req_spl1m_front'],1), hot1m_re_mean_1p6=round(q['hot_1m_FL'][2],1),
                delay_spread_max_ms=round(q['delay_spread_LA']['max'],1), area_delay_gt10ms_m2=round(q['delay_spread_LA']['area_gt10'],1),
                echo_area_dt10_dLm6_m2=round(q['echo_area_dt10_dL-6_m2'],1), echo_area_dt20_dLm6_m2=round(q['echo_area_dt20_dL-6_m2'],1),
                front_localised_frac=round(q['front_localised_frac'],2), rear_energy_frac=round(q['rear_energy_frac_mean'],2),
                spill_re_LA_dB=round(q['spill_bbA_re_LA'],1))
opts = [row('2pt','2-point stereo'), row('4pt_equal','4-point equal (mono/same-side/diagonal)')]
for g in (-3,-6,-10):
    for d in (0,5,10,15):
        opts.append(row(f'4pt_fill_g{g}_d{d}', f'4-point rear {g} dB, {d} ms'))
stereo = [dict(label='2pt L/R', zone_m2=round(r['2pt']['stereo_LR']['zone_m2'],2), clean_m2=round(r['2pt']['stereo_LR']['clean_zone_m2'],2)),
          dict(label='4pt same-side', zone_m2=round(r['4pt_equal']['stereo_sameside']['zone_m2'],2), clean_m2=round(r['4pt_equal']['stereo_sameside']['clean_zone_m2'],2)),
          dict(label='4pt diagonal', zone_m2=round(r['4pt_equal']['stereo_diagonal']['zone_m2'],2), clean_m2=round(r['4pt_equal']['stereo_diagonal']['clean_zone_m2'],2)),
          dict(label='4pt diagonal, rear -6 dB 5 ms', zone_m2=round(r['4pt_fill_g-6_d5']['stereo_diagonal']['zone_m2'],2), clean_m2=round(r['4pt_fill_g-6_d5']['stereo_diagonal']['clean_zone_m2'],2))]
pats = []
for p in R:
    s2 = [x for x in S if x['pattern']==p and x['layout']=='2pt' and x['hs']==1.6 and x['tilt']==-10][0]
    s4 = [x for x in S if x['pattern']==p and x['layout']=='4pt' and x['hs']==1.6 and x['tilt']==-10][0]
    pats.append(dict(label=p, std_bbA_all_ears_2pt=round(s2['std_bbA_all'],2), std_bbA_all_ears_4pt=round(s4['std_bbA_all'],2),
                     std_4k_all_ears_2pt=round(s2['std_4k_all'],2), stand_minus_lying_4k_2pt=round(s2['mean_4k_stand_minus_lie'],1),
                     req_spl1m_2pt=round(s2['req_spl1m_stand_seat'],1), req_spl1m_4pt=round(s4['req_spl1m_stand_seat'],1),
                     spill_2pt=round(R[p]['2pt']['spill_bbA_re_LA'],1), ceiling_incident_re_direct=round(X['pattern_props'][p]['ceiling_incident_re_direct_db'],1),
                     DI_1k=X['pattern_props'][p]['DI'][3], DI_4k=X['pattern_props'][p]['DI'][5]))
ht = []
for p in ['90x60']:
    for hs in (1.4,1.6,1.8):
        for t in (0,-5,-10,-15):
            s2 = [x for x in S if x['pattern']==p and x['layout']=='2pt' and x['hs']==hs and x['tilt']==t][0]
            ht.append(dict(label=f'hs {hs} m tilt {t}', std_all=round(s2['std_bbA_all'],2), stand_minus_lying_4k=round(s2['mean_4k_stand_minus_lie'],1)))
comb = []
for k, lab in (('2pt','2pt'),('4pt_equal','4pt equal'),('4pt_fill_g-6_d5','4pt fill -6/5ms')):
    for f in (250,1000,4000):
        q = r[k][f'comb_{f}_1.6']; per = r[k][f'comb_period_{f}_y3'][0]
        comb.append(dict(label=f'{lab} {f} Hz', p5_dB=round(q['p5'],1), frac_below_m6dB=round(q['frac_lt_m6'],2), null_spacing_m=round(per,3) if per else None))
fs = X['kick_freqs']; idx = list(range(0, len(fs), 4))
kick = dict(freq_Hz=[round(fs[i],1) for i in idx], **{k: [round(v[i],2) for i in idx] for k,v in X['kick_std_db'].items()})
notch = [dict(label=f"src {t['hs']} m, ear {t['he']} m, d {t['d']} m", floor_f1_Hz=t['floor_f1'], floor_depth_dB=t['floor_depth_db'], ceil_f1_Hz=t['ceil_f1'])
         for t in X['notch_table'] if t['hs'] in (0.45,1.4,1.6,1.8)]
perband = dict(bands_Hz=[125,250,500,1000,2000,4000,8000], **{k: v['req_onaxis_spl1m'] for k,v in P.items() if isinstance(v, dict)})
cd = {'layout_options_90x60_hs1.6_tilt-10': opts}
cd.update({'stereo_zones_m2_of_18.6': stereo, 'pattern_comparison_hs1.6_tilt-10': pats, 'height_tilt_90x60_2pt': ht,
           'comb_correlated_ear1.6': comb, 'kick_region_spatial_std_dB_vs_freq': kick, 'floor_ceiling_first_notch': notch,
           'required_onaxis_peak_spl_1m_per_octave_per_top': perband,
           'elevation_span_deg_from_source_hs1.6': {k: [round(x,1) for x in v] for k,v in X['elevation_span_deg_min_med_max'].items() if k.startswith('1.6')}})
json.dump(cd, open('chart_data.json','w'), separators=(',',':'))
print(len(json.dumps(cd, separators=(',',':'))))
for o in opts: print(o)
for c in comb: print(c)
for p in pats: print(p)
