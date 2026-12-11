#!/usr/bin/env python3
"""
Square flat-pack TLUD wood stove, FreeCAD 26.3, Method 2.
Working dir: D:\\AI\\Muse\\FreeCad\\Test01  (mirror ~/workspace/freecad_demo/Test01)

FINAL SPEC (authorised, do not change without user):
- Top pot opening 200x200 mm (outer), no front door, camping cooking, no chimney, outdoor only.
- Double-wall TLUD / Solo style, SQUARE flat plates, slot assembly.
- FULLY NO WELD, all slot + lock clip, hand disassembly, fully flat-pack.
- Material 304 stainless, 2 mm all plates. Only flat laser cutting, NO bending.
- Max assembled dimensions <=200 mm in every axis.
- Laser bed 500x500 mm, slot clearance 0.2 mm => slot width 2.2 mm for 2 mm plate.

RESOLVED DIMENSIONS (my engineering choices, documented):
- Total assembled height INCLUDING pot supports = 200 mm.
  Hence: bottom plate Z 0-2, walls Z 0-185, top frame (rim ring) Z 183-185,
  pot supports Z 185-200 (15 mm above rim), lock clips Z 185-200.
- Outer footprint 200x200, outer walls 200 wide x 185 tall, thickness 2.
- Double-wall gap 12 mm. Inner clear firebox 168x168.
  Inner walls 168 wide x 183 tall, thickness 2, bottom legs to Z 0,
  main bottom at Z 20 (primary air passes under inner wall, below grate).
- Grate at Z 39-41, 168x168 + tabs, slots 5x 120x8 mm.
- Primary air: outer walls, 6 slots/wall, 20x6 mm at Z 8-14.
  Total 24 slots x 120 mm2 = 2880 mm2.
- Secondary air: inner walls, 6x D6 holes/wall at Z 165, spacing 25 mm.
  Total 24 holes x 28.27 mm2 = 678.6 mm2. Air preheats in the 12 mm gap.
- Top frame: ring 200x200 outer, 168x168 inner opening, Z 183-185.
  Outer edge has notches (2.1 deep) for outer-wall top tabs.
  Inner opening 168x168 is the flame exit; the "200x200 top opening"
  is the outer pot opening / rim, as that is the only reading consistent
  with the 200 mm max.
- Pot supports: 2 crossing plates, 200 long x 15 tall above rim,
  half-lap slot in the middle (2.2 wide, 7.5 deep), flat bottom at
  Z 185, gravity-held on the top frame rim and cross-locked.
  No bottom tabs: the tabs in an earlier draft sat over the inner
  opening (not over the rim), so they locked nothing and hung in
  the flame path - they were removed. No slots cut in the top frame
  for them - that would slit the ring.
- Locking: NO through-pin. A through-pin through a top tab would have
  to protrude in Y beyond the 200 mm footprint to lock (pin length
  along Y, tab at Y=-99). Instead: 4 identical drop-over lock clips,
  40 wide x 15 tall x 2, U-slot 20.4 wide x 10 deep in the bottom edge.
  Clip drops over a SIDE top tab of each outer wall (left side tab,
  tab sticks 10 mm above the top frame, to Z 193), clip bottom sits
  on the top frame at Z 185, clip top at Z 200. Tab cannot pull down
  through the top frame without lifting the clip. Lift clip up to
  disassemble. The side tab is used, not the centre tab: the centre
  tab is where the pot supports cross, and a clip there would collide
  with a pot support (20 mm3 overlap found in verification).
  This is the documented alternative locking design.
- Corner finger joints: outer and inner walls have alternating side
  tabs (Type A: Z 2-32, 62-92, 122-152; Type B: Z 32-62, 92-122,
  152-182), tab depth 2 mm (through adjacent wall), 0.4 mm Z-gap
  between tabs for assembly / thermal expansion.
- Sketches: NO dimensional constraints (FreeCAD 26.3 lesson from
  build_sheetmetal_sm.py - obvious dimensions are flagged redundant
  and break a Pad with a NULL shape). Geometry is placed at exact
  coordinates; verification is by geometry / volume / DXF read-back.
"""
import math
import os

import FreeCAD as App
import Part

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
FCSTD = os.path.join(OUT_DIR, "wood_stove.FCStd")
STEP = os.path.join(OUT_DIR, "wood_stove.step")

T = 2.0
SLOT = 2.2
OUTER = 200.0
GAP = 12.0
INNER_CLEAR = 168.0
WALL_H = 185.0
DENSITY = 7.93  # 304 SS, g/cm3


def _add_line(sk, p1, p2):
    return sk.addGeometry(Part.LineSegment(App.Vector(p1[0], p1[1], 0),
                                           App.Vector(p2[0], p2[1], 0)), False)


def add_polyline(sk, pts):
    # pts: list of (x,y), closed loop, no duplicate consecutive points
    clean = []
    for p in pts:
        if not clean or (abs(p[0] - clean[-1][0]) > 1e-9 or abs(p[1] - clean[-1][1]) > 1e-9):
            clean.append(p)
    # outline generators sometimes end at the start point; drop it,
    # add_polyline closes the loop itself (otherwise zero-length line)
    if len(clean) > 1 and abs(clean[-1][0] - clean[0][0]) < 1e-9 and abs(clean[-1][1] - clean[0][1]) < 1e-9:
        clean.pop()
    n = len(clean)
    for i in range(n):
        _add_line(sk, clean[i], clean[(i + 1) % n])


def add_rect(sk, x1, y1, x2, y2):
    add_polyline(sk, [(x1, y1), (x2, y1), (x2, y2), (x1, y2)])


def add_circle(sk, cx, cy, dia):
    sk.addGeometry(Part.Circle(App.Vector(cx, cy, 0), App.Vector(0, 0, 1), dia / 2.0), False)


# ---------- outline generators (local sketch coords, mm) ----------

def wall_outline(W, side_tabs, bottom_tabs, top_tabs, bottom_main, top_main=183.0):
    """W=total width, bottom_main/top_main = v of main bottom/top edges.
    bottom_tabs/top_tabs: list of (u1,u2) protruding to v=0 / v=185.
    side_tabs: list of (v1,v2) protruding to u=0 / u=W."""
    pts = []
    pts.append((2.0, bottom_main))
    for a, b in bottom_tabs:
        pts += [(a, bottom_main), (a, 0.0), (b, 0.0), (b, bottom_main)]
    pts.append((W - 2.0, bottom_main))
    for a, b in side_tabs:
        pts += [(W - 2.0, a), (W, a), (W, b), (W - 2.0, b)]
    pts.append((W - 2.0, top_main))
    for a, b in reversed(top_tabs):
        pts += [(b, top_main), (b, 185.0), (a, 185.0), (a, top_main)]
    pts.append((2.0, top_main))
    for a, b in reversed(side_tabs):
        pts += [(2.0, b), (0.0, b), (0.0, a), (2.0, a)]
    return pts


def plate_notched_square(size, notch_ranges, depth=2.1):
    """Square outline 0..size, with rectangular notches (depth inward)
    on all four sides. notch_ranges: list of (a,b) along each side."""
    pts = []
    # front edge v=0, left->right
    pts.append((0.0, 0.0))
    for a, b in notch_ranges:
        pts += [(a, 0.0), (a, depth), (b, depth), (b, 0.0)]
    pts.append((size, 0.0))
    # right edge u=size, bottom->top
    for a, b in notch_ranges:
        pts += [(size, a), (size - depth, a), (size - depth, b), (size, b)]
    pts.append((size, size))
    # back edge v=size, right->left
    for a, b in reversed(notch_ranges):
        pts += [(b, size), (b, size - depth), (a, size - depth), (a, size)]
    pts.append((0.0, size))
    # left edge u=0, top->bottom
    for a, b in reversed(notch_ranges):
        pts += [(0.0, b), (depth, b), (depth, a), (0.0, a)]
    return pts


# ---------- plate definitions ----------

BT = [(25.0, 45.0), (90.0, 110.0), (155.0, 175.0)]          # bottom/top tabs
TAB_A = [(2.0, 32.0), (62.0, 92.0), (122.0, 152.0)]          # side tabs type A
TAB_B = [(32.0, 62.0), (92.0, 122.0), (152.0, 182.0)]        # side tabs type B
PRIMARY = [(x, x + 20.0) for x in (15.0, 45.0, 75.0, 105.0, 135.0, 165.0)]


def outer_wall_plate(side_tabs):
    outline = wall_outline(200.0, side_tabs, BT, BT, 2.0)
    cuts = [('rect', x1, 8.0, x2, 14.0) for (x1, x2) in PRIMARY]
    return outline, cuts


def inner_wall_plate(side_tabs):
    # bottom legs, main bottom at v=20
    legs = [(14.0, 34.0), (74.0, 94.0), (134.0, 154.0)]
    outline = wall_outline(168.0, side_tabs, legs, [], 20.0)
    cuts = []
    for cx in (21.0, 46.0, 71.0, 96.0, 121.0, 146.0):
        cuts.append(('circle', cx, 165.0, 6.0))
    cuts.append(('rect', 69.0, 38.9, 99.0, 41.1))  # grate slot
    return outline, cuts


def bottom_plate():
    outline = plate_notched_square(200.0, BT, depth=2.1)
    cuts = []
    # inner wall legs: 3 per side, slot 20 x 2.2
    for (a, b) in [(30.0, 50.0), (90.0, 110.0), (150.0, 170.0)]:
        cuts.append(('rect', a, 13.9, b, 16.1))    # inner front, Y -86..-84
        cuts.append(('rect', a, 183.9, b, 186.1))  # inner back
        cuts.append(('rect', 13.9, a, 16.1, b))    # inner left
        cuts.append(('rect', 183.9, a, 186.1, b))  # inner right
    return outline, cuts


def top_frame():
    outline = plate_notched_square(200.0, BT, depth=2.1)
    cuts = [('rect', 16.0, 16.0, 184.0, 184.0)]  # inner opening 168x168
    return outline, cuts


def grate_plate():
    pts = []
    pts += [(0.0, 0.0), (69.0, 0.0), (69.0, -10.0), (99.0, -10.0), (99.0, 0.0), (168.0, 0.0)]
    pts += [(168.0, 69.0), (178.0, 69.0), (178.0, 99.0), (168.0, 99.0), (168.0, 168.0)]
    pts += [(99.0, 168.0), (99.0, 178.0), (69.0, 178.0), (69.0, 168.0), (0.0, 168.0)]
    pts += [(0.0, 99.0), (-10.0, 99.0), (-10.0, 69.0), (0.0, 69.0)]
    cuts = []
    for y1 in (20.0, 45.0, 70.0, 95.0, 120.0):
        cuts.append(('rect', 24.0, y1, 144.0, y1 + 8.0))
    return pts, cuts


def pot_support(top_notch):
    # flat bottom at v=2 (Z 185), top at v=17 (Z 200); no bottom tabs
    if top_notch:
        pts = [(0.0, 2.0), (200.0, 2.0),
               (200.0, 17.0), (101.1, 17.0), (101.1, 9.5), (98.9, 9.5), (98.9, 17.0),
               (0.0, 17.0)]
    else:
        pts = [(0.0, 2.0), (98.9, 2.0), (98.9, 9.5), (101.1, 9.5), (101.1, 2.0),
               (200.0, 2.0), (200.0, 17.0), (0.0, 17.0)]
    return pts, []


def lock_clip():
    pts = [(0.0, 0.0), (9.8, 0.0), (9.8, 10.0), (30.2, 10.0), (30.2, 0.0),
           (40.0, 0.0), (40.0, 15.0), (0.0, 15.0)]
    return pts, []


# ---------- build ----------

RX90 = App.Rotation(App.Vector(1, 0, 0), 90)
RZ90 = App.Rotation(App.Vector(0, 0, 1), 90)
RZM90 = App.Rotation(App.Vector(0, 0, 1), -90)
ROT_FRONT = RX90
ROT_LEFT = RZ90 * RX90
ROT_RIGHT = RZM90 * RX90
ROT_ID = App.Rotation()


def make_plate(doc, name, outline, cuts, base, rot):
    body = doc.addObject("PartDesign::Body", name)
    sk = body.newObject("Sketcher::SketchObject", "Sketch_" + name)
    pl = [f for f in body.Origin.OriginFeatures if getattr(f, "Role", "") == "XY_Plane"][0]
    try:
        sk.AttachmentSupport = [(pl, "")]
    except Exception:
        sk.Support = (pl, [""])
    sk.MapMode = "FlatFace"
    add_polyline(sk, outline)
    for c in cuts:
        if c[0] == 'rect':
            add_rect(sk, c[1], c[2], c[3], c[4])
        elif c[0] == 'circle':
            add_circle(sk, c[1], c[2], c[3])
    doc.recompute()
    if not sk.Shape.isValid() or len(sk.Shape.Wires) == 0:
        raise RuntimeError(f"{name}: sketch invalid, wires={len(sk.Shape.Wires) if sk.Shape else 0}")
    pad = body.newObject("PartDesign::Pad", "Pad_" + name)
    pad.Profile = sk
    pad.setExpression("Length", "Params.thickness")
    pad.Length = T
    sk.Visibility = False
    body.Placement = App.Placement(App.Vector(*base), rot)
    doc.recompute()
    sh = body.Shape
    if not sh.isValid() or len(sh.Solids) != 1:
        raise RuntimeError(f"{name}: bad solid valid={sh.isValid()} solids={len(sh.Solids)}")
    bb = sh.BoundBox
    print(f"{name}: vol={sh.Volume:.1f} bbox={bb.XLength:.2f}x{bb.YLength:.2f}x{bb.ZLength:.2f} "
          f"at X[{bb.XMin:.1f},{bb.XMax:.1f}] Y[{bb.YMin:.1f},{bb.YMax:.1f}] Z[{bb.ZMin:.1f},{bb.ZMax:.1f}]")
    return body, sk


def main():
    doc = App.newDocument("WoodStove")
    sheet = doc.addObject("Spreadsheet::Sheet", "Params")
    rows = [("thickness", T, "thickness"), ("slot_width", SLOT, "slot_width"),
            ("slot_clearance", 0.2, "slot_clearance"), ("outer_size", OUTER, "outer_size"),
            ("wall_height", WALL_H, "wall_height"), ("double_wall_gap", GAP, "double_wall_gap"),
            ("inner_clear", INNER_CLEAR, "inner_clear"), ("grate_z", 40.0, "grate_z"),
            ("secondary_hole_dia", 6.0, "secondary_hole_dia"),
            ("primary_slot_area", 2880.0, "primary_slot_area"),
            ("secondary_hole_area", 678.6, "secondary_hole_area")]
    for i, (nm, val, alias) in enumerate(rows, start=1):
        sheet.set(f"A{i}", nm)
        sheet.set(f"B{i}", f"{val:.4f} mm" if alias not in ("primary_slot_area", "secondary_hole_area") else f"{val:.1f} mm2")
        sheet.setAlias(f"B{i}", alias)
    doc.recompute()

    # rotation sanity: local X/Y/Z -> global ?
    for nm, r in [("front", ROT_FRONT), ("left", ROT_LEFT), ("right", ROT_RIGHT)]:
        print(f"rot {nm}: X->{r.multVec(App.Vector(1,0,0))} Y->{r.multVec(App.Vector(0,1,0))} Z->{r.multVec(App.Vector(0,0,1))}")

    plates = []  # (body, sketch, dxf_name)
    # bottom / top / grate (horizontal, identity rotation)
    o, c = bottom_plate(); b, s = make_plate(doc, "Bottom", o, c, (-100, -100, 0), ROT_ID); plates.append((b, s, "wood_stove_bottom"))
    o, c = top_frame(); b, s = make_plate(doc, "TopFrame", o, c, (-100, -100, 183), ROT_ID); plates.append((b, s, "wood_stove_top_frame"))
    o, c = grate_plate(); b, s = make_plate(doc, "Grate", o, c, (-84, -84, 39), ROT_ID); plates.append((b, s, "wood_stove_grate"))
    # outer walls
    o, c = outer_wall_plate(TAB_A); b, s = make_plate(doc, "OuterFront", o, c, (-100, -98, 0), ROT_FRONT); plates.append((b, s, "wood_stove_outer_front"))
    o, c = outer_wall_plate(TAB_A); b, s = make_plate(doc, "OuterBack", o, c, (-100, 100, 0), ROT_FRONT); plates.append((b, s, "wood_stove_outer_back"))
    o, c = outer_wall_plate(TAB_B); b, s = make_plate(doc, "OuterLeft", o, c, (-100, -100, 0), ROT_LEFT); plates.append((b, s, "wood_stove_outer_left"))
    o, c = outer_wall_plate(TAB_B); b, s = make_plate(doc, "OuterRight", o, c, (100, 100, 0), ROT_RIGHT); plates.append((b, s, "wood_stove_outer_right"))
    # inner walls
    o, c = inner_wall_plate(TAB_A); b, s = make_plate(doc, "InnerFront", o, c, (-84, -84, 0), ROT_FRONT); plates.append((b, s, "wood_stove_inner_front"))
    o, c = inner_wall_plate(TAB_A); b, s = make_plate(doc, "InnerBack", o, c, (-84, 86, 0), ROT_FRONT); plates.append((b, s, "wood_stove_inner_back"))
    o, c = inner_wall_plate(TAB_B); b, s = make_plate(doc, "InnerLeft", o, c, (-86, -84, 0), ROT_LEFT); plates.append((b, s, "wood_stove_inner_left"))
    o, c = inner_wall_plate(TAB_B); b, s = make_plate(doc, "InnerRight", o, c, (86, 84, 0), ROT_RIGHT); plates.append((b, s, "wood_stove_inner_right"))
    # pot supports
    o, c = pot_support(True); b, s = make_plate(doc, "PotSupportA", o, c, (-100, 1, 183), ROT_FRONT); plates.append((b, s, "wood_stove_pot_support_A"))
    o, c = pot_support(False); b, s = make_plate(doc, "PotSupportB", o, c, (-1, -100, 183), ROT_LEFT); plates.append((b, s, "wood_stove_pot_support_B"))
    # lock clips (4 identical)
    o, c = lock_clip(); b, s = make_plate(doc, "LockClipFront", o, c, (-85, -98, 185), ROT_FRONT); plates.append((b, s, "wood_stove_lock_clip"))
    o, c = lock_clip(); b, s = make_plate(doc, "LockClipBack", o, c, (-85, 100, 185), ROT_FRONT); plates.append((b, s, "wood_stove_lock_clip_back"))
    o, c = lock_clip(); b, s = make_plate(doc, "LockClipLeft", o, c, (-100, -85, 185), ROT_LEFT); plates.append((b, s, "wood_stove_lock_clip_left"))
    o, c = lock_clip(); b, s = make_plate(doc, "LockClipRight", o, c, (100, -45, 185), ROT_RIGHT); plates.append((b, s, "wood_stove_lock_clip_right"))

    # assembled bbox / volume / weight
    xmin = min(b.Shape.BoundBox.XMin for b, _, _ in plates)
    xmax = max(b.Shape.BoundBox.XMax for b, _, _ in plates)
    ymin = min(b.Shape.BoundBox.YMin for b, _, _ in plates)
    ymax = max(b.Shape.BoundBox.YMax for b, _, _ in plates)
    zmin = min(b.Shape.BoundBox.ZMin for b, _, _ in plates)
    zmax = max(b.Shape.BoundBox.ZMax for b, _, _ in plates)
    total_vol = sum(b.Shape.Volume for b, _, _ in plates)
    print(f"=== ASSEMBLED ===\nplates={len(plates)} bbox X {xmin:.2f}..{xmax:.2f} ({xmax-xmin:.2f}) "
          f"Y {ymin:.2f}..{ymax:.2f} ({ymax-ymin:.2f}) Z {zmin:.2f}..{zmax:.2f} ({zmax-zmin:.2f})")
    print(f"total volume={total_vol:.1f} mm3 = {total_vol/1000:.1f} cm3  weight 304SS={total_vol/1000*DENSITY:.0f} g "
          f"sheet area={total_vol/T:.0f} mm2")
    assert xmax - xmin <= 200.001 and ymax - ymin <= 200.001 and zmax - zmin <= 200.001, "assembled bbox exceeds 200 mm"
    assert all(b.Shape.isValid() for b, _, _ in plates)

    # DXF: one per plate, from its sketch (local 1:1 coordinates)
    import importDXF
    for b, s, nm in plates:
        p = os.path.join(OUT_DIR, nm + ".dxf")
        importDXF.export([s], p)
        print(f"saved DXF {p} {os.path.getsize(p)} bytes sketch bbox {s.Shape.BoundBox.XLength:.2f}x{s.Shape.BoundBox.YLength:.2f}")

    doc.saveAs(FCSTD)
    import Import
    Import.export([b for b, _, _ in plates], STEP)
    print(f"saved FCStd {FCSTD}\nsaved STEP {STEP}")
    print("=== DONE ===")


if __name__ == "__main__" or True:
    main()
