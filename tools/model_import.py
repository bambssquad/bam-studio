#!/usr/bin/env python3
"""Impor model 3D (GLB/GLTF/OBJ/STL/PLY/DAE/3DM/IFC; FBX lewat Blender bila ada) → assets/imp/model.json + model.bin.
Tiap mesh diberi kategori dari nama node/mesh/material/layer, lalu dari bentuknya. Koordinat dipindah ke bingkai proyek
(meter, y ke atas) memakai PROJECT.json "model": {"file", "mode": "ganti"|"tambah", "unit": "m"|"mm"|"cm", "zUp": true, "offset": [x,y,z], "rotY": derajat}.
pemakaian: model_import.py <folder proyek> [file model]"""
import sys, os, json, re, numpy as np
pd = sys.argv[1]; PJ = json.load(open(os.path.join(pd, 'project.json'))); MC = PJ.get('model', {})
src = sys.argv[2] if len(sys.argv) > 2 else os.path.join(pd, MC['file']); ext = os.path.splitext(src)[1].lower()
UNIT = {'m': 1, 'cm': .01, 'mm': .001, 'ft': .3048, 'in': .0254}
RULES = [('pondasi', r'pondasi|foundation|footing|pile|strauss|bore|pedestal|pile ?cap'), ('sloof', r'sloof|tie ?beam|grade ?beam'), ('kolom', r'kolom|column|\bcol\b|post|tiang'),
         ('kuda', r'kuda|rafter|truss|portal|frame'), ('gording', r'gording|purlin|girt'), ('atap', r'atap|roof|spandek|seng|zinc|genteng'), ('talang', r'talang|gutter'),
         ('kanopi', r'kanopi|canopy|sosoran|awning'), ('pintu', r'pintu|door|rolling|shutter|gate'), ('clad', r'clad|cladding|metal ?sheet|siding'),
         ('dinding', r'dinding|wall|bata|brick|hebel|partition'), ('lantai', r'lantai|floor|slab|pelat lantai|ground'), ('kuda', r'balok|beam')]
MAT = {'pondasi': 'concrete', 'sloof': 'concrete', 'kolom': 'steel', 'kuda': 'steel', 'gording': 'galv', 'atap': 'zinc', 'talang': 'galv', 'kanopi': 'steel', 'pintu': 'doorP', 'clad': 'zincW', 'dinding': 'plaster', 'lantai': 'floor', 'lain': 'concrete'}
def cat_of(name):
    s = (name or '').lower()
    for c, rx in RULES:
        if re.search(rx, s): return c
    return None
parts = []  # (nama, kategori|None, verts Nx3, faces Mx3)
if ext in ('.glb', '.gltf', '.obj', '.stl', '.ply', '.dae', '.off', '.3mf'):
    import trimesh
    sc = trimesh.load(src, force='scene')
    for node in sc.graph.nodes_geometry:
        T, gname = sc.graph[node]; m = sc.geometry[gname]
        if not hasattr(m, 'faces') or len(m.faces) == 0: continue
        v = trimesh.transform_points(m.vertices, T); mn = getattr(getattr(m, 'visual', None), 'material', None); mname = getattr(mn, 'name', '') or ''
        parts.append((f'{node} {gname} {mname}', cat_of(f'{node} {gname} {mname}'), v, np.asarray(m.faces)))
elif ext == '.3dm':
    import rhino3dm
    f = rhino3dm.File3dm.Read(src); layers = {i: l.FullPath for i, l in enumerate(f.Layers)}
    for o in f.Objects:
        g = o.Geometry; nm = f'{layers.get(o.Attributes.LayerIndex, "")} {o.Attributes.Name or ""}'; meshes = []
        if isinstance(g, rhino3dm.Mesh): meshes = [g]
        elif isinstance(g, rhino3dm.Brep):
            for fc in g.Faces:
                m = fc.GetMesh(rhino3dm.MeshType.Any)
                if m: meshes.append(m)
        elif isinstance(g, rhino3dm.Extrusion):
            m = g.GetMesh(rhino3dm.MeshType.Any)
            if m: meshes.append(m)
        for m in meshes:
            v = np.array([[p.X, p.Y, p.Z] for p in m.Vertices]); F = []
            for i in range(len(m.Faces)):
                a = m.Faces[i]; F.append([a[0], a[1], a[2]]);
                if a[2] != a[3]: F.append([a[0], a[2], a[3]])
            if len(F): parts.append((nm, cat_of(nm), v, np.array(F)))
    MC.setdefault('zUp', True)
elif ext == '.ifc':
    import ifcopenshell, ifcopenshell.geom
    f = ifcopenshell.open(src); st = ifcopenshell.geom.settings(); st.set(st.USE_WORLD_COORDS, True)
    IFC = {'IfcColumn': 'kolom', 'IfcBeam': 'kuda', 'IfcMember': 'gording', 'IfcRoof': 'atap', 'IfcSlab': 'lantai', 'IfcWall': 'dinding', 'IfcWallStandardCase': 'dinding', 'IfcFooting': 'pondasi', 'IfcPile': 'pondasi', 'IfcDoor': 'pintu', 'IfcPlate': 'clad', 'IfcCovering': 'clad'}
    for e in f.by_type('IfcProduct'):
        if not e.Representation: continue
        try: sh = ifcopenshell.geom.create_shape(st, e)
        except Exception: continue
        v = np.array(sh.geometry.verts).reshape(-1, 3); F = np.array(sh.geometry.faces).reshape(-1, 3); nm = f'{e.is_a()} {e.Name or ""}'
        if e.is_a() == 'IfcSlab' and 'roof' in (getattr(e, 'PredefinedType', '') or '').lower(): c = 'atap'
        else: c = IFC.get(e.is_a()) or cat_of(nm)
        if len(F): parts.append((nm, c, v, F))
    MC.setdefault('zUp', True)
elif ext == '.fbx':
    import subprocess, shutil, tempfile
    bl = shutil.which('blender')
    if not bl: raise SystemExit('FBX butuh Blender (tidak ada). Ekspor ulang ke GLB/OBJ dari aplikasinya.')
    tmp = tempfile.mktemp(suffix='.glb'); subprocess.run([bl, '-b', '--python-expr', f"import bpy;bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath=r'{src}');bpy.ops.export_scene.gltf(filepath=r'{tmp}')"], check=True)
    os.execv(sys.executable, [sys.executable, __file__, pd, tmp])
else: raise SystemExit(f'format {ext} belum didukung: ekspor ke GLB/OBJ/IFC/3DM (SKP & RVT: ekspor dari SketchUp/Revit dulu)')
# transformasi ke bingkai proyek
k = UNIT.get(MC.get('unit', 'm'), 1); off = np.array(MC.get('offset', [0, 0, 0]), float); ry = np.radians(MC.get('rotY', 0)); zup = MC.get('zUp', False)
def tf(v):
    v = v * k
    if zup: v = np.stack([v[:, 0], v[:, 2], -v[:, 1]], 1)  # Z-atas → Y-atas (y_baru = z, z_baru = -y)
    c, s = np.cos(ry), np.sin(ry); v = np.stack([v[:, 0] * c + v[:, 2] * s, v[:, 1], -v[:, 0] * s + v[:, 2] * c], 1); return v + off
allv = np.concatenate([tf(p[2]) for p in parts]) if parts else np.zeros((1, 3)); y0 = float(np.percentile(allv[:, 1], 1)); ymax = float(allv[:, 1].max())
if MC.get('autoGround', True): off[1] -= y0  # lantai model → y = 0
out, buf, o = [], [], 0
for nm, c, v, F in parts:
    v = tf(v); tri = v[F].reshape(-1, 3).astype(np.float32); lo, hi = v.min(0), v.max(0); d = hi - lo
    if c is None:  # tebak dari bentuk
        if d[1] > 2.5 * max(d[0], d[2]) and d[1] > 2: c = 'kolom'
        elif lo[1] < .3 and d[1] < .4 and d[0] * d[2] > 20: c = 'lantai'
        elif lo[1] > .6 * (ymax - y0): c = 'atap' if d[0] * d[2] > 10 else 'gording'
        elif hi[1] < .2: c = 'pondasi'
        elif d[1] > 1.5 and min(d[0], d[2]) < .5: c = 'dinding'
        else: c = 'lain'
    out.append({'n': nm.strip()[:80], 'cat': c, 'mat': MAT.get(c, 'concrete'), 'o': o, 'c': len(tri) // 3, 'box': [round(float(x), 3) for x in [*lo, *hi]]}); buf.append(tri); o += len(tri) // 3
os.makedirs(os.path.join(pd, 'assets/imp'), exist_ok=True)
(np.concatenate(buf) if buf else np.zeros((0, 3), np.float32)).tofile(os.path.join(pd, 'assets/imp/model.bin'))
json.dump({'parts': out, 'tris': o}, open(os.path.join(pd, 'assets/imp/model.json'), 'w'))
from collections import Counter; C = Counter(p['cat'] for p in out)
print(json.dumps({'objek': len(out), 'segitiga': o, 'kategori': C, 'bbox': [round(float(x), 2) for x in [*allv.min(0), *allv.max(0)]]}))
