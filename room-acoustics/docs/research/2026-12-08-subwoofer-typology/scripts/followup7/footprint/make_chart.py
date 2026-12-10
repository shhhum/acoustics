"""collect angle-vs-metric series for plotting -> chart_data.json (reads out/*.json written by geo.py, bass.py, handover.py)"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); L = lambda n: json.load(open(os.path.join(H, 'out', n)))
g = L('geometry_by_angle.json'); b = L('bass_by_angle.json'); h = L('handover_by_angle.json')
A = [m['th'] for m in g['angles']]; r2 = lambda v: None if v is None else round(float(v), 3)
sw = b['L2 sweep']
C = dict(
 meta=dict(date='2026-12-10', what='rigid rectangular stack (1.41 x 0.717 m base) pushed into each front corner, versus yaw; nothing measured',
           yaw='0 = facing down the room, 90 = facing across the room', units='m, m2, dB',
           resolution='bass model: about +-1.5 dB on pooled figures (report 33); geometry exact for the stated box sizes and 20 mm gap'),
 angle_deg=A,
 geometry=dict(
  front_wall_occupied_m=[r2(m['front_wall_occupied']) for m in g['angles']],
  side_wall_occupied_m=[r2(m['side_wall_occupied']) for m in g['angles']],
  max_reach_from_corner_m=[r2(m['max_dist_from_corner']) for m in g['angles']],
  baffle_plane_from_corner_m=[r2(m['baffle_plane_dist']) for m in g['angles']],
  trapped_floor_m2=[r2(m['trapped_m2']) for m in g['angles']],
  floor_denied_m2=[r2(m['denied_m2']) for m in g['angles']],
  floor_wasted_m2=[r2(m['wasted_m2']) for m in g['angles']],
  clear_front_wall_between_stacks_m=[r2(m['clear_front_wall_between_stacks']) for m in g['angles']],
  margin_to_recess_m=[r2(m['recess_margin']) for m in g['angles']],
  clearance_to_side_opening_m=[r2(m['opening_clearance']) for m in g['angles']],
  horn_mouth_from_side_wall_m=[r2(m['horn_mouth_from_side_wall']) for m in g['angles']],
  horn_mouth_from_front_wall_m=[r2(m['horn_mouth_from_front_wall']) for m in g['angles']]),
 corner_filling_shape=dict(
  triangle_leg_front_wall_m=[r2(m['triangle']['leg_front']) if m['triangle'] else None for m in g['angles']],
  triangle_leg_side_wall_m=[r2(m['triangle']['leg_side']) if m['triangle'] else None for m in g['angles']],
  triangle_baffle_width_m=[r2(m['triangle']['baffle_width']) if m['triangle'] else None for m in g['angles']],
  poly_sides=[m['pentagon']['n_sides'] for m in g['angles']],
  poly_front_wall_m=[r2(m['pentagon']['front_wall']) for m in g['angles']],
  poly_side_wall_m=[r2(m['pentagon']['side_wall']) for m in g['angles']],
  poly_max_reach_m=[r2(m['pentagon']['max_dist']) for m in g['angles']],
  poly_baffle_plane_from_corner_m=[r2(m['pentagon']['d']) for m in g['angles']],
  poly_vertices=[m['pentagon']['poly'] for m in g['angles']]),
 bass_28_100Hz=dict(
  avg_level_db=[r2(sw[str(a)]['G_band']) for a in A], avg_level_28_50_db=[r2(sw[str(a)]['G_low']) for a in A],
  avg_level_50_100_db=[r2(sw[str(a)]['G_high']) for a in A],
  seat_sd_db=[r2(sw[str(a)]['sd_band']) for a in A], seat_sd_28_50_db=[r2(sw[str(a)]['sd_low']) for a in A],
  worst_tenth_deficit_db=[r2(sw[str(a)]['dec_band']) for a in A], worst_tenth_deficit_28_50_db=[r2(sw[str(a)]['dec_low']) for a in A],
  worst_position_level_db=[r2(sw[str(a)]['worst_seat']['level_re_avg']) for a in A],
  worst_position_xyz=[sw[str(a)]['worst_seat']['xyz'] for a in A],
  flat_max_db=[r2(sw[str(a)]['flatmax']) for a in A],
  control_A1=dict(avg_level_db=r2(b['L0 control A1']['G_band']), seat_sd_db=r2(b['L0 control A1']['sd_band']), flat_max_db=r2(b['L0 control A1']['flatmax'])),
  five_sided_box_at_45=dict(avg_level_db=r2(b['L5 pentagon 45']['G_band']), seat_sd_db=r2(b['L5 pentagon 45']['sd_band']),
                            worst_tenth_deficit_db=r2(b['L5 pentagon 45']['dec_band']), flat_max_db=r2(b['L5 pentagon 45']['flatmax']))),
 handover_100Hz=dict(
  same_stack_path_median_m=[r2(h['angles'][str(a)]['same_stack_path_m']['median']) for a in A],
  same_stack_path_p10_m=[r2(h['angles'][str(a)]['same_stack_path_m']['p10']) for a in A],
  same_stack_path_p90_m=[r2(h['angles'][str(a)]['same_stack_path_m']['p90']) for a in A],
  same_stack_path_max_abs_m=[r2(h['angles'][str(a)]['same_stack_path_m']['max_abs']) for a in A],
  all_subs_sum_error_worst_tenth_db=[r2(h['angles'][str(a)]['all_subs_vs_lowmid']['err_worst_tenth']) for a in A],
  all_subs_sum_error_median_db=[r2(h['angles'][str(a)]['all_subs_vs_lowmid']['err_median']) for a in A]))
json.dump(C, open(os.path.join(H, 'chart_data.json'), 'w'), indent=1)
print('wrote chart_data.json;', len(A), 'angles')
