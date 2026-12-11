"""Reviewer's own stack geometry (report 47). Written from the brief only: footprint 1.41 m wide x 0.717 m deep,
rotated by yaw and pushed into the front-left corner until 20 mm from both walls. Does NOT import the analysts' code.
Frame: x from the left side wall, y from the front wall. Yaw 0 = facing +y (down the room), 90 = facing +x.
Run: python3 rgeom.py > rgeom_out.txt      Everything printed is COMPUTED geometry. Nothing is measured. 2026-12-10."""
import numpy as np

BW, BD, GAP = 1.41, 0.717, 0.02
ROOM_W, ROOM_D, ROOM_H = 6.24, 5.81, 2.84


def stack(yaw_deg):
    t = np.radians(yaw_deg)
    f = np.array([np.sin(t), np.cos(t)])          # facing direction
    u = np.array([np.cos(t), -np.sin(t)])         # along the baffle
    c = np.array([s * BW / 2 * u + e * BD / 2 * f for s, e in ((-1, -1), (1, -1), (1, 1), (-1, 1))])  # back-left, back-right, front-right, front-left
    c = c - c.min(0) + GAP
    centre = c.mean(0)
    mouth = centre + BD / 2 * f                   # centre of the front face
    return dict(corners=c, f=f, u=u, centre=centre, mouth=mouth)


def inside_rect(P, s):
    d = P - s['centre']
    return (np.abs(d @ s['u']) <= BW / 2) & (np.abs(d @ s['f']) <= BD / 2)


def areas(yaw_deg, h=0.002):
    """sealed = floor that cannot be reached from the room (flood-free definition: cells that are 'behind' the box,
    i.e. dominated toward the corner by the BACK edge chain); taken = box + every cell that has box both further
    along +x at its y or further along +y at its x ... implemented as the corner-ward shadow of the box:
    a cell (x,y) is taken if some box point (bx,by) has bx>=x and by>=y."""
    s = stack(yaw_deg)
    n = int(1.8 / h)
    xs = (np.arange(n) + 0.5) * h
    X, Y = np.meshgrid(xs, xs, indexing='ij')
    box = inside_rect(np.column_stack([X.ravel(), Y.ravel()]), s).reshape(n, n)
    # shadow toward the corner: reverse cumulative OR along x then along y
    sh = np.flip(np.maximum.accumulate(np.flip(box, 0), 0), 0)
    sh = np.flip(np.maximum.accumulate(np.flip(sh, 1), 1), 1)
    taken = sh.sum() * h * h
    # sealed: shadow cells that are not box and cannot reach the room moving only +x or +y without crossing the box
    # (cells with box both to their +x side and to their +y side)
    bx = np.flip(np.maximum.accumulate(np.flip(box, 0), 0), 0)   # box somewhere at larger x, same y
    by = np.flip(np.maximum.accumulate(np.flip(box, 1), 1), 1)   # box somewhere at larger y, same x
    sealed = (bx & by & ~box).sum() * h * h
    return dict(box=box.sum() * h * h, taken=taken, sealed=sealed, wasted=taken - box.sum() * h * h)


if __name__ == '__main__':
    print('Reviewer geometry, left stack. Lengths m, areas m2.')
    print('yaw | corners (x,y) back-L, back-R, front-R, front-L | mouth x (from side wall), y (from front wall) | baffle plane from corner | reach along front wall / side wall | farthest pt from corner | sealed behind | taken | wasted')
    for a in (0, 15, 30, 45, 60, 75, 90):
        s = stack(a); c = s['corners']; A = areas(a)
        bp = float(s['mouth'] @ s['f'])           # distance of the baffle plane from the corner point (0,0) along the facing direction
        print(f"{a:3d} | " + ' '.join(f"({p[0]:.3f},{p[1]:.3f})" for p in c) +
              f" | {s['mouth'][0]:.3f}, {s['mouth'][1]:.3f} | {bp:.3f} | {c[:,0].max():.3f} / {c[:,1].max():.3f} | {np.hypot(c[:,0], c[:,1]).max():.3f}"
              f" | {A['sealed']:.3f} | {A['taken']:.3f} | {A['wasted']:.3f}")
        assert abs(c[:, 0].min() - GAP) < 1e-12 and abs(c[:, 1].min() - GAP) < 1e-12
    # 45 deg by hand: back corners on the gap lines, back edge length BW -> legs BW/sqrt2
    leg = BW / np.sqrt(2)
    print(f"\nhand check 45 deg: back-edge legs {leg:.3f} m; triangle inside the gap lines {0.5*leg*leg:.3f} m2; "
          f"to the walls incl. the two 20 mm slits {(leg+GAP)**2 - 0.5*leg*leg:.3f} m2; "
          f"mouth from each wall = (BW/2 + BD)/sqrt2 + gap = {(BW/2+BD)/np.sqrt(2)+GAP:.3f} m")
    # five-sided corner-filling box at 45 deg, same area, 1.41 m baffle, end faces square to the walls
    area = BW * BD; hb = BW / (2 * np.sqrt(2))
    L = np.sqrt(area + 0.5 * (BW / np.sqrt(2)) ** 2)      # wall leg: L^2 - 0.5*(BW/sqrt2)^2 = area
    cm = L - hb
    print(f"five-sided box at 45 deg (area {area:.3f} m2, touching the walls): wall legs {L:.3f} m, end faces {cm-hb:.3f} m, "
          f"baffle centre {cm:.3f} m from each wall, baffle plane {cm*np.sqrt(2):.3f} m from the corner, farthest point {np.hypot(L, cm-hb):.3f} m")
    print(f"   -> horn mouth flush with that baffle is {cm:.3f} m from each wall (report 35 assumed 0.76 m; rectangle gives {(BW/2+BD)/np.sqrt(2)+GAP:.3f} m)")
