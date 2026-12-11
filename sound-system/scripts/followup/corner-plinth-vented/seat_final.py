# Seat-average SPL for the FINAL variants, two corner boxes, conservative G from room_g_realpos.py
# (front face/port position 0.78,0.42,0.25; Lz 2.84). Seat = SPL1m(sim, 90 Vrms/driver) + 6.02 - 9.54 + G.
import json,numpy as np
G={25:11.1,28:13.4,30:9.7,35:2.2,40:-1.0,45:-1.7,50:-0.1,60:6.4,70:2.0,80:2.3}
P10={25:0.0,28:4.9,30:-2.9,35:-7.4,40:-11.2,45:-15.8,50:-12.7,60:-0.9,70:-9.6,80:-11.5}
d=json.load(open('run3_final.json'))
for r in d['results']:
    fr=r['result']['frequencyResponse'];F=np.array([p['frequency'] for p in fr])
    spl=np.array([p['spl'] for p in fr]);x=np.array([p['excursion'] for p in fr])*1e3
    print(r['enclosureName'])
    for f in G:
        s=np.interp(f,F,spl)+6.02-9.54+G[f]; V=90*10**((119-s)/20); xv=np.interp(f,F,x)*V/90
        print(f"  {f:3d} Hz: seat-avg {s:6.1f} dB @90V | for 119 dB: {V:5.1f} Vrms, x {xv:4.1f} mm ({xv/15*100:3.0f}% Xmax), {V**2/4:5.0f} W@4ohm-nominal | p10 seat at 90V {np.interp(f,F,spl)+6.02-9.54+P10[f]:6.1f}")
