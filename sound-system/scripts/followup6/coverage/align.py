"""Crossover-sum helpers (same definitions as followup5/loading/handover.py, extended with a front-back offset of the
two phase centres). LR4 = Linkwitz-Riley 24 dB/oct; both ways in phase when the path difference is zero."""
import numpy as np
C = 343.0; HORN_H = 1.71


def lr4_sum(f, fc, dp):
    q = (f / fc) ** 4; return np.abs(1 / (1 + q) * np.exp(-2j * np.pi * f * dp / C) + q / (1 + q))


def dpath(dist, ear, d, ref=(3.0, 0.9), dx=0.0):
    """extra path of the cone section relative to the horn, minus the same thing at the alignment point `ref`
    (the per-way DSP delay removes the constant). d = horn centre minus cone centre height; dx = how far the cone
    section's phase centre sits BEHIND the horn's (m, positive = further from the listener)."""
    g = lambda D, h: np.hypot(D + dx, HORN_H - d - h) - np.hypot(D, HORN_H - h)
    return g(dist, ear) - g(*ref)
