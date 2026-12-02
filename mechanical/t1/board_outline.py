"""Board outline and keep-outs for pcb-layout-engineer -> exports/t1-board-outline.dxf (mm, board frame: origin lower-left, x right, y up, viewed from the component (front) side)."""
import math
import ezdxf
import params as P

def to_b(pts): return [(x + P.BOARD_W / 2, y + P.BOARD_L / 2) for x, y in pts]

def rect(msp, x0, x1, y0, y1, layer):
    msp.add_lwpolyline([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], close=True, dxfattribs={'layer': layer})

def label(msp, x, y, text, layer, h=1.2):
    msp.add_text(text, height=h, dxfattribs={'layer': layer, 'insert': (x, y)})

def write(path):
    doc = ezdxf.new('R2010'); doc.units = ezdxf.units.MM; msp = doc.modelspace()
    for name, col in [('BOARD_OUTLINE', 7), ('MOUNT_HOLES', 3), ('MOUNT_KEEPOUT', 8), ('KO_ANTENNA_A', 1), ('KO_COIL_B', 5), ('KO_SLOT_CONTACTS', 6),
                      ('DISPLAY_OUTLINE', 4), ('DISPLAY_FOAM_STRIPS', 8), ('BATTERY_BAY_BACKSIDE', 2), ('CONNECTORS', 30), ('BUTTONS', 150), ('OPENINGS', 40), ('NOTES', 7)]:
        doc.layers.add(name, color=col)
    msp.add_lwpolyline(to_b(P.PCB_OUTLINE), close=True, dxfattribs={'layer': 'BOARD_OUTLINE'})
    for (xb, yb) in P.HOLES_B:
        msp.add_circle((xb, yb), P.HOLE_D / 2, dxfattribs={'layer': 'MOUNT_HOLES'})
        msp.add_circle((xb, yb), 2.75, dxfattribs={'layer': 'MOUNT_KEEPOUT'})
    a = P.ZONE_A; rect(msp, a['x0'], a['x1'], a['y0'], a['y1'], 'KO_ANTENNA_A'); label(msp, a['x0'] + 1, a['y0'] + 1, 'ZONE A antenna+IR: no copper, no metal, no battery', 'KO_ANTENNA_A')
    b = P.ZONE_B; rect(msp, b['x0'], b['x1'], b['y0'], b['y1'], 'KO_COIL_B'); label(msp, b['x0'] + 1, b['y0'] + 1, 'ZONE B coil+ferrite 34x34 (back side stack): copper-free preferred', 'KO_COIL_B')
    xc = P.ZONE_B_CX; yc = P.ZONE_B_CY
    rect(msp, P.ZONE_B['x0'] + 0.5, P.ZONE_B['x0'] + 5.5, P.ZONE_B_CY - 3.2, P.ZONE_B_CY + 3.2, 'KO_SLOT_CONTACTS'); label(msp, P.ZONE_B['x0'] + 0.5, P.ZONE_B_CY + 3.8, '5 slot contacts', 'KO_SLOT_CONTACTS')
    x0, x1 = P.DISP_CX_B - P.DISP_W / 2, P.DISP_CX_B + P.DISP_W / 2; y0, y1 = P.DISP_Y0_B, P.DISP_Y0_B + P.DISP_H
    rect(msp, x0, x1, y0, y1, 'DISPLAY_OUTLINE'); label(msp, x0 + 1, y1 - 2, 'DISPLAY 35.8x52.1 (z limit 5.4 under it)', 'DISPLAY_OUTLINE')
    rect(msp, x0, x0 + 2.0, y0 + 6, y1 - 6, 'DISPLAY_FOAM_STRIPS'); rect(msp, x1 - 2.0, x1, y0 + 6, y1 - 6, 'DISPLAY_FOAM_STRIPS')
    rect(msp, x0 + 5, x1 - 5, y0 - 0.0, y0 + 3.5, 'DISPLAY_FOAM_STRIPS'); label(msp, x0 + 6, y0 + 0.5, 'FPC connector zone (45-pin 0.5 mm ZIF, height ASSUMPTION <= 1.5)', 'DISPLAY_OUTLINE', 0.9)
    v = P.BAY; rect(msp, v['x0'], v['x1'], v['y0'], v['y1'], 'BATTERY_BAY_BACKSIDE'); label(msp, v['x0'] + 1, v['y0'] + 1, 'BATTERY BAY (bottom side z limit 1.2 mm)', 'BATTERY_BAY_BACKSIDE')
    u = P.USBC; rect(msp, u['xb'] - u['w'] / 2, u['xb'] + u['w'] / 2, -u['overhang'], -u['overhang'] + u['d'], 'CONNECTORS'); label(msp, u['xb'] - 4, 8, 'USB-C front 1.2 past edge', 'CONNECTORS', 0.9)
    s = P.SD; rect(msp, s['xb'] - 5.9, s['xb'] + 5.9, -1.0, 14.0, 'CONNECTORS'); label(msp, s['xb'] - 5, 8, 'microSD (ASSUMPTION 12x15)', 'CONNECTORS', 0.9)
    h = P.HDR; w = h['pins'] * h['pitch']; rect(msp, -1.0, h['depth'] - 1.0, h['yb'] - w / 2, h['yb'] + w / 2, 'CONNECTORS'); label(msp, 0.5, h['yb'], 'GPIO 2x9', 'CONNECTORS', 0.9)
    rect(msp, 0.0, 3.0, P.PWR['yb'] - 2.5, P.PWR['yb'] + 2.5, 'CONNECTORS'); label(msp, 0.2, P.PWR['yb'] + 3, 'PWR side switch (face x_b=0.2)', 'CONNECTORS', 0.9)
    d = P.DPAD; msp.add_circle((d['xb'], d['yb']), d['R'], dxfattribs={'layer': 'BUTTONS'})
    for k in range(4):
        msp.add_circle((d['xb'] + d['post_r'] * math.cos(math.radians(k * 90)), d['yb'] + d['post_r'] * math.sin(math.radians(k * 90))), 1.0, dxfattribs={'layer': 'BUTTONS'})
    msp.add_circle((d['xb'], d['yb']), 1.0, dxfattribs={'layer': 'BUTTONS'}); label(msp, d['xb'] - 5, d['yb'] - 13, 'D-PAD switches (post centres)', 'BUTTONS', 0.9)
    for nm, c in (('BACK', P.BACK), ('CONFIRM', P.CONF)):
        msp.add_circle((c['xb'], c['yb']), 1.0, dxfattribs={'layer': 'BUTTONS'}); msp.add_circle((c['xb'], c['yb']), c['r'], dxfattribs={'layer': 'BUTTONS'}); label(msp, c['xb'] - 4, c['yb'] + 4, nm, 'BUTTONS', 0.9)
    msp.add_circle((P.CONF['xb'], P.CONF['yb']), P.CONF['guard_out'], dxfattribs={'layer': 'BUTTONS'})
    msp.add_circle(P.STATUS_LED_B, 0.9, dxfattribs={'layer': 'OPENINGS'}); label(msp, P.STATUS_LED_B[0] + 1.5, P.STATUS_LED_B[1], 'status RGB LED (front hole)', 'OPENINGS', 0.9)
    msp.add_text('activity LED: top-left chamfer slit', height=0.9, dxfattribs={'layer': 'OPENINGS', 'insert': (1.0, 103.5)})
    rect(msp, P.IR['xb'] - P.IR['len'] / 2, P.IR['xb'] + P.IR['len'] / 2, 99.0, 103.0, 'OPENINGS'); label(msp, P.IR['xb'] - 6, 96.5, 'IR emitter+receiver behind top window', 'OPENINGS', 0.9)
    for k in range(P.SPK['n']):
        x = P.SPK['xb0'] + k * P.SPK['pitch']; rect(msp, x - 0.6, x + 0.6, P.SPK['yb'] - 2.5, P.SPK['yb'] + 2.5, 'OPENINGS')
    label(msp, 6, 0.0, 'sound slots (front wall)', 'OPENINGS', 0.9)
    msp.add_circle((P.IBUTTON['xb'], 0.0), 3.0, dxfattribs={'layer': 'OPENINGS'}); label(msp, P.IBUTTON['xb'] - 5, 4, 'iButton contact (end wall, z 6)', 'OPENINGS', 0.9)
    label(msp, 0, -4, 'T1 board outline 45 x 105, origin lower-left, front view, mm. See docs/mechanical/t1-board-outline.md', 'NOTES')
    doc.saveas(path)

if __name__ == '__main__':
    write('exports/t1-board-outline.dxf')
