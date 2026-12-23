"""Control, fast-path check, layer-order pin-down."""
from common import *
control(); check_fast()
print("\nLayer order (layers[0] = room side; tmm applies matrices incident side first)")
print("name".ljust(44), COLS)
for n, (L, p, Rs, m) in REFS.items():
    print(n.ljust(44), np.round(metrics(make_stack(L, p, Rs, m)), 3))
    print((n + "  REVERSED (dense to room)").ljust(44), np.round(metrics(make_stack(L[::-1], p, Rs, m)), 3))
# bare-wall alpha recorded in saved file's runs, if any used this wall
import json
sv = json.load(open(ROOT / "data/walls/30x200|160x25 winner.json"))
st = WallStack(**sv); print("saved file == REFS['saved winner']:", np.allclose(metrics(st), metrics(make_stack(*REFS["saved winner"][:2], 300, .3))))
