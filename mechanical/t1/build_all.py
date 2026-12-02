"""Build every T1 part, check it, export STEP / STL / 3MF into exports/.  Run:  python3 -I build_all.py   (from mechanical/t1)."""
import json, os, sys, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build123d import Pos, Rot, Compound, export_step, export_stl, Mesher
import params as P
import back_shell, front_shell, coil_carrier, bumper_band, btn_dpad, btn_round, btn_power, confirm_guard, reference_bodies as R, board_outline
import trimesh

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'exports')
os.makedirs(OUT + '/stl', exist_ok=True); os.makedirs(OUT + '/3mf', exist_ok=True); os.makedirs(OUT + '/step', exist_ok=True)
DENS = {'PETG': 1.27e-3, 'TPU': 1.21e-3}   # g per mm3

# name: (shape in assembled pose, material, print transform)
flipx = lambda s: Rot(X=180) * s
printed = {
    'front_shell':  (front_shell.build(), 'PETG', flipx),
    'back_shell':   (back_shell.build(), 'PETG', lambda s: s),
    'coil_carrier': (coil_carrier.build(), 'PETG', lambda s: s),
    'bumper_band':  (bumper_band.build(), 'TPU', lambda s: s),
    'dpad_petal_N': (btn_dpad.petal(1), 'PETG', flipx), 'dpad_petal_E': (btn_dpad.petal(0), 'PETG', flipx),
    'dpad_petal_S': (btn_dpad.petal(3), 'PETG', flipx), 'dpad_petal_W': (btn_dpad.petal(2), 'PETG', flipx),
    'dpad_centre':  (btn_dpad.centre(), 'PETG', flipx),
    'btn_back':     (btn_round.back(), 'PETG', flipx), 'btn_confirm': (btn_round.confirm(), 'PETG', flipx),
    'confirm_guard': (confirm_guard.build(), 'TPU', flipx),
    'btn_power':    (btn_power.build(), 'PETG', lambda s: Rot(Y=-90) * s),
}
refs = {'ref_pcb': R.pcb(), 'ref_display': R.display(), 'ref_lens': R.lens(), 'ref_battery': R.battery(), 'ref_foam': R.foam(), 'ref_chip': R.chip(),
        'ref_ferrite': R.ferrite(), 'ref_nfc_flex': R.nfc_flex(), 'ref_lf_coil': R.lf_coil(), 'ref_usbc': R.usbc(), 'ref_header': R.header(), 'ref_microsd': R.microsd()}
for i, s in enumerate(R.switches()): refs[f'ref_switch{i}'] = s
for i, s in enumerate(R.screws()): refs[f'ref_screw{i}'] = s

def settle(s):
    bb = s.bounding_box(); return Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, -bb.min.Z) * s

report = {'params': P.summary(), 'parts': {}, 'interference': [], 'mass_g': {}}
printed_pose = {}
for name, (shape, mat, tf) in printed.items():
    shape.label = name
    pp = settle(tf(shape)); printed_pose[name] = pp
    stl = f'{OUT}/stl/{name}.stl'; export_stl(pp, stl, tolerance=0.005, angular_tolerance=0.1)
    m = trimesh.load(stl)
    bb = shape.bounding_box(); pb = pp.bounding_box()
    report['parts'][name] = dict(material=mat, volume_mm3=round(shape.volume, 1), mesh_volume_mm3=round(float(m.volume), 1), mass_g=round(shape.volume * DENS[mat], 2),
        valid_solid=bool(shape.is_valid), solids=len(shape.solids()), watertight=bool(m.is_watertight), winding_ok=bool(m.is_winding_consistent),
        bbox_assembled_mm=[round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2)], bbox_print_mm=[round(pb.size.X, 2), round(pb.size.Y, 2), round(pb.size.Z, 2)])
    mm = Mesher(); mm.add_shape(pp, linear_deflection=0.005, angular_deflection=0.1); mm.write(f'{OUT}/3mf/{name}.3mf')

# print plates (3MF, MK3 bed 250 x 210): arranged in rows, each part already face-down
def plate(names, path):
    mm = Mesher(); x = -100.0; y = 60.0; rowh = 0
    for n in names:
        s = printed_pose[n]; bb = s.bounding_box()
        if x + bb.size.X > 110: x = -100.0; y -= rowh + 6; rowh = 0
        mm.add_shape(Pos(x - bb.min.X, y - bb.min.Y, 0) * s, linear_deflection=0.005, angular_deflection=0.1)
        x += bb.size.X + 6; rowh = max(rowh, bb.size.Y)
    mm.write(path)
plate(['front_shell', 'back_shell', 'coil_carrier', 'dpad_petal_N', 'dpad_petal_E', 'dpad_petal_S', 'dpad_petal_W', 'dpad_centre', 'btn_back', 'btn_confirm', 'btn_power'], f'{OUT}/3mf/t1-plate-petg.3mf')
plate(['bumper_band', 'confirm_guard'], f'{OUT}/3mf/t1-plate-tpu.3mf')

# assembly exports
asm = Compound(children=[s for s, _, _ in printed.values()] + list(refs.values()), label='T1 assembly')
export_step(asm, f'{OUT}/step/t1-assembly.step')
for name, (shape, _, _) in printed.items(): export_step(Compound(children=[Pos(0, 0, 0) * shape], label=name), f'{OUT}/step/{name}.step')
mm = Mesher(); [mm.add_shape(s, linear_deflection=0.01, angular_deflection=0.15) for s, _, _ in printed.values()]; mm.write(f'{OUT}/3mf/t1-assembly-printed-parts.3mf')

# overall size
allp = Compound(children=[s for s, _, _ in printed.values()])
bb = allp.bounding_box()
report['overall_mm'] = [round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2)]
report['overall_mm_with_power_cap_and_guard'] = report['overall_mm']

# interference
bodies = {**{k: v[0] for k, v in printed.items()}, **refs}
ok_pairs = []   # (a, b, reason) touching or intended
names = list(bodies)
t0 = time.time()
for a, b in itertools.combinations(names, 2):
    if a.startswith('ref_') and b.startswith('ref_'): 
        pass
    ba, bb_ = bodies[a].bounding_box(), bodies[b].bounding_box()
    if (ba.max.X < bb_.min.X or bb_.max.X < ba.min.X or ba.max.Y < bb_.min.Y or bb_.max.Y < ba.min.Y or ba.max.Z < bb_.min.Z or bb_.max.Z < ba.min.Z): continue
    try: v = (bodies[a] & bodies[b]).volume
    except Exception as e: v = -1
    if v > 0.05 or v < 0: report['interference'].append([a, b, round(v, 2)])
report['interference_check_s'] = round(time.time() - t0, 1)

# mass
pm = sum(p['mass_g'] for p in report['parts'].values())
comp = {'display (datasheet 9 g)': 9.0, 'cell (CPC page 20 g; datasheet sheet 25 g)': 22.5, 'PCB FR4 + parts ASSUMPTION': 22.0, 'lens 1.0 acrylic': 2.6, 'IR window': 0.3,
        'ferrite, NFC flex, 125 kHz coil ASSUMPTION': 5.0, 'foam pad and gaskets ASSUMPTION': 0.8, 'inserts, screws': 2.0, 'GPIO socket, USB-C, microSD ASSUMPTION': 3.5,
        'switches, speaker, vibration motor ASSUMPTION': 3.5, 'wiring and tape ASSUMPTION': 1.5}
report['mass_g'] = dict(printed_parts_solid_upper_bound=round(pm, 1), **comp, total=round(pm + sum(comp.values()), 1))
board_outline.write(f'{OUT}/t1-board-outline.dxf')
json.dump(report, open(f'{OUT}/t1-metrics.json', 'w'), indent=1)
print(json.dumps(report, indent=1))
