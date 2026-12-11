#!/usr/bin/env python3
"""
Square flat-pack TLUD wood stove v1.3, FreeCAD 26.3, Method 2.
Working dir: D:\\AI\\Muse\\FreeCad\\Test01  (mirror ~/workspace/freecad_demo/Test01)
Run: freecadcmd build_wood_stove.py

v1.3 DIRECT BEARING (user feedback, screenshot PotSupportA Edge37
at X 85, Y -1, Z 176.89):
- User: "Pad_potsupport has not rested on Inner_Right, there is a
  gap, put it on" / same for OuterRight / "where does this groove
  of Pad_potsupport lock?"
- Measured in v1.2 (do not re-litigate): PotSupportA tabs ARE in the
  wall top slots - dist 0.1 mm, common vol 0, point (80,0,179)
  inside the tab / outside the wall (slot void). BUT the user is
  right about bearing: pot-support bottom is at Z 185, wall top
  at Z 183, TopFrame (2 mm) sits between them, so the pot support
  bears on TopFrame, NOT directly on the walls. Tab depth was
  10 mm (Z 175-185), wall top slot depth 10 mm (Z 173-183), so the
  tab bottom at Z 175 was 2 mm ABOVE the slot bottom at Z 173 -
  the tab hung in the slot, it bore on nothing.
- v1.3: pot-support downward tabs deepened 10 -> 12 mm, tab bottom
  Z = 173.00, exactly on the wall top slot bottom Z = 173.00.
  LOAD PATH (primary): pot -> pot support -> tab bottom (Z 173)
  -> wall slot bottom -> wall. SECONDARY bearing: pot-support
  main bottom edge (between tabs) at Z 185 sits on TopFrame
  (Z 183-185), which sits on the wall tops.
- THE GROOVE (answer to the user's Q3): the 4 mm notch between
  the inner tab (X 75-85, PotSupportA) and the outer tab
  (X 89-99) is at X 85-89. It straddles TopFrame's 4 mm ring
  bridge between the outer notch (ends local 11) and the inner
  notch (starts local 15). That groove's job is to lock TopFrame
  laterally; the tabs on either side of it lock into the inner
  and outer wall top slots respectively.

v1.2 FLUSH-TOP CORRECTION (user feedback with screenshot, mouse on
OuterRight Pad_OuterRight Face60 at approx X 95, Y -74.24, Z 191.40,
i.e. a side T-tab head Z 190-195):
- User: "outer wall tab I point at must NOT protrude" and
  "inner wall tabs must ALL NOT protrude".
- Interpretation: NO wall tab may protrude above the TopFrame top
  surface Z 185. In v1.1 every wall had 3 tabs to Z 195, 10 mm above
  the rim - that is what the user objects to.
- v1.2 top rim is FLUSH at Z 185. Only the two pot supports stand
  up to Z 200. All wall top tabs (plain and T) are REMOVED.
  Wall top slots (down from Z 183) replace them, pot-support
  downward tabs fit into those slots. TopFrame keyholes are REMOVED.

v1.1 -> v1.2 CHANGES:
1. Walls: main top Z 183, no tabs above Z 183. Each wall top edge
   has 3 slots cut DOWN from the top edge: width 2.2 mm (along wall),
   depth 10 mm (Z 173-183), centres = v1.1 top-tab centres.
   Only the CENTRE slot of each wall is engaged by a pot-support
   tab; the two side slots are at the former side-tab positions
   and are empty in the assembly (documented, not claimed locked).
2. TopFrame: keyholes and wall-tab notches DELETED. Ring 200x200 /
   158x158, Z 183-185, as v1.1. It now has 8 notches for the
   pot-support downward tabs, all as EDGE notches (not closed
   slots - a closed rect sharing an edge is ignored by the Pad):
   - outer crossings: notch from the OUTER edge, 2.2 wide, 11 deep.
   - inner crossings: notch from the INNER edge, 2.2 wide, 6 deep.
   Between an outer and an inner notch on the same side there is
   4 mm of ring material left, so TopFrame stays 1 solid.
3. Pot supports: bottom edge now has 4 DOWNWARD tabs per plate
   instead of 4 upward cross-slots. Tab depth 10 mm (Z 175-185),
   thickness 2 mm (plate thickness).
   DEVIATION from the task's 20 mm tab length, documented here:
   task said tab length 20 mm along the plate, centred at wall
   crossings -94/-80/+80/+94. Outer and inner crossings are only
   14 mm apart, so 20 mm tabs would merge into one wide tab and
   the TopFrame notch would have to cut across the whole 21 mm
   ring width at 4 places, splitting TopFrame into 4 corner
   pieces. Tab length is therefore 10 mm: outer tab -99..-89,
   inner tab -85..-75 (global, PotSupportA), 4 mm gap between
   them, 4 mm of TopFrame ring left between the notches.
   Tab centres are the WALL CENTRE PLANES -94/-80/+80/+94
   (outer face +/-95 minus 1 mm thickness/2; inner face +/-81
   minus 1 mm), NOT -95/-81 as loosely written in the brief.
4. Locking in v1.2 (honest): TopFrame keyhole lock is GONE.
   TopFrame is located/captive by the 8 pot-support tabs passing
   through its edge notches + gravity + pot weight, and by the
   wall top slots. It is NOT keyhole-locked any more.
   Walls are locked laterally by: bottom closed slots (24 legs),
   finger joints at corners, pot-support tabs in wall top slots
   (centre slot per wall, 8 crossings), and TopFrame ring sitting
   on all 8 wall tops. No part except the pot supports is above
   Z 185.

FINAL SPEC (authorised, do not change without user):
- Top pot opening 200x200 mm (outer), no front door, camping cooking,
  no chimney, outdoor only. Double-wall TLUD, SQUARE flat plates.
- FULLY NO WELD, no bend, flat laser only, 304 SS 2 mm.
- Total assembled size <=200 mm in every axis.
- Slot clearance 0.2 mm => slot width 2.2 mm. Laser bed 500x500 mm.

v1.2 DIMENSIONS (arithmetic, recomputed):
- Bottom plate 200x200x2, Z 0-2, 24 closed slots 20 x 2.2 mm.
- Outer walls: outer faces +/-95, thickness 2, inner faces +/-93.
  Front/back width 190, left/right width 186.
  Main bottom Z 12, legs to Z 0 (12 mm legs, 3/wall, 20 wide).
  Main top Z 183, top slots 2.2 wide x 10 deep, centres (local):
  W190: 25, 95, 165; W186: 23, 93, 163.
- Gap 12 mm: inner wall outer faces +/-81 (= 93 - 12), thickness 2,
  inner faces +/-79, inner clear = 79 - (-79) = 158 mm.
- Inner walls: front/back width 162, left/right width 158.
  Main bottom Z 20, legs to Z 0 (20 mm legs). Main top Z 183,
  top slots centres (local): W162: 23, 81, 139; W158: 22, 79, 136.
- Grate Z 39-41, 158x158 + 4x 10 mm ears, slots 5x 110x8 mm.
- Primary air: outer walls, 6 slots/wall, 20x6 mm, Z 16-22.
  Total 24 x 120 = 2880 mm2.
- Secondary air: inner walls, 6x D6/wall at Z 165, spacing 25 mm.
  Total 24 x 28.27 = 678.6 mm2.
- TopFrame: ring 200x200 outer, 158x158 inner opening, Z 183-185.
  Ring width (200-158)/2 = 21 mm. 8 edge notches for pot tabs.
- Pot supports: 2 crossing plates, 200 long, Z 173-200 (main body
  Z 185-200, 15 above rim, downward tabs to Z 173), half-lap centre
  slot 2.2 wide x 7.5 deep, plus 4 downward tabs/plate, 10 long x
  12 deep (v1.3, was 10 deep), at wall centre planes -94, -80, +80, +94.

ASSEMBLY ORDER v1.3 (same as v1.2, only tab depth changed):
 bottom plate -> outer+inner walls (legs through closed slots,
 finger joints at corners) -> grate (ears into inner wall slots)
 -> TopFrame down onto wall tops (Z 183-185, flush rim)
 -> pot supports (downward tabs through TopFrame notches into
 wall top centre slots, half-lap at centre) -> done.
 Lift pot supports, lift TopFrame, lift walls to disassemble.
 No tools, no weld.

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
# v1.3 numbers (mm)
TOP_SLOT_DEPTH = 10.0   # wall top slot depth, Z 173-183 (UNCHANGED)
POT_TAB_LEN = 10.0      # pot support downward tab length along plate (UNCHANGED)
POT_TAB_DEPTH = 12.0    # pot support downward tab depth, Z 173-185 (v1.2 was 10, Z 175-185)
# wall centre planes (global): outer -94/+94, inner -80/+80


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
# top_slots: list of (a, b) notch in top edge, depth TOP_SLOT_DEPTH down
#   from top_main (183) to 173. bottom_legs: list of (a, b) to v=0.
# side_tabs: list of (v1, v2) protruding to u=0 / u=W
def wall_outline(W, side_tabs, bottom_legs, top_slots, bottom_main, top_main=183.0):
    pts = []
    pts.append((2.0, bottom_main))
    for a, b in bottom_legs:
        pts += [(a, bottom_main), (a, 0.0), (b, 0.0), (b, bottom_main)]
    pts.append((W - 2.0, bottom_main))
    for a, b in side_tabs:
        pts += [(W - 2.0, a), (W, a), (W, b), (W - 2.0, b)]
    pts.append((W - 2.0, top_main))
    for a, b in reversed(top_slots):
        pts += [(b, top_main), (b, top_main - TOP_SLOT_DEPTH),
                (a, top_main - TOP_SLOT_DEPTH), (a, top_main)]
    pts.append((2.0, top_main))
    for a, b in reversed(side_tabs):
        pts += [(2.0, b), (0.0, b), (0.0, a), (2.0, a)]
    return pts


TAB_A_OUT = [(12.0, 42.0), (72.0, 102.0), (132.0, 162.0)]
TAB_B_OUT = [(42.0, 72.0), (102.0, 132.0), (162.0, 182.0)]
TAB_A_IN = [(20.0, 50.0), (80.0, 110.0), (140.0, 170.0)]
TAB_B_IN = [(50.0, 80.0), (110.0, 140.0), (170.0, 182.0)]
PRIMARY_X = [(x, x + 20.0) for x in (15.0, 45.0, 75.0, 105.0, 135.0, 165.0)]


def _slots_from_centres(centres):
    return [(c - SLOT / 2.0, c + SLOT / 2.0) for c in centres]


def outer_wall_plate(W, side_tabs):
    if W == 190.0:
        legs = [(25.0, 45.0), (85.0, 105.0), (145.0, 165.0)]
        slots = _slots_from_centres((25.0, 95.0, 165.0))
    else:  # 186
        legs = [(23.0, 43.0), (83.0, 103.0), (143.0, 163.0)]
        slots = _slots_from_centres((23.0, 93.0, 163.0))
    outline = wall_outline(W, side_tabs, legs, slots, 12.0)
    cuts = [('rect', x1, 16.0, x2, 22.0) for (x1, x2) in PRIMARY_X]
    return outline, cuts


def inner_wall_plate(W, side_tabs):
    if W == 162.0:
        legs = [(11.0, 31.0), (71.0, 91.0), (131.0, 151.0)]
        slots = _slots_from_centres((23.0, 81.0, 139.0))
    else:  # 158
        legs = [(9.0, 29.0), (69.0, 89.0), (129.0, 149.0)]
        slots = _slots_from_centres((22.0, 79.0, 136.0))
    outline = wall_outline(W, side_tabs, legs, slots, 20.0)
    cuts = []
    for cx in (21.0, 46.0, 71.0, 96.0, 121.0, 146.0):
        cuts.append(('circle', cx, 165.0, 6.0))
    gc = W / 2.0
    cuts.append(('rect', gc - 15.0, 38.9, gc + 15.0, 41.1))  # grate slot, 30 wide, centred
    return outline, cuts


def bottom_plate():
    # plain 200x200 square, 24 CLOSED slots, 20 x 2.2 mm (unchanged v1.1)
    cuts = []
    for (x1, x2) in [(30.0, 50.0), (90.0, 110.0), (150.0, 170.0)]:
        cuts.append(('rect', x1, 4.9, x2, 7.1))      # outer front
        cuts.append(('rect', x1, 192.9, x2, 195.1))  # outer back
        cuts.append(('rect', 4.9, x1, 7.1, x2))      # outer left
        cuts.append(('rect', 192.9, x1, 195.1, x2))  # outer right
    for (x1, x2) in [(30.0, 50.0), (90.0, 110.0), (150.0, 170.0)]:
        cuts.append(('rect', x1, 18.9, x2, 21.1))     # inner front
        cuts.append(('rect', x1, 178.9, x2, 181.1))   # inner back
        cuts.append(('rect', 18.9, x1, 21.1, x2))     # inner left
        cuts.append(('rect', 178.9, x1, 181.1, x2))   # inner right
    outline = [(0.0, 0.0), (200.0, 0.0), (200.0, 200.0), (0.0, 200.0)]
    return outline, cuts


def top_frame():
    # Ring 200x200 outer, 158x158 inner opening, Z 183-185.
    # 8 pot-tab notches, all as EDGE notches in the outline / inner
    # opening polygons (closed cuts sharing an edge are ignored).
    # Local coords 0..200, global = local - 100. Centreline Y=0 / X=0
    # is local 100. Tab thickness 2 => notch width 2.2, local
    # 98.9..101.1 in the across direction.
    # Outer notches (from outer edge, depth 11):
    #   front:  Y 0..11, X 98.9..101.1
    #   back:   Y 189..200, X 98.9..101.1
    #   left:   X 0..11, Y 98.9..101.1
    #   right:  X 189..200, Y 98.9..101.1
    # Inner notches (from inner edge 21 / 179, depth 6):
    #   front:  Y 15..21, X 98.9..101.1
    #   back:   Y 179..185, X 98.9..101.1
    #   left:   X 15..21, Y 98.9..101.1
    #   right:  X 179..185, Y 98.9..101.1
    # Between outer notch (ends local 11) and inner notch (starts
    # local 15) 4 mm of ring remains, so the ring stays 1 solid.
    w0, w1 = 98.9, 101.1
    outline = []
    # front edge (v=0) left->right, notch up at X 98.9..101.1 to v=11
    outline.append((0.0, 0.0))
    outline += [(w0, 0.0), (w0, 11.0), (w1, 11.0), (w1, 0.0)]
    outline.append((200.0, 0.0))
    # right edge (u=200) bottom->top, notch left at Y 98.9..101.1 to u=189
    outline += [(200.0, w0), (189.0, w0), (189.0, w1), (200.0, w1)]
    outline.append((200.0, 200.0))
    # back edge (v=200) right->left, notch down at X 98.9..101.1 to v=189
    outline += [(w1, 200.0), (w1, 189.0), (w0, 189.0), (w0, 200.0)]
    outline.append((0.0, 200.0))
    # left edge (u=0) top->bottom, notch right at Y 98.9..101.1 to u=11
    outline += [(0.0, w1), (11.0, w1), (11.0, w0), (0.0, w0)]
    # inner opening, notched square, 21..179, notches outward 6 mm
    inner = []
    inner.append((21.0, 21.0))
    inner += [(w0, 21.0), (w0, 15.0), (w1, 15.0), (w1, 21.0)]
    inner.append((179.0, 21.0))
    inner += [(179.0, w0), (185.0, w0), (185.0, w1), (179.0, w1)]
    inner.append((179.0, 179.0))
    inner += [(w1, 179.0), (w1, 185.0), (w0, 185.0), (w0, 179.0)]
    inner.append((21.0, 179.0))
    inner += [(21.0, w1), (15.0, w1), (15.0, w0), (21.0, w0)]
    return outline, inner, []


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
    # local X 0..200 (global -100..+100), local Y: bottom edge 2 (Z 185),
    # top 17 (Z 200). Downward tabs: 10 long x 12 deep, local Y 2 -> -10
    # (Z 185 -> 173, v1.3: tab bottom lands exactly on wall slot bottom
    # Z 173), centres at wall centre planes global -94,-80,+80,+94
    # -> local 6, 20, 180, 194. Tab ranges: 1..11, 15..25, 175..185, 189..199.
    # Tabs are steps in the bottom outline, NOT closed cuts.
    def bottom_walk():
        pts = [(0.0, 2.0)]
        for xc in (6.0, 20.0, 180.0, 194.0):
            pts += [(xc - 5.0, 2.0), (xc - 5.0, -10.0), (xc + 5.0, -10.0), (xc + 5.0, 2.0)]
        return pts
    if top_notch:
        # half-lap notch DOWN from top edge at centre
        pts = bottom_walk()
        pts += [(200.0, 2.0), (200.0, 17.0), (101.1, 17.0), (101.1, 9.5),
                (98.9, 9.5), (98.9, 17.0), (0.0, 17.0)]
    else:
        # half-lap notch UP from bottom edge at centre (98.9..101.1, to Y 9.5)
        pts = [(0.0, 2.0)]
        for xc in (6.0, 20.0):
            pts += [(xc - 5.0, 2.0), (xc - 5.0, -10.0), (xc + 5.0, -10.0), (xc + 5.0, 2.0)]
        pts += [(98.9, 2.0), (98.9, 9.5), (101.1, 9.5), (101.1, 2.0)]
        for xc in (180.0, 194.0):
            pts += [(xc - 5.0, 2.0), (xc - 5.0, -10.0), (xc + 5.0, -10.0), (xc + 5.0, 2.0)]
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
            ("wall_top_slot_depth", TOP_SLOT_DEPTH, "wall_top_slot_depth"),
            ("pot_tab_length", POT_TAB_LEN, "pot_tab_length"),
            ("pot_tab_depth", POT_TAB_DEPTH, "pot_tab_depth")]
    for i, (nm, val, alias) in enumerate(rows, start=1):
        sheet.set(f"A{i}", nm)
        sheet.set(f"B{i}", f"{val:.4f} mm" if alias not in ("primary_slot_area", "secondary_hole_area") else f"{val:.1f} mm2")
        sheet.setAlias(f"B{i}", alias)
    doc.recompute()

    plates = []
    o, c = bottom_plate(); b, s = make_plate(doc, "Bottom", o, c, (-100, -100, 0), ROT_ID); plates.append((b, s, "wood_stove_bottom"))
    o, inner, kc = top_frame()
    b, s = make_plate(doc, "TopFrame", o, [], (-100, -100, 183), ROT_ID, extra_cuts=[('poly', inner)] + kc)
    plates.append((b, s, "wood_stove_top_frame"))
    o, c = grate_plate(); b, s = make_plate(doc, "Grate", o, c, (-79, -79, 39), ROT_ID); plates.append((b, s, "wood_stove_grate"))
    o, c = outer_wall_plate(190.0, TAB_A_OUT); b, s = make_plate(doc, "OuterFront", o, c, (-95, -93, 0), ROT_FRONT); plates.append((b, s, "wood_stove_outer_front"))
    o, c = outer_wall_plate(190.0, TAB_A_OUT); b, s = make_plate(doc, "OuterBack", o, c, (-95, 95, 0), ROT_FRONT); plates.append((b, s, "wood_stove_outer_back"))
    o, c = outer_wall_plate(186.0, TAB_B_OUT); b, s = make_plate(doc, "OuterLeft", o, c, (-95, -93, 0), ROT_LEFT); plates.append((b, s, "wood_stove_outer_left"))
    o, c = outer_wall_plate(186.0, TAB_B_OUT); b, s = make_plate(doc, "OuterRight", o, c, (95, 93, 0), ROT_RIGHT); plates.append((b, s, "wood_stove_outer_right"))
    o, c = inner_wall_plate(162.0, TAB_A_IN); b, s = make_plate(doc, "InnerFront", o, c, (-81, -79, 0), ROT_FRONT); plates.append((b, s, "wood_stove_inner_front"))
    o, c = inner_wall_plate(162.0, TAB_A_IN); b, s = make_plate(doc, "InnerBack", o, c, (-81, 81, 0), ROT_FRONT); plates.append((b, s, "wood_stove_inner_back"))
    o, c = inner_wall_plate(158.0, TAB_B_IN); b, s = make_plate(doc, "InnerLeft", o, c, (-81, -79, 0), ROT_LEFT); plates.append((b, s, "wood_stove_inner_left"))
    o, c = inner_wall_plate(158.0, TAB_B_IN); b, s = make_plate(doc, "InnerRight", o, c, (81, 79, 0), ROT_RIGHT); plates.append((b, s, "wood_stove_inner_right"))
    o, c = pot_support(True); b, s = make_plate(doc, "PotSupportA", o, c, (-100, 1, 183), ROT_FRONT); plates.append((b, s, "wood_stove_pot_support_A"))
    o, c = pot_support(False); b, s = make_plate(doc, "PotSupportB", o, c, (-1, -100, 183), ROT_LEFT); plates.append((b, s, "wood_stove_pot_support_B"))

    xmin = min(b.Shape.BoundBox.XMin for b, _, _ in plates)
    xmax = max(b.Shape.BoundBox.XMax for b, _, _ in plates)
    ymin = min(b.Shape.BoundBox.YMin for b, _, _ in plates)
    ymax = max(b.Shape.BoundBox.YMax for b, _, _ in plates)
    zmin = min(b.Shape.BoundBox.ZMin for b, _, _ in plates)
    zmax = max(b.Shape.BoundBox.ZMax for b, _, _ in plates)
    total_vol = sum(b.Shape.Volume for b, _, _ in plates)
    print(f"=== ASSEMBLED v1.3 ===\nplates={len(plates)} bbox X {xmin:.2f}..{xmax:.2f} ({xmax-xmin:.2f}) "
          f"Y {ymin:.2f}..{ymax:.2f} ({ymax-ymin:.2f}) Z {zmin:.2f}..{zmax:.2f} ({zmax-zmin:.2f})")
    print(f"total volume={total_vol:.1f} mm3 = {total_vol/1000:.1f} cm3  weight 304SS={total_vol/1000*DENSITY:.0f} g "
          f"sheet area={total_vol/T:.0f} mm2")
    print("FLUSH CHECK: only PotSupportA/B may have Zmax > 185; only PotSupportA/B may have Zmin < 183 (tabs to Z 173)")
    for b, _, _ in plates:
        print(f"  {b.Name}: Zmax={b.Shape.BoundBox.ZMax:.2f} Zmin={b.Shape.BoundBox.ZMin:.2f}")
    for b, _, _ in plates:
        if b.Name not in ("PotSupportA", "PotSupportB"):
            assert b.Shape.BoundBox.ZMin >= -0.001, f"{b.Name} Zmin < 0: {b.Shape.BoundBox.ZMin}"
    for b, _, _ in plates:
        if b.Name in ("PotSupportA", "PotSupportB"):
            assert abs(b.Shape.BoundBox.ZMin - 173.0) < 0.001, f"{b.Name} tab bottom not Z173: {b.Shape.BoundBox.ZMin}"
    assert xmax - xmin <= 200.001 and ymax - ymin <= 200.001 and zmax - zmin <= 200.001, "assembled bbox exceeds 200 mm"
    assert all(b.Shape.isValid() for b, _, _ in plates)
    assert len(plates) == 13, f"expected 13 plates, got {len(plates)}"
    assert not any('Lock' in b.Name or 'lock' in b.Name for b, _, _ in plates), "lock clip still present"
    for b, _, _ in plates:
        if b.Name not in ("PotSupportA", "PotSupportB"):
            assert b.Shape.BoundBox.ZMax <= 185.001, f"{b.Name} protrudes above Z185: {b.Shape.BoundBox.ZMax}"

    import importDXF
    for b, s, nm in plates:
        p = os.path.join(OUT_DIR, nm + ".dxf")
        importDXF.export([s], p)
        print(f"saved DXF {p} {os.path.getsize(p)} bytes sketch bbox {s.Shape.BoundBox.XLength:.2f}x{s.Shape.BoundBox.YLength:.2f}")

    doc.saveAs(FCSTD)
    import Import
    Import.export([b for b, _, _ in plates], STEP)
    print(f"saved FCStd {FCSTD}\nsaved STEP {STEP}")
    print("=== DONE v1.3 ===")


if __name__ == "__main__" or True:
    main()
