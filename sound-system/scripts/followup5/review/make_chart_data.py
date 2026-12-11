"""Review (report 37): datasheet-only reading of where the DCX464 mid section actually stops on the ME464, the crossover
trade-off assembled from independent checks, and chart_data.json for the owner-facing charts.
Reads loading/dcx464_me464_digitised.json (B&C curve digitised by report 36 [DS]) and the json written by
loading_check.py / handover_check.py / coverage_check.py.  [C] computed; nothing measured.
python3 make_chart_data.py > make_chart_data_out.txt"""
import os, sys, json, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LD = os.path.join(HERE, '..', 'loading'); sys.path.insert(0, HERE); sys.path.insert(0, LD)
dig = json.load(open(os.path.join(LD, 'dcx464_me464_digitised.json')))['mf_spl']; f, v = np.array(dig['f_Hz']), np.array(dig['v'])
S = lambda x: float(np.interp(math.log(x), np.log(f), v))
print('1. B&C PUBLISHED RESPONSE, DCX464 mid section (digitised by report 36, +-0.3 dB) [DS]')
print('   ' + '; '.join(f'{x} Hz {S(x):.1f} dB' for x in (250, 300, 350, 400, 450, 500, 630, 800, 1000, 1600)))
plateau = float(np.mean([S(x) for x in np.geomspace(500, 800, 9)])); fine = np.geomspace(250, 600, 2000); lv = np.array([S(x) for x in fine])
f3 = float(fine[np.argmax(lv >= plateau - 3)]); f6 = float(fine[np.argmax(lv >= plateau - 6)])
slope = (S(400) - S(300)) / math.log2(400 / 300)
print(f'   500-800 Hz plateau {plateau:.1f} dB; response is -3 dB re that plateau at {f3:.0f} Hz and -6 dB at {f6:.0f} Hz; slope between 300 and 400 Hz {slope:.0f} dB per octave')
print(f'   300 Hz is {S(300)-S(400):+.1f} dB re 400 Hz and {S(300)-plateau:+.1f} dB re the plateau.  So "cutoff 300 Hz" is a flare label; the acoustic knee on B&C\'s own curve is about {f3:.0f} Hz.')
print('   (audioXpress reports -3 dB at "exactly 300 Hz" on the Tromba PROTOTYPE horn; the two sources disagree by about 80 Hz - unresolved.)')

# ---- crossover trade-off table (ME464) from the independent checks ----
import loading_check as LC   # re-runs the check (prints its own output again below this line in the log)
FC = [400, 450, 500, 560, 630, 800]
m_model = [20 * np.log10(LC.xr / LC.club_peak_mm(LC.a['x1'], LC.a['p1'], fc)) for fc in FC]
m_ds = [20 * np.log10(LC.xr / LC.club_peak_mm(LC.a['x1'], LC.p1_ds, fc)) for fc in FC]
lo = [min(20 * np.log10(LC.ref_peak_mm(LC.a['x1'], 20000.0) / LC.club_peak_mm(LC.a['x1'], p, fc)) for p in (LC.a['p1'], LC.p1_ds)) for fc in FC]
hi = [max(20 * np.log10(LC.ref_peak_mm(LC.a['x1'], 3000.0, math.sqrt(110 * 8)) / LC.club_peak_mm(LC.a['x1'], p, fc)) for p in (LC.a['p1'], LC.p1_ds)) for fc in FC]
import handover_check as HC
lobe = [round(HC.lobe(fc, 1.5, 0.3, 0.41), 1) for fc in FC]; pair = [HC.bw6(fc, 0.335, HC.a12) for fc in FC]
cone_extra = {400: 0.0, 450: 0.5, 500: 0.9, 560: 1.3, 630: 1.6, 800: 2.2}     # report 36 table [C there], 560 interpolated [E]
print('\n2. CROSSOVER TRADE-OFF FOR THE ME464 (all [C]; excursion margin = club-peak diaphragm travel vs travel in B&C\'s 110 W rating test, 15 dB crest)')
print('   fc Hz | margin, report 36 as printed | margin vs B&C response curve | margin range over rating-test readings | lying listener 1.5 m lobe dB | 12-inch pair width deg | cone-pair margin left dB')
rows = []
for i, fc in enumerate(FC):
    rows.append(dict(fc=fc, margin_report36=round(float(m_model[i]), 1), margin_vs_bc_curve=round(float(m_ds[i]), 1), margin_low=round(float(lo[i]), 1), margin_high=round(float(hi[i]), 1),
                     lobe_lying_dB=lobe[i], pair_width_deg=round(pair[i]), cone_margin_left_dB=round(1.4 - cone_extra[fc], 1)))
    r = rows[-1]; print(f'   {fc:5d} | {r["margin_report36"]:+5.1f} | {r["margin_vs_bc_curve"]:+5.1f} | {r["margin_low"]:+5.1f} .. {r["margin_high"]:+5.1f} | {r["lobe_lying_dB"]:6.1f} | {r["pair_width_deg"]:4d} | {r["cone_margin_left_dB"]:+.1f}')
cc = json.load(open(os.path.join(HERE, 'coverage_check.json')))
chart = dict(note='Review of the horn-shape question (report 37). Nothing is measured. All values computed by scripts in scripts/followup5/review/ unless marked [DS].',
 series=dict(
  crossover_tradeoff_me464=dict(note='What each low-mid/horn crossover frequency costs with the ME464. Bars or lines against crossover frequency; margin_low..margin_high is the uncertainty band of the excursion margin.',
      x=dict(label='crossover frequency', unit='Hz', values=FC),
      y=dict(excursion_margin_report36=dict(unit='dB', note='as printed in report 36 (model sensitivity)', values=[r['margin_report36'] for r in rows]),
             excursion_margin_vs_bc_curve=dict(unit='dB', note='same, with B&C published response as the sensitivity (review)', values=[r['margin_vs_bc_curve'] for r in rows]),
             excursion_margin_low=dict(unit='dB', note='lowest of the readings of B&C rating test', values=[r['margin_low'] for r in rows]),
             excursion_margin_high=dict(unit='dB', note='highest of the readings of B&C rating test', values=[r['margin_high'] for r in rows]),
             lobe_lying_1p5m=dict(unit='dB', note='level at the crossover frequency for a person lying 1.5 m from the stack, re a perfect sum (0.41 m spacing)', values=[r['lobe_lying_dB'] for r in rows]),
             pair_width=dict(unit='deg', note='horizontal -6 dB width of the two side-by-side 12-inch cones at that frequency (piston model); the horn is nominally 80 deg', values=[r['pair_width_deg'] for r in rows]),
             cone_margin_left=dict(unit='dB', note='what is left of the 12-inch pair +1.4 dB club margin (report 36 values; 560 Hz interpolated)', values=[r['cone_margin_left_dB'] for r in rows]))),
  bc_mid_response=dict(note='B&C published response of the DCX464 mid section, 2.83 V / 1 m, digitised by report 36 [DS]. Shows the knee near 385 Hz, not 300 Hz.',
      x=dict(label='frequency', unit='Hz', values=[float(x) for x in f if 200 <= x <= 2500]), y=dict(unit='dB SPL', values=[float(b) for a_, b in zip(f, v) if 200 <= a_ <= 2500]),
      markers=dict(minus3dB_Hz=round(f3), minus6dB_Hz=round(f6), plateau_dB=round(plateau, 1))),
  me464_label_vs_room_result=dict(note='Which parametric horn stands for the ME464: fit error to the digitised B&C -12 dB contour, and the room evenness each gives (hmodel.py of report 35, toe 45, best tilt). 70x55 p1.3 and 80x60 p1.5 fit about equally and give the same room result.',
      rows=cc['fit'], units=dict(rms12='dB rms at the -12 dB contour', rms_all='dB rms, all contours', sd='dB, sd of level over the floor', p10='dB re 1 m on axis, level of the quiet tenth')),
  horizontal_angle_independent=dict(note='Independent direct-sound-only model (review): sd of level over the floor (dB) and quiet-tenth level vs horn angles, lobe exponent 1.3 and 1.7. Reproduces report 35: 90x60 minus 70x55 = -0.25 dB sd, +1.3 dB quiet tenth.',
      rows=cc['indep'], units=dict(sd='dB', p10='dB re 1 m on axis')),
  like_for_like=dict(note='hmodel.py: 70x55, 80x60 and a hypothetical 90x60 with the same lobe exponent p. The gap between the ME464 (80x60) and 90x60 is 0.10-0.24 dB sd and 0.5-0.7 dB at the quiet tenth: a tie.', rows=cc['like'], units=dict(sd='dB', p10='dB')),
  pair_beamwidth=dict(note='Horizontal -6 dB width of the 12-inch pair: point sources 0.33 m apart (report 34), pistons 0.335 m apart (report 36), and one cone alone.', rows=json.load(open(os.path.join(HERE, 'handover_check.json')))['pair'], unit='deg'),
  depth_vs_mouth=dict(note='Lowest crossover (Hz) with >= 6 dB excursion margin vs horn depth and mouth area in the 1-D model, three variants. With the directivity term fixed, a bigger mouth is one step WORSE and everything is one step lower: depth dominates, the exact figures are soft.',
      **json.load(open(os.path.join(HERE, 'loading_check.json')))['depth_vs_mouth'], areas_m2=LC.areas, depths_m=LC.lens, unit='Hz')))
json.dump(chart, open(os.path.join(HERE, 'chart_data.json'), 'w'), indent=1); print('\nchart_data.json written:', list(chart['series']))
