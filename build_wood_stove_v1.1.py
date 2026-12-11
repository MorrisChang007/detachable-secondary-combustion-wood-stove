#!/usr/bin/env python3
"""
Square flat-pack TLUD wood stove v1.1, FreeCAD 26.3, Method 2.
Working dir: D:\\AI\\Muse\\FreeCad\\Test01  (mirror ~/workspace/freecad_demo/Test01)
Run: freecadcmd build_wood_stove.py

v1.1 CORRECTIONS (v1.0 flaws, verified by measurement, common vol = 0.0):
1. BOTTOM PLATE v1.0: outer walls only sat in 2.1 mm deep EDGE notches,
   tab Z 0-2. Too shallow, could pop out outward.
   v1.1: bottom plate 200x200, plain square outline, CLOSED interior slots
   (20 x 2.2 mm) for BOTH outer and inner wall legs. Outer walls inset.
2. LOCK CLIPS v1.0: LockClipFront Z 185-200, OuterFront top tab ended Z 185,
   TopFrame Z 183-185, common vol with everything 0.0. Clip floated on a
   plane, locked nothing. Comment claiming a tab to Z 193 was WRONG.
   v1.1: lock clips REMOVED entirely. Locking is now:
   (a) bottom closed slots, (b) TopFrame keyholes (outer walls, see below),
   (c) pot supports crossing all 8 walls.

FINAL SPEC (authorised, do not change without user):
- Top pot opening 200x200 mm (outer), no front door, camping cooking,
  no chimney, outdoor only. Double-wall TLUD, SQUARE flat plates.
- FULLY NO WELD, no bend, flat laser only, 304 SS 2 mm.
- Total assembled size <=200 mm in every axis.
- Slot clearance 0.2 mm => slot width 2.2 mm. Laser bed 500x500 mm.

v1.1 DIMENSIONS (arithmetic, recomputed):
- Bottom plate 200x200x2, Z 0-2.
- Outer walls: outer faces +/-95, thickness 2, inner faces +/-93.
  Front/back width 190, left/right width 186.
  Main bottom Z 12, legs to Z 0 (12 mm legs, 3/wall, 20 wide).
  Main top Z 183, top tabs to Z 195.
- Gap 12 mm: inner wall outer faces +/-81 (= 93 - 12), thickness 2,
  inner faces +/-79, inner clear = 79 - (-79) = 158 mm.
  (NOT 162: 190 - 2*2 - 2*12 - 2*2 = 158. Check: 95-2-12-2 = 79.)
- Inner walls: front/back width 162, left/right width 158.
  Main bottom Z 20, legs to Z 0 (20 mm legs). Main top Z 183.
- Grate Z 39-41, 158x158 + 4x 10 mm ears, slots 5x 110x8 mm.
- Primary air: outer walls, 6 slots/wall, 20x6 mm, Z 16-22
  (moved up because main bottom is now Z 12). Total 24 x 120 = 2880 mm2.
- Secondary air: inner walls, 6x D6/wall at Z 165, spacing 25 mm.
  Total 24 x 28.27 = 678.6 mm2.
- TopFrame: ring 200x200 outer, 158x158 inner opening, Z 183-185.
  Ring width (200-158)/2 = 21 mm.
- Pot supports: 2 crossing plates, 200 long, Z 185-200 (15 above rim),
  half-lap centre slot 2.2 wide x 7.5 deep, plus 4 cross-slots/plate
  (2.2 wide x 10 deep) at wall crossings X/Y = -95, -81, +81, +95.

TOP TABS per wall (3 per wall):
- centre tab: plain rectangular, 20 wide, to Z 195 -> pot support lock.
- side tabs: outer walls = T-tabs (neck 20 wide, head 30 wide x 5 tall,
  Z 190-195, neck Z 183-190) -> TopFrame keyhole lock.
  Inner walls = plain tabs (20 wide, to Z 195) -> TopFrame plain notch
  (locating only, see below).

TOPFRAME KEYHOLE (outer walls only, locking):
- Wide part 32 long (along wall) x 6 wide (across wall),
  narrow part 22 long x 2.2 wide, stepped polygon, total length 37.
- Head 30 > narrow 22, head 30 < wide 32, neck 20 < narrow 22.
- Slide: wide centre to narrow centre = 11 mm along wall
  (task said 5 mm; 5 mm cannot centre a 20 mm neck in a 22 mm slot
  whose centre is 11 mm from the wide centre - corrected to 11 mm).
- HONEST LIMITATION (documented deviation): a rigid TopFrame ring
  cannot slide 11 mm in X AND 11 mm in Y at the same time.
  Front/back keyholes lock on an X slide; left/right keyholes have
  identical numbers but are LOCATING only in v1.1 - left/right walls
  are locked by pot supports + bottom closed slots + finger joints.
  Do not claim left/right TopFrame keyholes lock in v1.1.

POT SUPPORT LOCK: centre tab of every wall (20 wide, to Z 195)
  fits into a 2.2 wide x 10 deep cross-slot in the pot support
  (Z 185-195). 8 crossings total. Verified by projection, not by
  common volume (clearance fit => common vol 0 is CORRECT).

ASSEMBLY ORDER v1.1:
 bottom plate -> outer+inner walls (legs through closed slots,
 finger joints at corners) -> grate (ears into inner wall slots)
 -> TopFrame (T-heads through keyhole wide parts, slide in X to
 lock front/back) -> pot supports (cross-slots over centre tabs,
 half-lap at centre) -> done. Lift pot supports, slide TopFrame
 back, lift walls to disassemble. No tools, no weld.

Sketches: NO dimensional constraints (FreeCAD 26.3 lesson - obvious
dimensions are flagged redundant and break a Pad with a NULL shape).
Geometry is placed at exact coordinates; verification is by geometry /
volume / DXF read-back.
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
GAP = 12.0
INNER_CLEAR = 158.0
DENSITY = 7.93  # 304 SS, g/cm3
# keyhole numbers (mm)
HEAD_W = 30.0
NECK_W = 20.0
WIDE_L = 32.0
NARROW_L = 22.0
SLIDE = 11.0  # wide centre -> narrow centre


def _add_line(sk, p1, p2):
    return sk.addGeometry(Part.LineSegment(App.Vector(p1[0], p1[1], 0),
                                           App.Vector(p2[0], p2[1], 0)), False)


def add_polyline(sk, pts):
    clean = []
    for p in pts:
        if not clean or (abs(p[0] - clean[-1][0]) > 1e-9 or abs(p[1] - clean[-1][1]) > 1e-9):
            clean.append(p)
    if len(clean) > 1 and abs(clean[-1][0] - clean[0][0]) < 1e-9 and abs(clean[-1][1] - clean[0][1]) < 1e-9:
        clean.pop()
    n = len(clean)
    for i in range(n):
        _add_line(sk, clean[i], clean[(i + 1) % n])


def add_rect(sk, x1, y1, x2, y2):
    add_polyline(sk, [(x1, y1), (x2, y1), (x2, y2), (x1, y2)])


def add_circle(sk, cx, cy, dia):
    sk.addGeometry(Part.Circle(App.Vector(cx, cy, 0), App.Vector(0, 0, 1), dia / 2.0), False)


# ---------- wall outline ----------
# top_tabs: list of (a, b, kind) kind='plain' or 'T', all to v=195, main top 183
# bottom_legs: list of (a, b) protruding to v=0, main bottom = bottom_main
# side_tabs: list of (v1, v2) protruding to u=0 / u=W
def wall_outline(W, side_tabs, bottom_legs, top_tabs, bottom_main, top_main=183.0):
    pts = []
    pts.append((2.0, bottom_main))
    for a, b in bottom_legs:
        pts += [(a, bottom_main), (a, 0.0), (b, 0.0), (b, bottom_main)]
    pts.append((W - 2.0, bottom_main))
    for a, b in side_tabs:
        pts += [(W - 2.0, a), (W, a), (W, b), (W - 2.0, b)]
    pts.append((W - 2.0, top_main))
    for a, b, kind in reversed(top_tabs):
        if kind == 'plain':
            pts += [(b, top_main), (b, 195.0), (a, 195.0), (a, top_main)]
        else:  # T: neck a..b, head a-5..b+5, head v 190-195, neck v 183-190
            pts += [(b, top_main), (b, 190.0), (b + 5.0, 190.0), (b + 5.0, 195.0),
                    (a - 5.0, 195.0), (a - 5.0, 190.0), (a, 190.0), (a, top_main)]
    pts.append((2.0, top_main))
    for a, b in reversed(side_tabs):
        pts += [(2.0, b), (0.0, b), (0.0, a), (2.0, a)]
    return pts


TAB_A_OUT = [(12.0, 42.0), (72.0, 102.0), (132.0, 162.0)]
TAB_B_OUT = [(42.0, 72.0), (102.0, 132.0), (162.0, 182.0)]
TAB_A_IN = [(20.0, 50.0), (80.0, 110.0), (140.0, 170.0)]
TAB_B_IN = [(50.0, 80.0), (110.0, 140.0), (170.0, 182.0)]
PRIMARY_X = [(x, x + 20.0) for x in (15.0, 45.0, 75.0, 105.0, 135.0, 165.0)]


def outer_wall_plate(W, side_tabs):
    # top tabs: side T, centre plain. Positions depend on W.
    if W == 190.0:
        legs = [(25.0, 45.0), (85.0, 105.0), (145.0, 165.0)]
        top = [(15.0, 35.0, 'T'), (85.0, 105.0, 'plain'), (155.0, 175.0, 'T')]
    else:  # 186
        legs = [(23.0, 43.0), (83.0, 103.0), (143.0, 163.0)]
        top = [(13.0, 33.0, 'T'), (83.0, 103.0, 'plain'), (153.0, 173.0, 'T')]
    outline = wall_outline(W, side_tabs, legs, top, 12.0)
    cuts = [('rect', x1, 16.0, x2, 22.0) for (x1, x2) in PRIMARY_X]
    return outline, cuts


def inner_wall_plate(W, side_tabs):
    if W == 162.0:
        legs = [(11.0, 31.0), (71.0, 91.0), (131.0, 151.0)]
        top = [(13.0, 33.0, 'plain'), (71.0, 91.0, 'plain'), (129.0, 149.0, 'plain')]
    else:  # 158
        legs = [(9.0, 29.0), (69.0, 89.0), (129.0, 149.0)]
        top = [(12.0, 32.0, 'plain'), (69.0, 89.0, 'plain'), (126.0, 146.0, 'plain')]
    outline = wall_outline(W, side_tabs, legs, top, 20.0)
    cuts = []
    for cx in (21.0, 46.0, 71.0, 96.0, 121.0, 146.0):
        cuts.append(('circle', cx, 165.0, 6.0))
    gc = W / 2.0
    cuts.append(('rect', gc - 15.0, 38.9, gc + 15.0, 41.1))  # grate slot, 30 wide, centred on wall
    return outline, cuts


def bottom_plate():
    # plain 200x200 square, 24 CLOSED slots, 20 x 2.2 mm
    # bottom-local coords: x/y = global + 100
    cuts = []
    # outer walls: centre planes global +/-94 -> local 6 / 194
    for (x1, x2) in [(30.0, 50.0), (90.0, 110.0), (150.0, 170.0)]:
        cuts.append(('rect', x1, 4.9, x2, 7.1))      # outer front
        cuts.append(('rect', x1, 192.9, x2, 195.1))  # outer back
        cuts.append(('rect', 4.9, x1, 7.1, x2))      # outer left
        cuts.append(('rect', 192.9, x1, 195.1, x2))  # outer right
    # inner walls: centre planes global +/-80 -> local 20 / 180
    for (x1, x2) in [(30.0, 50.0), (90.0, 110.0), (150.0, 170.0)]:
        cuts.append(('rect', x1, 18.9, x2, 21.1))     # inner front
        cuts.append(('rect', x1, 178.9, x2, 181.1))   # inner back
        cuts.append(('rect', 18.9, x1, 21.1, x2))     # inner left
        cuts.append(('rect', 178.9, x1, 181.1, x2))   # inner right
    outline = [(0.0, 0.0), (200.0, 0.0), (200.0, 200.0), (0.0, 200.0)]
    return outline, cuts


def keyhole_poly(cx, cy, along='x'):
    """Stepped keyhole cut in TopFrame, centred at (cx,cy) in local coords.
    Wide part 32 long x 6 wide, narrow part 22 long x 2.2 wide,
    narrow centre offset +11 along the wall from wide centre.
    Returns polygon points (closed loop)."""
    # local frame: u = along wall, v = across wall, origin at wide centre
    # wide: u -16..+16, v -3..+3 ; narrow: u 0..+22, v -1.1..+1.1
    # union polygon (u,v): (-16,-3),(16,-3),(16,-1.1),(22,-1.1),(22,1.1),
    #                      (16,1.1),(16,3),(-16,3)
    uv = [(-16.0, -3.0), (16.0, -3.0), (16.0, -1.1), (22.0, -1.1),
          (22.0, 1.1), (16.0, 1.1), (16.0, 3.0), (-16.0, 3.0)]
    pts = []
    for u, v in uv:
        if along == 'x':
            pts.append((cx + u, cy + v))
        else:
            pts.append((cx + v, cy + u))
    return pts


def top_frame():
    # outer square 200x200, inner opening 158x158 with notches for inner
    # wall plain tabs (22 long x 2.1 deep from inner edge, at tab centres)
    # inner opening local: 21..179. Notches on each side at local
    # centres 42 and 158 (global -58 and +58).
    # Build inner opening as a cut polygon (notched square).
    inner = []
    # start at (21,21), go along bottom edge (v=21) left->right, notches up (into ring, v down to 18.9)
    inner.append((21.0, 21.0))
    for a, b in [(31.0, 53.0), (89.0, 111.0), (147.0, 169.0)]:
        inner += [(a, 21.0), (a, 18.9), (b, 18.9), (b, 21.0)]
    inner.append((179.0, 21.0))
    # right edge (u=179) bottom->top, notches right (u to 181.1)
    for a, b in [(31.0, 53.0), (89.0, 111.0), (147.0, 169.0)]:
        inner += [(179.0, a), (181.1, a), (181.1, b), (179.0, b)]
    inner.append((179.0, 179.0))
    # top edge (v=179) right->left, notches up (v to 181.1)
    for a, b in reversed([(31.0, 53.0), (89.0, 111.0), (147.0, 169.0)]):
        inner += [(b, 179.0), (b, 181.1), (a, 181.1), (a, 179.0)]
    inner.append((21.0, 179.0))
    # left edge (u=21) top->bottom, notches left (u to 18.9)
    for a, b in reversed([(31.0, 53.0), (89.0, 111.0), (147.0, 169.0)]):
        inner += [(21.0, b), (18.9, b), (18.9, a), (21.0, a)]
    outline = [(0.0, 0.0), (200.0, 0.0), (200.0, 200.0), (0.0, 200.0)]
    # keyhole cuts for OUTER walls only: side tabs at global along-wall
    # centres -70 and +70, wall planes: front local cy=6, back cy=194,
    # left local cx=6, right local cx=194. Wide centre = tab centre.
    cuts = []
    # keyholes are added as poly cuts by the caller via add_polyline;
    # encode them as ('poly', pts)
    for xc in (30.0, 170.0):  # global -70, +70 -> local 30, 170
        cuts.append(('poly', keyhole_poly(xc, 6.0, 'x')))    # front
        cuts.append(('poly', keyhole_poly(xc, 194.0, 'x')))  # back
    # centre tabs (plain, 20 wide) of outer walls: plain slots 22 x 2.2
    cuts.append(('rect', 89.0, 4.9, 111.0, 7.1))    # outer front centre
    cuts.append(('rect', 89.0, 192.9, 111.0, 195.1))  # outer back centre
    cuts.append(('rect', 4.9, 89.0, 7.1, 111.0))    # outer left centre
    cuts.append(('rect', 192.9, 89.0, 195.1, 111.0))  # outer right centre
    for yc in (30.0, 170.0):
        cuts.append(('poly', keyhole_poly(6.0, yc, 'y')))    # left
        cuts.append(('poly', keyhole_poly(194.0, yc, 'y')))  # right
    return outline, inner, cuts


def grate_plate():
    pts = []
    pts += [(0.0, 0.0), (64.0, 0.0), (64.0, -10.0), (94.0, -10.0), (94.0, 0.0), (158.0, 0.0)]
    pts += [(158.0, 64.0), (168.0, 64.0), (168.0, 94.0), (158.0, 94.0), (158.0, 158.0)]
    pts += [(94.0, 158.0), (94.0, 168.0), (64.0, 168.0), (64.0, 158.0), (0.0, 158.0)]
    pts += [(0.0, 94.0), (-10.0, 94.0), (-10.0, 64.0), (0.0, 64.0)]
    cuts = []
    for y1 in (20.0, 45.0, 70.0, 95.0, 120.0):
        cuts.append(('rect', 24.0, y1, 134.0, y1 + 8.0))
    return pts, cuts


def pot_support(top_notch):
    # local X 0..200 (global -100..+100), local Y 2..17 (global Z 185..200)
    # Cross-slots MUST be notches in the bottom outline, not closed cuts:
    # a closed rect sharing the bottom edge is ignored by the Pad.
    # Slots: 2.2 wide x 10 deep, at wall planes global -94,-80,+80,+94
    # -> local centres 6, 20, 180, 194.
    # Bottom edge walk, left->right, with up-steps at each slot.
    pts = [(0.0, 2.0)]
    for xc in (6.0, 20.0, 180.0, 194.0):
        pts += [(xc - 1.1, 2.0), (xc - 1.1, 12.0), (xc + 1.1, 12.0), (xc + 1.1, 2.0)]
    if top_notch:
        pts += [(200.0, 2.0), (200.0, 17.0), (101.1, 17.0), (101.1, 9.5),
                (98.9, 9.5), (98.9, 17.0), (0.0, 17.0)]
    else:
        # bottom half-lap notch at centre is already in the bottom walk?
        # No: centre notch goes UP from bottom edge, between slots at 20 and 180.
        # Rebuild bottom walk with centre notch inserted.
        pts = [(0.0, 2.0)]
        for xc in (6.0, 20.0):
            pts += [(xc - 1.1, 2.0), (xc - 1.1, 12.0), (xc + 1.1, 12.0), (xc + 1.1, 2.0)]
        pts += [(98.9, 2.0), (98.9, 9.5), (101.1, 9.5), (101.1, 2.0)]
        for xc in (180.0, 194.0):
            pts += [(xc - 1.1, 2.0), (xc - 1.1, 12.0), (xc + 1.1, 12.0), (xc + 1.1, 2.0)]
        pts += [(200.0, 2.0), (200.0, 17.0), (0.0, 17.0)]
    return pts, []


# ---------- build ----------
RX90 = App.Rotation(App.Vector(1, 0, 0), 90)
RZ90 = App.Rotation(App.Vector(0, 0, 1), 90)
RZM90 = App.Rotation(App.Vector(0, 0, 1), -90)
ROT_FRONT = RX90
ROT_LEFT = RZ90 * RX90
ROT_RIGHT = RZM90 * RX90
ROT_ID = App.Rotation()


def make_plate(doc, name, outline, cuts, base, rot, extra_cuts=None):
    body = doc.addObject("PartDesign::Body", name)
    sk = body.newObject("Sketcher::SketchObject", "Sketch_" + name)
    pl = [f for f in body.Origin.OriginFeatures if getattr(f, "Role", "") == "XY_Plane"][0]
    try:
        sk.AttachmentSupport = [(pl, "")]
    except Exception:
        sk.Support = (pl, [""])
    sk.MapMode = "FlatFace"
    add_polyline(sk, outline)
    all_cuts = list(cuts or [])
    if extra_cuts:
        all_cuts += extra_cuts
    for c in all_cuts:
        if c[0] == 'rect':
            add_rect(sk, c[1], c[2], c[3], c[4])
        elif c[0] == 'circle':
            add_circle(sk, c[1], c[2], c[3])
        elif c[0] == 'poly':
            add_polyline(sk, c[1])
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
            ("slot_clearance", 0.2, "slot_clearance"), ("outer_size", 200.0, "outer_size"),
            ("outer_wall_footprint", 190.0, "outer_wall_footprint"),
            ("wall_height", 185.0, "wall_height"), ("double_wall_gap", GAP, "double_wall_gap"),
            ("inner_clear", INNER_CLEAR, "inner_clear"), ("grate_z", 40.0, "grate_z"),
            ("secondary_hole_dia", 6.0, "secondary_hole_dia"),
            ("primary_slot_area", 2880.0, "primary_slot_area"),
            ("secondary_hole_area", 678.6, "secondary_hole_area"),
            ("keyhole_head", HEAD_W, "keyhole_head"), ("keyhole_neck", NECK_W, "keyhole_neck"),
            ("keyhole_wide", WIDE_L, "keyhole_wide"), ("keyhole_narrow", NARROW_L, "keyhole_narrow"),
            ("keyhole_slide", SLIDE, "keyhole_slide")]
    for i, (nm, val, alias) in enumerate(rows, start=1):
        sheet.set(f"A{i}", nm)
        sheet.set(f"B{i}", f"{val:.4f} mm" if alias not in ("primary_slot_area", "secondary_hole_area") else f"{val:.1f} mm2")
        sheet.setAlias(f"B{i}", alias)
    doc.recompute()

    plates = []
    # bottom / top / grate (horizontal)
    o, c = bottom_plate(); b, s = make_plate(doc, "Bottom", o, c, (-100, -100, 0), ROT_ID); plates.append((b, s, "wood_stove_bottom"))
    # top frame: outline + inner notched opening (as extra cut) + keyholes
    o, inner, kc = top_frame()
    b, s = make_plate(doc, "TopFrame", o, [], (-100, -100, 183), ROT_ID, extra_cuts=[('poly', inner)] + kc)
    plates.append((b, s, "wood_stove_top_frame"))
    o, c = grate_plate(); b, s = make_plate(doc, "Grate", o, c, (-79, -79, 39), ROT_ID); plates.append((b, s, "wood_stove_grate"))
    # outer walls: front/back base Y -93/+95, left/right as computed in header
    o, c = outer_wall_plate(190.0, TAB_A_OUT); b, s = make_plate(doc, "OuterFront", o, c, (-95, -93, 0), ROT_FRONT); plates.append((b, s, "wood_stove_outer_front"))
    o, c = outer_wall_plate(190.0, TAB_A_OUT); b, s = make_plate(doc, "OuterBack", o, c, (-95, 95, 0), ROT_FRONT); plates.append((b, s, "wood_stove_outer_back"))
    o, c = outer_wall_plate(186.0, TAB_B_OUT); b, s = make_plate(doc, "OuterLeft", o, c, (-95, -93, 0), ROT_LEFT); plates.append((b, s, "wood_stove_outer_left"))
    o, c = outer_wall_plate(186.0, TAB_B_OUT); b, s = make_plate(doc, "OuterRight", o, c, (95, 93, 0), ROT_RIGHT); plates.append((b, s, "wood_stove_outer_right"))
    # inner walls
    o, c = inner_wall_plate(162.0, TAB_A_IN); b, s = make_plate(doc, "InnerFront", o, c, (-81, -79, 0), ROT_FRONT); plates.append((b, s, "wood_stove_inner_front"))
    o, c = inner_wall_plate(162.0, TAB_A_IN); b, s = make_plate(doc, "InnerBack", o, c, (-81, 81, 0), ROT_FRONT); plates.append((b, s, "wood_stove_inner_back"))
    o, c = inner_wall_plate(158.0, TAB_B_IN); b, s = make_plate(doc, "InnerLeft", o, c, (-81, -79, 0), ROT_LEFT); plates.append((b, s, "wood_stove_inner_left"))
    o, c = inner_wall_plate(158.0, TAB_B_IN); b, s = make_plate(doc, "InnerRight", o, c, (81, 79, 0), ROT_RIGHT); plates.append((b, s, "wood_stove_inner_right"))
    # pot supports (stand vertically, +Z, Z 185-200)
    o, c = pot_support(True); b, s = make_plate(doc, "PotSupportA", o, c, (-100, 1, 183), ROT_FRONT); plates.append((b, s, "wood_stove_pot_support_A"))
    o, c = pot_support(False); b, s = make_plate(doc, "PotSupportB", o, c, (-1, -100, 183), ROT_LEFT); plates.append((b, s, "wood_stove_pot_support_B"))

    xmin = min(b.Shape.BoundBox.XMin for b, _, _ in plates)
    xmax = max(b.Shape.BoundBox.XMax for b, _, _ in plates)
    ymin = min(b.Shape.BoundBox.YMin for b, _, _ in plates)
    ymax = max(b.Shape.BoundBox.YMax for b, _, _ in plates)
    zmin = min(b.Shape.BoundBox.ZMin for b, _, _ in plates)
    zmax = max(b.Shape.BoundBox.ZMax for b, _, _ in plates)
    total_vol = sum(b.Shape.Volume for b, _, _ in plates)
    print(f"=== ASSEMBLED v1.1 ===\nplates={len(plates)} bbox X {xmin:.2f}..{xmax:.2f} ({xmax-xmin:.2f}) "
          f"Y {ymin:.2f}..{ymax:.2f} ({ymax-ymin:.2f}) Z {zmin:.2f}..{zmax:.2f} ({zmax-zmin:.2f})")
    print(f"total volume={total_vol:.1f} mm3 = {total_vol/1000:.1f} cm3  weight 304SS={total_vol/1000*DENSITY:.0f} g "
          f"sheet area={total_vol/T:.0f} mm2")
    print(f"KEYHOLE CHECK: head {HEAD_W} > narrow {NARROW_L} = {HEAD_W > NARROW_L}, "
          f"head {HEAD_W} < wide {WIDE_L} = {HEAD_W < WIDE_L}, "
          f"neck {NECK_W} < narrow {NARROW_L} = {NECK_W < NARROW_L}, slide {SLIDE} mm")
    assert xmax - xmin <= 200.001 and ymax - ymin <= 200.001 and zmax - zmin <= 200.001, "assembled bbox exceeds 200 mm"
    assert all(b.Shape.isValid() for b, _, _ in plates)
    assert len(plates) == 13, f"expected 13 plates, got {len(plates)}"
    assert not any('Lock' in b.Name for b, _, _ in plates), "lock clip still present"

    import importDXF
    for b, s, nm in plates:
        p = os.path.join(OUT_DIR, nm + ".dxf")
        importDXF.export([s], p)
        print(f"saved DXF {p} {os.path.getsize(p)} bytes sketch bbox {s.Shape.BoundBox.XLength:.2f}x{s.Shape.BoundBox.YLength:.2f}")

    doc.saveAs(FCSTD)
    import Import
    Import.export([b for b, _, _ in plates], STEP)
    print(f"saved FCStd {FCSTD}\nsaved STEP {STEP}")
    print("=== DONE v1.1 ===")


if __name__ == "__main__" or True:
    main()
