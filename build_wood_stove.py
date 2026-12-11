#!/usr/bin/env python3
"""
Square flat-pack TLUD wood stove v1.4, FreeCAD 26.3, Method 2.
Working dir: D:\\AI\\Muse\\FreeCad\\Test01  (mirror ~/workspace/freecad_demo/Test01)
Run: freecadcmd build_wood_stove.py

v1.4 HYBRID + WELL-GRID POT SUPPORTS (user decision 2026-12-10):
- HYBRID thickness: inner walls, grate, pot supports stay 2 mm;
  outer walls, bottom plate, TopFrame change to 1 mm. 304 SS,
  no weld, no bend, flat laser only.
  Slot clearance 0.2 mm => slot width = plate thickness + 0.2:
  1 mm plates -> 1.2 mm slots, 2 mm plates -> 2.2 mm slots.
  DO NOT mix them up: outer legs (1 mm) go in 1.2 mm bottom slots,
  inner legs (2 mm) go in 2.2 mm bottom slots.
- POT SUPPORTS: from 2 crossing plates (cross) to WELL-GRID:
  FOUR plates, 2 along X at Y=+/-40 and 2 along Y at X=+/-40,
  intersecting at 4 points (+/-40, +/-40), pot sits on the grid.
  Half-lap: X-plates slot DOWN from top (2.2 wide x 8 deep),
  Y-plates slot UP from bottom (2.2 wide x 8 deep), meeting at
  Z 192, all top edges flush at Z 200.
- Direct bearing (v1.3, kept): pot-support downward tabs land
  on wall top slot bottoms, Z 173.00 = slot bottom Z 173.00.
  Tab depth is now 11 mm (Z 173-184, TopFrame top is now Z 184),
  was 12 mm in v1.3 (Z 173-185).
- The groove between an inner and an outer tab (v1.3 answer, kept):
  it straddles TopFrame's ring bridge between the outer and inner
  notches; tabs lock wall top slots, the groove locks TopFrame.

v1.4 DIMENSIONS (arithmetic, recomputed):
- Bottom plate: 200x200x1, Z 0-1. 24 closed slots: outer 20x1.2,
  inner 20x2.2. Slot centre planes: outer +/-94.5, inner +/-81.
- Outer walls: 1 mm, outer faces +/-95, inner faces +/-94,
  centre plane +/-94.5. Front/back width 190, left/right 188.
  Main bottom Z 11, legs to Z 0 (11 mm legs, 3/wall, 20 wide,
  centres global -60, 0, +60). Main top Z 183.
  Primary air: 6 slots/wall, 20x6 mm, Z 15-21 (moved up 1 mm:
  main bottom is now Z 11, was Z 12). Total 2880 mm2.
- Gap 12 mm: inner wall outer faces +/-82 (= 94 - 12), 2 mm,
  inner faces +/-80, inner clear = 80 - (-80) = 160 mm.
  (95-1-12-2 = 80. v1.3 was 158.)
- Inner walls: 2 mm, front/back width 164, left/right width 160.
  Main bottom Z 20, legs to Z 0 (20 mm legs). Main top Z 183.
  Secondary air: 6x D6/wall at Z 165, total 678.6 mm2.
- TopFrame: 1 mm, Z 183-184. Ring 200x200 outer, 160x160 inner
  opening, ring width (200-160)/2 = 20 mm. 16 edge notches for
  the 16 pot-support tabs (see below).
- Pot supports: 2 mm, 4 plates, each 200 long, Z 184-200
  (16 tall above TopFrame top Z 184, total still 200).
  X-plates at Y=+/-40, Y-plates at X=+/-40.
- Grate: 2 mm, Z 39-41, 160x160 + 4x 10 mm ears,
  slots 5x 115x8 mm.

WALL TOP SLOTS (v1.4, 2 per wall, both engaged - no centre slot):
- Left/right walls: slots at global Y = -40 and +40.
- Front/back walls: slots at global X = -40 and +40.
- Slot width 2.2 mm (along wall), depth 10 mm (Z 173-183).
  The old v1.3 centre slot at 0 is REMOVED.

POT-SUPPORT DOWNWARD TABS (16 total, 4 per plate):
- X-plate (Y=+/-40): tabs at X = -94.5, -81, +81, +94.5.
- Y-plate (X=+/-40): tabs at Y = -94.5, -81, +81, +94.5.
- Tab length 9 mm along the plate (DEVIATION from task's 10 mm:
  outer/inner centres are 13.5 mm apart; 10 mm tabs leave a
  3.5 mm gap / TopFrame bridge, below the 4 mm target. 9 mm tabs
  leave a 4.5 mm gap and a 4.5 mm TopFrame bridge, so the ring
  stays 1 solid with >=4 mm bridge. Tab still straddles the
  1-2 mm wall with 3.5 mm each side.)
- Tab depth 11 mm, Z 173-184, tab bottom Z 173.00 = slot bottom.
- Tab thickness 2 mm (pot plate thickness).

TOPFRAME NOTCHES (16, all edge notches):
- Outer notches: from outer edge, depth 10 mm, width 2.2 mm,
  at plate positions +/-40 on each side.
- Inner notches: from inner edge, depth 5.5 mm, width 2.2 mm,
  at plate positions +/-40 on each side.
- Bridge between outer and inner notch on the same side:
  4.5 mm (outer notch ends 10 mm in, inner notch starts
  14.5 mm in from the outer edge; 20 - 10 - 5.5 = 4.5).
  TopFrame stays 1 solid. Flat ring volume check:
  (200*200 - 160*160)*1 = 14400 mm3; notches
  8*(2.2*10) + 8*(2.2*5.5) = 176 + 96.8 = 272.8 mm3;
  expected TopFrame volume = 14127.2 mm3.

FINGER JOINTS (side tabs, depth = adjacent wall thickness):
- Outer walls (1 mm): side tabs protrude 1 mm (main edge inset 1).
- Inner walls (2 mm): side tabs protrude 2 mm (main edge inset 2).
  Do not reuse v1.3's 2 mm inset for the 1 mm outer walls.

ASSEMBLY ORDER v1.4:
 bottom plate -> outer+inner walls (legs through closed slots,
 finger joints at corners) -> grate (ears into inner wall slots)
 -> TopFrame down onto wall tops (Z 183-184, flush rim)
 -> 4 pot-support plates in well-grid order: Y-plates first
 (bottom half-lap slots up), then X-plates down over them
 (top half-lap slots down), downward tabs through TopFrame
 notches into wall top slots, tab bottoms on slot bottoms Z 173.
 Lift pot supports, lift TopFrame, lift walls to disassemble.
 No tools, no weld.

Sketches: NO dimensional constraints (FreeCAD 26.3 lesson).
Geometry is placed at exact coordinates; verification is by
geometry / volume / DXF read-back.
"""
import math
import os

import FreeCAD as App
import Part

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
FCSTD = os.path.join(OUT_DIR, "wood_stove.FCStd")
STEP = os.path.join(OUT_DIR, "wood_stove.step")

T_OUT = 1.0
T_IN = 2.0
T_BOT = 1.0
T_TOP = 1.0
T_GRATE = 2.0
T_POT = 2.0
SLOT_OUT = 1.2   # 1.0 + 0.2
SLOT_IN = 2.2    # 2.0 + 0.2
GAP = 12.0
INNER_CLEAR = 160.0
DENSITY = 7.93  # 304 SS, g/cm3
TOP_SLOT_DEPTH = 10.0   # wall top slot depth, Z 173-183
POT_TAB_LEN = 9.0       # pot tab length along plate (see header)
POT_TAB_DEPTH = 11.0    # pot tab depth, Z 173-184
LAP_DEPTH = 8.0         # half-lap depth, meeting at Z 192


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
# inset = side-tab protrusion depth (= adjacent wall thickness)
# top_slots: list of (a, b) notch in top edge, depth TOP_SLOT_DEPTH
def wall_outline(W, side_tabs, bottom_legs, top_slots, bottom_main, inset, top_main=183.0):
    pts = []
    pts.append((inset, bottom_main))
    for a, b in bottom_legs:
        pts += [(a, bottom_main), (a, 0.0), (b, 0.0), (b, bottom_main)]
    pts.append((W - inset, bottom_main))
    for a, b in side_tabs:
        pts += [(W - inset, a), (W, a), (W, b), (W - inset, b)]
    pts.append((W - inset, top_main))
    for a, b in reversed(top_slots):
        pts += [(b, top_main), (b, top_main - TOP_SLOT_DEPTH),
                (a, top_main - TOP_SLOT_DEPTH), (a, top_main)]
    pts.append((inset, top_main))
    for a, b in reversed(side_tabs):
        pts += [(inset, b), (0.0, b), (0.0, a), (inset, a)]
    return pts


TAB_A_OUT = [(12.0, 42.0), (72.0, 102.0), (132.0, 162.0)]
TAB_B_OUT = [(42.0, 72.0), (102.0, 132.0), (162.0, 182.0)]
TAB_A_IN = [(20.0, 50.0), (80.0, 110.0), (140.0, 170.0)]
TAB_B_IN = [(50.0, 80.0), (110.0, 140.0), (170.0, 182.0)]
PRIMARY_X = [(x, x + 20.0) for x in (15.0, 45.0, 75.0, 105.0, 135.0, 165.0)]


def _slots22(centres):
    return [(c - 1.1, c + 1.1) for c in centres]


def outer_wall_plate(W, side_tabs):
    # top slots at global +/-40 along wall -> local centres:
    # W190: local 55, 135 ; W188: local 54, 134
    # bottom legs at global -60,0,+60 -> local:
    # W190: 35,95,155 ; W188: 34,94,154
    if W == 190.0:
        legs = [(25.0, 45.0), (85.0, 105.0), (145.0, 165.0)]
        slots = _slots22((55.0, 135.0))
    else:  # 188
        legs = [(24.0, 44.0), (84.0, 104.0), (144.0, 164.0)]
        slots = _slots22((54.0, 134.0))
    outline = wall_outline(W, side_tabs, legs, slots, 11.0, 1.0)
    cuts = [('rect', x1, 15.0, x2, 21.0) for (x1, x2) in PRIMARY_X]
    return outline, cuts


def inner_wall_plate(W, side_tabs):
    # W164: legs local 12,72,132 ; slots local 42,122
    # W160: legs local 10,70,130 ; slots local 40,120
    if W == 164.0:
        legs = [(12.0, 32.0), (72.0, 92.0), (132.0, 152.0)]
        slots = _slots22((42.0, 122.0))
    else:  # 160
        legs = [(10.0, 30.0), (70.0, 90.0), (130.0, 150.0)]
        slots = _slots22((40.0, 120.0))
    outline = wall_outline(W, side_tabs, legs, slots, 20.0, 2.0)
    cuts = []
    for cx in (21.0, 46.0, 71.0, 96.0, 121.0, 146.0):
        cuts.append(('circle', cx, 165.0, 6.0))
    gc = W / 2.0
    cuts.append(('rect', gc - 15.0, 38.9, gc + 15.0, 41.1))  # grate slot
    return outline, cuts


def bottom_plate():
    # plain 200x200 square, 1 mm, 24 CLOSED slots
    # local coords = global + 100
    # outer slots: centre planes global +/-94.5 -> local 5.5 / 194.5, width 1.2
    # inner slots: centre planes global +/-81 -> local 19 / 181, width 2.2
    cuts = []
    for (x1, x2) in [(30.0, 50.0), (90.0, 110.0), (150.0, 170.0)]:
        cuts.append(('rect', x1, 4.9, x2, 6.1))       # outer front, 1.2 wide
        cuts.append(('rect', x1, 193.9, x2, 195.1))   # outer back
        cuts.append(('rect', 4.9, x1, 6.1, x2))       # outer left
        cuts.append(('rect', 193.9, x1, 195.1, x2))   # outer right
    for (x1, x2) in [(30.0, 50.0), (90.0, 110.0), (150.0, 170.0)]:
        cuts.append(('rect', x1, 17.9, x2, 20.1))     # inner front, 2.2 wide
        cuts.append(('rect', x1, 179.9, x2, 182.1))   # inner back
        cuts.append(('rect', 17.9, x1, 20.1, x2))     # inner left
        cuts.append(('rect', 179.9, x1, 182.1, x2))   # inner right
    outline = [(0.0, 0.0), (200.0, 0.0), (200.0, 200.0), (0.0, 200.0)]
    return outline, cuts


def top_frame():
    # Ring 200x200 outer, 160x160 inner (local 20..180), Z 183-184, 1 mm.
    # 16 edge notches, width 2.2, at plate positions +/-40
    # (local 60 and 140, notch ranges 58.9..61.1 and 138.9..141.1).
    # Outer notches: depth 10 from outer edge.
    # Inner notches: depth 5.5 from inner edge.
    # Bridge = 20 - 10 - 5.5 = 4.5 mm.
    n0, n1 = 58.9, 61.1
    m0, m1 = 138.9, 141.1
    # outer outline, traversal: front (y=0) L->R, right (x=200) B->T,
    # back (y=200) R->L, left (x=0) T->B
    outline = []
    outline.append((0.0, 0.0))
    for a, b in ((n0, n1), (m0, m1)):
        outline += [(a, 0.0), (a, 10.0), (b, 10.0), (b, 0.0)]
    outline.append((200.0, 0.0))
    for a, b in ((n0, n1), (m0, m1)):
        outline += [(200.0, a), (190.0, a), (190.0, b), (200.0, b)]
    outline.append((200.0, 200.0))
    for a, b in ((m0, m1), (n0, n1)):
        outline += [(b, 200.0), (b, 190.0), (a, 190.0), (a, 200.0)]
    outline.append((0.0, 200.0))
    for a, b in ((m0, m1), (n0, n1)):
        outline += [(0.0, b), (10.0, b), (10.0, a), (0.0, a)]
    # inner opening, 20..180, traversal: front (y=20) L->R, right (x=180)
    # B->T, back (y=180) R->L, left (x=20) T->B. Notches go INTO the
    # ring (away from the opening): front to y=14.5, right to x=185.5,
    # back to y=185.5, left to x=14.5.
    inner = []
    inner.append((20.0, 20.0))
    for a, b in ((n0, n1), (m0, m1)):
        inner += [(a, 20.0), (a, 14.5), (b, 14.5), (b, 20.0)]
    inner.append((180.0, 20.0))
    for a, b in ((n0, n1), (m0, m1)):
        inner += [(180.0, a), (185.5, a), (185.5, b), (180.0, b)]
    inner.append((180.0, 180.0))
    for a, b in ((m0, m1), (n0, n1)):
        inner += [(b, 180.0), (b, 185.5), (a, 185.5), (a, 180.0)]
    inner.append((20.0, 180.0))
    for a, b in ((m0, m1), (n0, n1)):
        inner += [(20.0, b), (14.5, b), (14.5, a), (20.0, a)]
    return outline, inner, []


def grate_plate():
    pts = []
    pts += [(0.0, 0.0), (65.0, 0.0), (65.0, -10.0), (95.0, -10.0), (95.0, 0.0), (160.0, 0.0)]
    pts += [(160.0, 65.0), (170.0, 65.0), (170.0, 95.0), (160.0, 95.0), (160.0, 160.0)]
    pts += [(95.0, 160.0), (95.0, 170.0), (65.0, 170.0), (65.0, 160.0), (0.0, 160.0)]
    pts += [(0.0, 95.0), (-10.0, 95.0), (-10.0, 65.0), (0.0, 65.0)]
    cuts = []
    for y1 in (20.0, 45.0, 70.0, 95.0, 120.0):
        cuts.append(('rect', 23.0, y1, 138.0, y1 + 8.0))
    return pts, cuts


# ---------- pot supports (well-grid) ----------
# Sketch local: X 0..200 (global -100..+100 along plate),
# Y 0..27: 0 = tab bottom Z 173, 11 = main bottom Z 184, 19 = lap
# meeting Z 192, 27 = top Z 200. Base placement Z = 173.
# Downward tabs: centres local 5.5, 19, 181, 194.5
# (global -94.5, -81, +81, +94.5), length 9, depth to Y=0.
TAB_CENTRES = (5.5, 19.0, 181.0, 194.5)
LAP_CENTRES = (60.0, 140.0)


def _pot_bottom_walk(lap_up=False):
    """Bottom walk left->right at Y=11, with downward tabs to Y=0.
    If lap_up, add half-lap slots up from Y=11 to Y=19 at LAP_CENTRES."""
    pts = [(0.0, 11.0)]
    # events along X, in order: tabs and (for lap_up) lap slots
    events = []
    for xc in TAB_CENTRES:
        events.append((xc - POT_TAB_LEN / 2.0, 'tab'))
    if lap_up:
        for xc in LAP_CENTRES:
            events.append((xc - 1.1, 'lap'))
    events.sort()
    for x0, kind in events:
        if kind == 'tab':
            xc = x0 + POT_TAB_LEN / 2.0
            pts += [(x0, 11.0), (x0, 0.0), (xc + POT_TAB_LEN / 2.0, 0.0),
                    (xc + POT_TAB_LEN / 2.0, 11.0)]
        else:
            pts += [(x0, 11.0), (x0, 19.0), (x0 + 2.2, 19.0), (x0 + 2.2, 11.0)]
    pts.append((200.0, 11.0))
    return pts


def pot_support_x():
    # X-plate: half-lap slots DOWN from top edge at LAP_CENTRES.
    pts = _pot_bottom_walk(lap_up=False)
    pts += [(200.0, 27.0)]
    for xc in reversed(LAP_CENTRES):
        pts += [(xc + 1.1, 27.0), (xc + 1.1, 19.0), (xc - 1.1, 19.0), (xc - 1.1, 27.0)]
    pts += [(0.0, 27.0)]
    return pts, []


def pot_support_y():
    # Y-plate: half-lap slots UP from bottom edge (in bottom walk).
    pts = _pot_bottom_walk(lap_up=True)
    pts += [(200.0, 27.0), (0.0, 27.0)]
    return pts, []


# ---------- build ----------
RX90 = App.Rotation(App.Vector(1, 0, 0), 90)
RZ90 = App.Rotation(App.Vector(0, 0, 1), 90)
RZM90 = App.Rotation(App.Vector(0, 0, 1), -90)
ROT_FRONT = RX90
ROT_LEFT = RZ90 * RX90
ROT_RIGHT = RZM90 * RX90
ROT_ID = App.Rotation()


def make_plate(doc, name, outline, cuts, base, rot, thick, alias, extra_cuts=None):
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
    pad.setExpression("Length", "Params." + alias)
    pad.Length = thick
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
    rows = [("thickness_outer", T_OUT, "thickness_outer"),
            ("thickness_inner", T_IN, "thickness_inner"),
            ("thickness_bottom", T_BOT, "thickness_bottom"),
            ("thickness_topframe", T_TOP, "thickness_topframe"),
            ("thickness_grate", T_GRATE, "thickness_grate"),
            ("thickness_pot", T_POT, "thickness_pot"),
            ("slot_outer", SLOT_OUT, "slot_outer"),
            ("slot_inner", SLOT_IN, "slot_inner"),
            ("slot_clearance", 0.2, "slot_clearance"),
            ("outer_size", 200.0, "outer_size"),
            ("outer_wall_footprint", 190.0, "outer_wall_footprint"),
            ("wall_height", 185.0, "wall_height"),
            ("double_wall_gap", GAP, "double_wall_gap"),
            ("inner_clear", INNER_CLEAR, "inner_clear"),
            ("grate_z", 40.0, "grate_z"),
            ("secondary_hole_dia", 6.0, "secondary_hole_dia"),
            ("primary_slot_area", 2880.0, "primary_slot_area"),
            ("secondary_hole_area", 678.6, "secondary_hole_area"),
            ("wall_top_slot_depth", TOP_SLOT_DEPTH, "wall_top_slot_depth"),
            ("pot_tab_length", POT_TAB_LEN, "pot_tab_length"),
            ("pot_tab_depth", POT_TAB_DEPTH, "pot_tab_depth"),
            ("lap_depth", LAP_DEPTH, "lap_depth")]
    for i, (nm, val, alias) in enumerate(rows, start=1):
        sheet.set(f"A{i}", nm)
        sheet.set(f"B{i}", f"{val:.4f} mm" if alias not in ("primary_slot_area", "secondary_hole_area") else f"{val:.1f} mm2")
        sheet.setAlias(f"B{i}", alias)
    doc.recompute()

    plates = []
    o, c = bottom_plate(); b, s = make_plate(doc, "Bottom", o, c, (-100, -100, 0), ROT_ID, T_BOT, "thickness_bottom"); plates.append((b, s, "wood_stove_bottom"))
    o, inner, kc = top_frame()
    b, s = make_plate(doc, "TopFrame", o, [], (-100, -100, 183), ROT_ID, T_TOP, "thickness_topframe", extra_cuts=[('poly', inner)] + kc)
    plates.append((b, s, "wood_stove_top_frame"))
    o, c = grate_plate(); b, s = make_plate(doc, "Grate", o, c, (-80, -80, 39), ROT_ID, T_GRATE, "thickness_grate"); plates.append((b, s, "wood_stove_grate"))
    # outer walls, 1 mm
    o, c = outer_wall_plate(190.0, TAB_A_OUT); b, s = make_plate(doc, "OuterFront", o, c, (-95, -94, 0), ROT_FRONT, T_OUT, "thickness_outer"); plates.append((b, s, "wood_stove_outer_front"))
    o, c = outer_wall_plate(190.0, TAB_A_OUT); b, s = make_plate(doc, "OuterBack", o, c, (-95, 95, 0), ROT_FRONT, T_OUT, "thickness_outer"); plates.append((b, s, "wood_stove_outer_back"))
    o, c = outer_wall_plate(188.0, TAB_B_OUT); b, s = make_plate(doc, "OuterLeft", o, c, (-95, -94, 0), ROT_LEFT, T_OUT, "thickness_outer"); plates.append((b, s, "wood_stove_outer_left"))
    o, c = outer_wall_plate(188.0, TAB_B_OUT); b, s = make_plate(doc, "OuterRight", o, c, (95, 94, 0), ROT_RIGHT, T_OUT, "thickness_outer"); plates.append((b, s, "wood_stove_outer_right"))
    # inner walls, 2 mm
    o, c = inner_wall_plate(164.0, TAB_A_IN); b, s = make_plate(doc, "InnerFront", o, c, (-82, -80, 0), ROT_FRONT, T_IN, "thickness_inner"); plates.append((b, s, "wood_stove_inner_front"))
    o, c = inner_wall_plate(164.0, TAB_A_IN); b, s = make_plate(doc, "InnerBack", o, c, (-82, 82, 0), ROT_FRONT, T_IN, "thickness_inner"); plates.append((b, s, "wood_stove_inner_back"))
    o, c = inner_wall_plate(160.0, TAB_B_IN); b, s = make_plate(doc, "InnerLeft", o, c, (-82, -80, 0), ROT_LEFT, T_IN, "thickness_inner"); plates.append((b, s, "wood_stove_inner_left"))
    o, c = inner_wall_plate(160.0, TAB_B_IN); b, s = make_plate(doc, "InnerRight", o, c, (82, 80, 0), ROT_RIGHT, T_IN, "thickness_inner"); plates.append((b, s, "wood_stove_inner_right"))
    # pot supports, well-grid, 2 mm, base Z 173 (tab bottom)
    # X-plates at Y=+40 (base Y 41) and Y=-40 (base Y -39)
    o, c = pot_support_x(); b, s = make_plate(doc, "PotSupportX1", o, c, (-100, 41, 173), ROT_FRONT, T_POT, "thickness_pot"); plates.append((b, s, "wood_stove_pot_support_X1"))
    o, c = pot_support_x(); b, s = make_plate(doc, "PotSupportX2", o, c, (-100, -39, 173), ROT_FRONT, T_POT, "thickness_pot"); plates.append((b, s, "wood_stove_pot_support_X2"))
    # Y-plates at X=+40 (base X 39) and X=-40 (base X -41)
    o, c = pot_support_y(); b, s = make_plate(doc, "PotSupportY1", o, c, (39, -100, 173), ROT_LEFT, T_POT, "thickness_pot"); plates.append((b, s, "wood_stove_pot_support_Y1"))
    o, c = pot_support_y(); b, s = make_plate(doc, "PotSupportY2", o, c, (-41, -100, 173), ROT_LEFT, T_POT, "thickness_pot"); plates.append((b, s, "wood_stove_pot_support_Y2"))

    xmin = min(b.Shape.BoundBox.XMin for b, _, _ in plates)
    xmax = max(b.Shape.BoundBox.XMax for b, _, _ in plates)
    ymin = min(b.Shape.BoundBox.YMin for b, _, _ in plates)
    ymax = max(b.Shape.BoundBox.YMax for b, _, _ in plates)
    zmin = min(b.Shape.BoundBox.ZMin for b, _, _ in plates)
    zmax = max(b.Shape.BoundBox.ZMax for b, _, _ in plates)
    total_vol = sum(b.Shape.Volume for b, _, _ in plates)
    print(f"=== ASSEMBLED v1.4 ===\nplates={len(plates)} bbox X {xmin:.2f}..{xmax:.2f} ({xmax-xmin:.2f}) "
          f"Y {ymin:.2f}..{ymax:.2f} ({ymax-ymin:.2f}) Z {zmin:.2f}..{zmax:.2f} ({zmax-zmin:.2f})")
    print(f"total volume={total_vol:.1f} mm3 = {total_vol/1000:.1f} cm3  weight 304SS={total_vol/1000*DENSITY:.0f} g")
    print("THICKNESS CHECK (Pad lengths):")
    for b, _, _ in plates:
        print(f"  {b.Name}: Zmax={b.Shape.BoundBox.ZMax:.2f} Zmin={b.Shape.BoundBox.ZMin:.2f} "
              f"bbox={b.Shape.BoundBox.XLength:.1f}x{b.Shape.BoundBox.YLength:.1f}x{b.Shape.BoundBox.ZLength:.1f}")
    print(f"TOPFRAME expected volume={(200*200-160*160)*1 - 8*(2.2*10) - 8*(2.2*5.5):.1f} mm3")
    assert xmax - xmin <= 200.001 and ymax - ymin <= 200.001 and zmax - zmin <= 200.001, "assembled bbox exceeds 200 mm"
    assert all(b.Shape.isValid() for b, _, _ in plates)
    assert len(plates) == 15, f"expected 15 plates, got {len(plates)}"
    assert not any('Lock' in b.Name or 'lock' in b.Name for b, _, _ in plates), "lock clip still present"
    for b, _, _ in plates:
        if not b.Name.startswith("PotSupport"):
            assert b.Shape.BoundBox.ZMax <= 184.001, f"{b.Name} protrudes above Z184: {b.Shape.BoundBox.ZMax}"
    for b, _, _ in plates:
        if b.Name.startswith("PotSupport"):
            assert abs(b.Shape.BoundBox.ZMin - 173.0) < 0.001, f"{b.Name} tab bottom not Z173: {b.Shape.BoundBox.ZMin}"
            assert abs(b.Shape.BoundBox.ZMax - 200.0) < 0.001, f"{b.Name} top not Z200: {b.Shape.BoundBox.ZMax}"

    # DXF filenames include plate thickness (v1.4: 1 mm outer/bottom/top,
    # 2 mm inner/grate/pot supports) so 1 mm / 2 mm parts cannot be mixed
    # up at the laser cutter. KeyError on an unknown plate name is
    # intentional: a new plate must get an explicit thickness here.
    DXF_THICKNESS = {
        "wood_stove_bottom": 1, "wood_stove_top_frame": 1,
        "wood_stove_outer_front": 1, "wood_stove_outer_back": 1,
        "wood_stove_outer_left": 1, "wood_stove_outer_right": 1,
        "wood_stove_grate": 2,
        "wood_stove_inner_front": 2, "wood_stove_inner_back": 2,
        "wood_stove_inner_left": 2, "wood_stove_inner_right": 2,
        "wood_stove_pot_support_X1": 2, "wood_stove_pot_support_X2": 2,
        "wood_stove_pot_support_Y1": 2, "wood_stove_pot_support_Y2": 2,
    }
    import importDXF
    for b, s, nm in plates:
        th = DXF_THICKNESS[nm]
        p = os.path.join(OUT_DIR, f"{nm}_{th}mm.dxf")
        importDXF.export([s], p)
        print(f"saved DXF {p} {os.path.getsize(p)} bytes sketch bbox {s.Shape.BoundBox.XLength:.2f}x{s.Shape.BoundBox.YLength:.2f}")

    doc.saveAs(FCSTD)
    import Import
    Import.export([b for b, _, _ in plates], STEP)
    print(f"saved FCStd {FCSTD}\nsaved STEP {STEP}")
    print("=== DONE v1.4 ===")


if __name__ == "__main__" or True:
    main()
