# Build CHART_DATA JSON from saved runs (1/3-octave samples of simulated SPL at 2.83 V, 1 m, half-space).
import json,math
from metrics import load,series
F=[63,80,100,125,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500]
def samp(s):
    return [round(min(s,key=lambda q:abs(math.log(q['f']/f)))['spl'],1) for f in F]
R2={r['enclosureName']:r for r in load('run2.json')['results']}
R4={r['enclosureName']:r for r in load('run4_sidebranch_meh3b.json')['results']}
R3={r['enclosureName']:r for r in load('run3_meh2_entry5cm.json')['results']}
spl={
 'MEH3b low-mids 2x10NW64 (4 ohm, 2 W)':samp(series(R4['B MEH3 4x6NSM51 + 2x10NW64'],'lowmid')),
 'MEH3b mids 4x6NSM51':samp(series(R4['B MEH3 4x6NSM51 + 2x10NW64'],'mid')),
 'MEH2 mids 4x6NSM51 (entry 7 cm)':samp(series(R2['A MEH2 4x6NSM51 (throat muted)'],'mid')),
 'MEH2 mids 4x6NSM51 (entry 5 cm)':samp(series(R3['A MEH2 4x6NSM51 (throat muted)'],'mid')),
 'Kick bin 15NW76':samp(series(R2['C1 Kick bin 15NW76 FLH'],None)),
 'Kick bin 12NDL76':samp(series(R2['C2 Kick bin 12NDL76 FLH'],None)),
 'Horn mid 8MDN51':samp(series(R2['D Horn mid 8MDN51 FLH'],None)),
 'DR 12NDL76 vented 50 L':samp(series(R2['E1 Baseline 12NDL76 vented 50L'],None)),
 'DR 15NW76 vented 90 L':samp(series(R2['E2 Baseline 15NW76 vented 90L'],None)),
 'DR 10NW64 vented 25 L':samp(series(R2['E3 Baseline 10NW64 vented 25L'],None)),
 'DR 8MDN51 sealed 6 L':samp(series(R2['E4 Baseline 8MDN51 sealed 6L'],None)),
}
a=series(R4['A MEH2 4x6NSM51 (throat muted)'],'throat'); b=series([r for n,r in R4.items() if n.startswith('REF')][0],None)
Fs=[200,315,400,500,630,800,1000,1250,1600,2000,2500,3150,4000]
sb=[round(min(zip(a,b),key=lambda q:abs(math.log(q[0]['f']/f)))[0]['spl']-min(zip(a,b),key=lambda q:abs(math.log(q[0]['f']/f)))[1]['spl'],1) for f in Fs]
out=dict(
 spl_at_2V83_1m_halfspace_simulated=dict(freq_Hz=F,series=spl),
 throat_path_loss_from_mid_entries_simulated=dict(freq_Hz=Fs,delta_dB=sb),
 mid_entry_notch_simulated=[dict(label='entry 5 cm',value_Hz=1957,quarter_wave_calc_Hz=1715),dict(label='entry 7 cm',value_Hz=1655,quarter_wave_calc_Hz=1225)],
 band_table=json.load(open('band_table.json')),
 points_2v4_computed=json.load(open('points_2v4.json'))['percentiles'],
 lobing_computed=[dict(label=l['name'],spacing_m=round(l['spacing_m'],2),xo_Hz=l['xo_Hz'],first_null_deg=l['first_null_deg'],lying_1p5m_dB=l['seat_sum_dB']['1.5m/0.3m'],seated_1p5m_dB=l['seat_sum_dB']['1.5m/0.9m']) for l in json.load(open('lobing.json'))],
 pattern_control_computed=json.load(open('pattern_control.json')),
)
json.dump(out,open('CHART_DATA.json','w'),separators=(',',':'))
print(len(json.dumps(out,separators=(',',':'))))
print(json.dumps(out['throat_path_loss_from_mid_entries_simulated']))
for k,v in spl.items(): print(k,v)
