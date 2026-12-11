"""Collect the plotted series into chart_data.json (units and a one-line note per series). Run after the other scripts."""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__)); L = lambda n: json.load(open(os.path.join(HERE, n)))
fit, ld, ho, ds = L('fit_results.json'), L('loading_results.json'), L('handover_results.json'), L('dcx464_me464_digitised.json')
short = lambda n: n.split(' (')[0].split(',')[0]
main = [c for c in ld['candidates'] if c['name'].startswith(('ME464', 'XT1464', 'ME90', 'Max box 0.70x0.56, 0.60 m deep'))]
cd = dict(
  meta=dict(report='reports/36-horn-loading-crossover.md', date='2026-12-10', nothing_measured=True,
            tags='[DS] datasheet, [C] computed by scripts in this folder, [E] estimate'),
  validation=dict(note='1-D model vs B&C datasheet, DCX464 mid section on ME464, 2.83 V / 1 m [C vs DS]', x_unit='Hz',
    series=[dict(name='Model SPL', unit='dB SPL', x=fit['curve']['f'], y=fit['curve']['spl'], note='fitted lumped driver + 1-D horn (hypex T=2 profile), free-standing mouth'),
            dict(name='Datasheet SPL', unit='dB SPL', x=ds['mf_spl']['f_Hz'], y=ds['mf_spl']['v'], note='digitised from the B&C DCX464 page graph (blue curve)'),
            dict(name='Model |Z|', unit='ohm', x=fit['curve']['f'], y=fit['curve']['z'], note='electrical impedance magnitude'),
            dict(name='Datasheet |Z|', unit='ohm', x=ds['mf_imp']['f_Hz'], y=ds['mf_imp']['v'], note='digitised from the B&C DCX464 page graph (blue curve)')]),
  sensitivity_vs_frequency=dict(note='Mid-section sensitivity on each horn size, 2.83 V / 1 m on axis [C]', x_unit='Hz',
    series=[dict(name=short(c['name']), unit='dB SPL', x=ld['f_Hz'], y=c['sens_curve'], note=f"mouth {c['mouth_m2']} m2, depth {c['length_m']} m") for c in main]),
  throat_resistance_vs_frequency=dict(note='Throat resistance relative to the ideal value (1 = the horn loads the diaphragm fully) [C]', x_unit='Hz',
    series=[dict(name=short(c['name']), unit='ratio', x=ld['f_Hz'], y=c['r_curve'], note='1-D model; ripple = mouth reflections') for c in main]),
  excursion_margin_vs_crossover=dict(note='Diaphragm excursion margin at club peaks vs crossover frequency; 0 dB = same peak excursion as B&C rated-power test on ME464 [C]', x_unit='Hz crossover (LR24)',
    series=[dict(name=short(c['name']), unit='dB', x=[int(k) for k in c['prog']], y=[v['exc_margin_dB'] for v in c['prog'].values()],
                 note=f"lowest crossover with 6 dB margin: {c['lowest_fc_margin6']} Hz") for c in ld['candidates']]),
  lowest_crossover=dict(note='Lowest crossover with >= 6 dB excursion margin at club peaks [C]', unit='Hz',
    bars=[dict(label=short(c['name']) + ('' if 'Max box' not in c['name'] else c['name'].split('0.70x0.56,')[1]), value=c['lowest_fc_margin6'], zero_margin=c['lowest_fc_margin0']) for c in ld['candidates']]),
  beamwidth=dict(note='-6 dB beamwidth vs frequency: 12-inch pair (piston model) and horns (ME464 digitised from B&C map, others Keele rule) [C]; 180 = no control', x_unit='Hz',
    series=[dict(name='12-in pair, horizontal (side by side)', unit='deg', x=ho['beamwidth']['f_Hz'], y=ho['beamwidth']['pair_H'], note='two pistons 0.335 m apart'),
            dict(name='12-in pair, vertical', unit='deg', x=ho['beamwidth']['f_Hz'], y=ho['beamwidth']['pair_V'], note='single piston pattern')]
           + [dict(name=f'{short(n)} {p}', unit='deg', x=ho['beamwidth']['f_Hz'], y=ho['beamwidth'][n][p], note='horn') for n in ho['beamwidth'] if n not in ('f_Hz', 'pair_H', 'pair_V') for p in ('H', 'V')]),
  directivity_index=dict(note='Directivity index (Molloy) of pair and horns; equal DI at the crossover = smooth total power [C]', x_unit='Hz',
    series=[dict(name=('12-in pair' if k == 'pair' else short(k)), unit='dB', x=ho['di']['f_Hz'], y=v, note='') for k, v in ho['di'].items() if k != 'f_Hz']),
  crossover_lobe=dict(note='Level at the crossover frequency relative to a perfect sum, by listener and crossover; time-aligned for a seated listener at 3 m [C]', x_unit='Hz crossover (LR24)',
    series=[dict(name=f'{who}, spacing {d} m', unit='dB', x=[int(k) for k in ho['lobe'][d]], y=[ho['lobe'][d][k]['level_dB'][who] for k in ho['lobe'][d]],
                 note='0.41 m = ME464 over the cones; 0.31 m = small horn directly over the cones') for d in ('0.41', '0.31') for who in ('lying 1.5 m', 'seated 1.5 m', 'standing 1.5 m', 'standing 5 m')]),
  cone_pair_demand=dict(note='Extra output the 12-inch pair must make if the crossover moves up, and what is left of the +1.4 dB margin of report 23 [C, flat-sensitivity assumption]', x_unit='Hz crossover',
    series=[dict(name='extra demand', unit='dB', x=[int(k) for k in ho['demand']], y=[v['extra_demand_dB'] for v in ho['demand'].values()], note=''),
            dict(name='remaining 2-point margin', unit='dB', x=[int(k) for k in ho['demand']], y=[v['margin_dB'] for v in ho['demand'].values()], note='')]),
  sweep=dict(note='Horn length x mouth area sweep (profile family fitted to ME464): lowest crossover with 6 dB excursion margin [C]', rows=ld['sweep']))
json.dump(cd, open(os.path.join(HERE, 'chart_data.json'), 'w'), indent=1); print('chart_data.json written:', list(cd.keys()))
