"""Parse an ASCII FBX (7.x) scene: models, local transforms, geometry vertices, hierarchy.
Writes world-space bounding boxes per node to JSON. Usage: python3 fbx_parse.py <file.fbx> <out.json>
"""
import sys, re, json, math, pickle
import numpy as np
path, out = sys.argv[1], sys.argv[2]
models = {}; geoms = {}; conns = []
cur = None; curtype = None; depth = 0; invert = None
re_model = re.compile(r'^\tModel: (\d+), "Model::(.*)", "(\w+)" \{')
re_geom = re.compile(r'^\tGeometry: (\d+), "Geometry::(.*)", "(\w+)" \{')
re_p = re.compile(r'^\t\t\tP: "([^"]+)", "[^"]*", "[^"]*", "[^"]*",(.*)$')
with open(path, 'r', errors='replace') as f:
    lines = iter(f)
    for line in lines:
        m = re_model.match(line)
        if m:
            cur = dict(name=m.group(2), kind=m.group(3), props={}); models[int(m.group(1))] = cur; curtype = 'M'; continue
        g = re_geom.match(line)
        if g:
            cur = dict(name=g.group(2), v=None); geoms[int(g.group(1))] = cur; curtype = 'G'; continue
        if line.startswith('\t}'):
            cur = None; curtype = None; continue
        if curtype == 'M':
            p = re_p.match(line)
            if p and p.group(1) in ('Lcl Translation', 'Lcl Rotation', 'Lcl Scaling', 'PreRotation', 'PostRotation', 'RotationPivot', 'ScalingPivot', 'RotationOffset', 'ScalingOffset', 'GeometricTranslation', 'GeometricRotation', 'GeometricScaling', 'RotationOrder', 'InheritType'):
                try: cur['props'][p.group(1)] = [float(x) for x in p.group(2).split(',')]
                except ValueError: pass
        elif curtype == 'G':
            if line.startswith('\t\tVertices: *'):
                buf = []
                for l2 in lines:
                    s = l2.strip()
                    if s.startswith('}'): break
                    if s.startswith('a:'): s = s[2:]
                    buf.append(s)
                cur['v'] = np.array([float(x) for x in ''.join(buf).split(',') if x.strip()]).reshape(-1, 3)
        if line.startswith('\tC: "OO",'):
            a, b = line.strip()[len('C: "OO",'):].split(',')[:2]
            conns.append((int(a), int(b)))
def rot(rx, ry, rz):
    rx, ry, rz = [math.radians(a) for a in (rx, ry, rz)]
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    Rx = np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]); Ry = np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]); Rz = np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
    return Rz @ Ry @ Rx   # FBX default eEulerXYZ
def M4(R=None, t=None, s=None):
    m = np.eye(4)
    if R is not None: m[:3,:3] = R
    if s is not None: m[:3,:3] = m[:3,:3] @ np.diag(s)
    if t is not None: m[:3,3] = t
    return m
def local(p):
    g = lambda k, d: p.get(k, d)
    T = M4(t=g('Lcl Translation', [0,0,0])); R = M4(rot(*g('Lcl Rotation', [0,0,0]))); S = M4(s=g('Lcl Scaling', [1,1,1]))
    Rpre = M4(rot(*g('PreRotation', [0,0,0]))); Rpost = M4(rot(*g('PostRotation', [0,0,0])))
    Rp = M4(t=g('RotationPivot', [0,0,0])); Sp = M4(t=g('ScalingPivot', [0,0,0])); Roff = M4(t=g('RotationOffset', [0,0,0])); Soff = M4(t=g('ScalingOffset', [0,0,0]))
    inv = np.linalg.inv
    return T @ Roff @ Rp @ Rpre @ R @ inv(Rpost) @ inv(Rp) @ Soff @ Sp @ S @ inv(Sp)
parent = {}; geom_of = {}
for a, b in conns:
    if a in models and (b in models or b == 0): parent[a] = b
    elif a in geoms and b in models: geom_of[b] = a
W = {}
def world(i):
    if i == 0 or i not in models: return np.eye(4)
    if i not in W: W[i] = world(parent.get(i, 0)) @ local(models[i]['props'])
    return W[i]
children = {}
for a, b in parent.items(): children.setdefault(b, []).append(a)
bb = {}
def bbox(i):
    if i in bb: return bb[i]
    lo = np.full(3, np.inf); hi = np.full(3, -np.inf)
    if i in geom_of and geoms[geom_of[i]]['v'] is not None:
        p = models[i]['props']
        G = M4(rot(*p.get('GeometricRotation', [0,0,0])), p.get('GeometricTranslation', [0,0,0]), p.get('GeometricScaling', [1,1,1]))
        v = geoms[geom_of[i]]['v']; vw = (world(i) @ G @ np.c_[v, np.ones(len(v))].T).T[:, :3]
        models[i]['vw'] = vw
        lo = np.minimum(lo, vw.min(0)); hi = np.maximum(hi, vw.max(0))
    for c in children.get(i, []):
        l2, h2 = bbox(c); lo = np.minimum(lo, l2); hi = np.maximum(hi, h2)
    bb[i] = (lo, hi); return bb[i]
def path_of(i):
    s = []
    while i in models: s.append(models[i]['name']); i = parent.get(i, 0)
    return '/'.join(reversed(s))
nodes = []
for i in models:
    lo, hi = bbox(i)
    if np.isfinite(lo).all():
        nodes.append(dict(id=i, name=models[i]['name'], kind=models[i]['kind'], path=path_of(i), depth=path_of(i).count('/'), lo=[round(x, 2) for x in lo], hi=[round(x, 2) for x in hi], nchild=len(children.get(i, []))))
json.dump(dict(nodes=nodes), open(out, 'w'))
pickle.dump({i: (path_of(i), models[i]['vw']) for i in models if 'vw' in models[i]}, open(out.replace('.json', '_verts.pkl'), 'wb'))
print(len(models), 'models', len(geoms), 'geoms', len(nodes), 'nodes with geometry')
