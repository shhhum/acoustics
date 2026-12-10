"""Adds the series from eq_below_crossover.py and small_horns_frozen_eq.py to this folder's chart_data.json
(run after make_chart_data.py).  python3 add_chart_series.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); p = os.path.join(HERE, 'chart_data.json'); c = json.load(open(p))
eq = json.load(open(os.path.join(HERE, 'eq_below_crossover.json'))); sh = json.load(open(os.path.join(HERE, 'small_horns_frozen_eq.json')))
c['series']['excursion_margin_corrected'] = dict(
    note='ME464: diaphragm excursion margin at club peaks vs crossover (0 dB = same peak travel as B&C 110 W rating test in the same model). report36 = horn equalised flat at every frequency incl. far below the crossover; the other lines freeze the equaliser below the crossover. Uncertainty about +-2 dB plus 3 dB if the crest factor is 12 dB.',
    x=dict(label='crossover frequency', unit='Hz', values=[r['fc'] for r in eq]),
    y=dict(report36_flat_eq_everywhere=dict(unit='dB', values=[r['report36'] for r in eq]), eq_frozen_model_sensitivity=dict(unit='dB', values=[r['frozen_model'] for r in eq]),
           eq_frozen_bc_curve=dict(unit='dB', values=[r['frozen_bc_curve'] for r in eq]), eq_frozen_bc_curve_lr48=dict(unit='dB', values=[r['frozen_bc_curve_lr48'] for r in eq])))
c['series']['lowest_crossover_by_horn_size_corrected'] = dict(
    note='Lowest crossover (Hz) with >= 6 dB excursion margin for horns of five sizes in the 1-D model (size-only stand-ins, not the real products): report 36 method vs equaliser frozen below the crossover. Also sensitivity at 400 Hz (dB, 2.83 V) and club peak volts at 400 / 500 / 630 / 800 Hz.',
    rows=[dict(horn=r['name'], report36_Hz=r['lowest_fc_6dB_report36'], corrected_Hz=r['lowest_fc_6dB_frozen'], sens_400_dB=r['sens400'], by_crossover=r['by_fc']) for r in sh])
c['series']['horn_options_table'] = dict(note='The one table for the owner-facing section (report 37 section 9). Costs: horn + one DCX464, EUR ex VAT, from report 34 ([M] where marked there).',
    columns=['option', 'size W x H x D mm', 'maker coverage deg', 'workable crossover Hz', 'cone-pair club margin left dB', 'cost per top EUR', 'data with this driver'],
    rows=[['B&C ME464', '575 x 505 x 460', '80 x 60 (older sheet 70 x 55)', '400-450', '+1.4 to +0.9', 965, 'B&C response, impedance, both directivity maps; two press tests'],
          ['18 Sound XT1464', '380 x 304 x 257', '60 x 50', '500-650', '+0.5 to -0.3', 541, 'maker polars; forum measurements'],
          ['RCF HF950', '300 x 300 x 208', '90 x 50', 'about 600-700 [E]', 'about -0.1 to -0.5', 529, 'none'],
          ['Custom horn filling the box', 'up to 660 x 540 x 600', '90 x 50', '350-400', '+1.4', 'about the same or more [E]', 'none until built and measured']])
c['series']['crossover_tradeoff_me464']['note'] = ('What each low-mid/horn crossover frequency costs with the ME464. USE lobe_lying_1p5m, pair_width and cone_margin_left from this series. '
    'The four excursion_margin_* lines here use report 36\'s method (horn equalised flat far below the crossover) and are SUPERSEDED by the series excursion_margin_corrected; they are kept only to document the error.')
json.dump(c, open(p, 'w'), indent=1); print(list(c['series']))
