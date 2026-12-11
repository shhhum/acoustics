"""Report 48: geometry helpers shared by review_extra.py (identical to the definitions at the top of review_geo.py)."""
import numpy as np, json, math

W, D = 6.24, 5.81
BW, BD, BH = 1.41, 0.717, 0.975          # sub base: two 0.705 x 0.717 x 0.975 boxes side by side
SUBW = 0.705
TOPW, TOPD = 0.70, 0.717                 # low-mid box / horn box footprint (README Addendum 4)
HORNW, HORND = 0.62, 0.50                # a box only just big enough for the 575 x 505 x 460 mm horn [E]
GAP = 0.02
RECESS0 = (W - 1.94) / 2                 # 2.15 m: recess 1.94 m wide, centred, 0.78-2.05 m high (report 17)
OPEN0, OPEN1 = 2.91, 3.88                # side opening span from the front wall
DOOR_W, DOOR_H = 0.97, 2.16              # opening size (report 17) - structural size, clear width may be less
R_PERSON = 0.25                          # a standing person as a 0.5 m disc


def rect(theta, w, d, gap=GAP, shift=(0.0, 0.0)):
    """rectangle w (baffle) x d (depth), baffle facing (sin t, cos t), pushed into the corner; returns corners
    [back-left, back-right, front-right, front-left] seen from behind the baffle, and the baffle centre."""
    t = math.radians(theta); f = np.array([math.sin(t), math.cos(t)]); u = np.array([math.cos(t), -math.sin(t)])
    pts = np.array([-w / 2 * u - d / 2 * f, w / 2 * u - d / 2 * f, w / 2 * u + d / 2 * f, -w / 2 * u + d / 2 * f])
    off = np.array([gap - pts[:, 0].min(), gap - pts[:, 1].min()]) + np.array(shift)
    pts = pts + off
    return pts, off + d / 2 * f


