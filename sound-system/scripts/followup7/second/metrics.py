"""metrics.py - the objectives (a)-(f) for one pair of tops. Part of the report-46 second model."""
import numpy as np
import model2 as m


def evaluate(srcL, srcR, horn, room="medium", floor="stack", step=0.1, keepout=0.3, geoms=None,
             fixed_mask=None):
    """floor = 'stack'  : free floor around the actual footprints (needs geoms)
               'r35'    : report-35 floor (>= 0.3 m from walls, >= 1.0 m horizontally from each source)
       fixed_mask: optional (P2, ok, near) to force a common floor."""
    P2 = m.floor_grid(step)
    if fixed_mask is not None:
        ok, near = fixed_mask
    elif floor == "stack":
        ok, near = m.stack_floor_mask(P2, geoms, keepout)
    else:
        dL = np.hypot(P2[:, 0] - srcL.pos[0], P2[:, 1] - srcL.pos[1])
        dR = np.hypot(P2[:, 0] - srcR.pos[0], P2[:, 1] - srcR.pos[1])
        near = np.minimum(dL, dR)
        ok = near >= 1.0
    P2 = P2[ok]; near = near[ok]
    n2 = len(P2)
    P = m.with_heights(P2)
    fL, rL = m.source_field(srcL, horn, P, room)
    fR, rR = m.source_field(srcR, horn, P, room)
    dL = m.broadband([fL[b][0] for b in m.BANDS]); dR = m.broadband([fR[b][0] for b in m.BANDS])
    refl = m.broadband([fL[b][1] + fR[b][1] for b in m.BANDS])
    direct = dL + dR
    tot = direct + refl
    Ltot, Ldir = m.db(tot), m.db(direct)
    res = {}
    area = n2 * step * step
    res["floor_area_m2"] = area
    # (a) evenness
    res["a_sd_total"] = float(Ltot.std())
    res["a_sd_direct"] = float(Ldir.std())
    res["a_p10_p90"] = float(np.percentile(Ltot, 90) - np.percentile(Ltot, 10))
    # (b) quietest tenth and mean, dB re one top on axis at 1 m
    res["b_q10_total"] = float(np.percentile(Ltot, 10))
    res["b_q10_direct"] = float(np.percentile(Ldir, 10))
    res["mean_total"] = float(Ltot.mean())
    res["hot_p99_minus_median"] = float(np.percentile(Ltot, 99) - np.median(Ltot))
    # (c) stereo: direct levels within 3 dB and arrival within 5 ms
    dlev = np.abs(m.db(dL) - m.db(dR)); dt = np.abs(rL - rR) / m.C * 1000
    for name, lv, tm in (("c_area_3dB_5ms", 3, 5), ("c_area_3dB_only", 3, 1e9), ("c_area_5ms_only", 1e9, 5),
                         ("c_area_3dB_2ms", 3, 2), ("c_area_5dB_5ms", 5, 5), ("c_area_1dB_5ms", 1, 5)):
        res[name] = float(((dlev <= lv) & (dt <= tm)).mean() * area)
    # (d) direct-to-reflected
    if room != "none":
        dr = m.db(direct) - m.db(refl)
        res["d_DR_mean"] = float(dr.mean()); res["d_DR_q10"] = float(np.percentile(dr, 10))
        # per-band D/R (500 Hz and 2 kHz) for tonal information
        for b in (500, 2000):
            res["d_DR_%d" % b] = float((m.db(fL[b][0] + fR[b][0]) - m.db(fL[b][1] + fR[b][1])).mean())
    # tonal balance spread: (500 Hz band - 2k..4k band) of total level, p90 - p10 over the floor
    t500 = m.db(fL[500][0] + fR[500][0] + fL[500][1] + fR[500][1])
    t3k = m.db(0.5 * (fL[2000][0] + fR[2000][0] + fL[2000][1] + fR[2000][1]
                      + fL[4000][0] + fR[4000][0] + fL[4000][1] + fR[4000][1]))
    tb = t500 - t3k
    res["tonal_spread_p10_p90"] = float(np.percentile(tb, 90) - np.percentile(tb, 10))
    # (f2) lying near the stacks: ears 0.3 m, 0.3-1.5 m from the nearer footprint (or 1.0-2.0 m in r35 floor)
    lo, hi = (0.3, 1.5) if floor == "stack" else (1.0, 2.0)
    nb = (near >= lo) & (near <= hi)
    Ll, Ls, Lst = Ltot[:n2], Ltot[n2:2 * n2], Ltot[2 * n2:]
    med = float(np.median(Ltot))
    if nb.any():
        res["f_lying_near_mean_re_median"] = float(Ll[nb].mean() - med)
        res["f_lying_near_q10_re_median"] = float(np.percentile(Ll[nb], 10) - med)
        res["f_standing_near_mean_re_median"] = float(Lst[nb].mean() - med)
        res["f_posture_gap_near"] = float((np.max([Ll[nb], Ls[nb], Lst[nb]], axis=0)
                                           - np.min([Ll[nb], Ls[nb], Lst[nb]], axis=0)).mean())
        res["f_near_all_sd"] = float(np.concatenate([Ll[nb], Ls[nb], Lst[nb]]).std())
    res["sd_lying"], res["sd_sitting"], res["sd_standing"] = float(Ll.std()), float(Ls.std()), float(Lst.std())
    # (f1) centre line
    ys = np.arange(0.3, m.LY - 0.3 + 1e-9, 0.1)
    Pc = m.with_heights(np.column_stack([np.full(len(ys), m.LX / 2), ys]))
    cL, crL = m.source_field(srcL, horn, Pc, room); cR, crR = m.source_field(srcR, horn, Pc, room)
    cdL = m.broadband([cL[b][0] for b in m.BANDS]); cdR = m.broadband([cR[b][0] for b in m.BANDS])
    ct = cdL + cdR + m.broadband([cL[b][1] + cR[b][1] for b in m.BANDS])
    Lc = m.db(ct)
    res["f_centre_sd"] = float(Lc.std()); res["f_centre_range"] = float(Lc.max() - Lc.min())
    res["f_centre_mean_re_median"] = float(Lc.mean() - med)
    res["centre_LR_leveldiff_mean_abs"] = float(np.abs(m.db(cdL) - m.db(cdR)).mean())
    res["centre_LR_leveldiff_max_abs"] = float(np.abs(m.db(cdL) - m.db(cdR)).max())
    res["centre_LR_time_ms_max"] = float((np.abs(crL - crR) / m.C * 1000).max())
    return res


def budget(srcL, srcR, horn):
    pb = m.power_budget(srcL, horn)
    out = {"e_pct_openings": 100 * (pb["near_opening"] + pb["far_opening"]),
           "e_pct_near_side_wall": 100 * pb["near_side_wall"],
           "e_pct_front_wall": 100 * pb["front_wall"],
           "e_pct_far_side_wall": 100 * pb["far_side_wall"],
           "e_pct_rear_wall": 100 * pb["rear_wall"],
           "e_pct_ceiling_soffit": 100 * pb["ceiling_soffit"],
           "e_pct_floor": 100 * pb["floor"],
           "DI_dB": pb["DI_dB"]}
    out["e_opening_level_db"] = float(m.db(m.opening_level([srcL, srcR], horn)))
    return out
