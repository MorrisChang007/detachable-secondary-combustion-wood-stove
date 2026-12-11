#!/usr/bin/env python3
"""
Demo part: mounting plate with boss - FreeCAD PartDesign feature tree
Method 2: FreeCAD Python script, run headless with FreeCADCmd

  freecadcmd build_bracket.py
  or: freecad -c build_bracket.py

Design (mm):
  Base plate  80 x 50 x 6, 4x corner holes D6, inset 10 from edges
  Central boss D28, height 10 on top of plate
  Central through hole D12 through boss + plate

Feature tree (in order):
  Params (Spreadsheet)
  Body
    Sketch_Base      -> Pad_Base (6)
    Sketch_Holes     -> Pocket_Holes (ThroughAll)
    Sketch_Boss      -> Pad_Boss (10)
    Sketch_Center    -> Pocket_Center (ThroughAll)

All sketches are attached to the Body XY origin plane with a Z offset,
never to a face, so the tree survives upstream edits.
Dimensions are driven by the Params spreadsheet via expressions.
"""
import os
import FreeCAD as App
import Part
import Sketcher


OUT_DIR = os.path.dirname(os.path.abspath(__file__))
FCSTD = os.path.join(OUT_DIR, "bracket.FCStd")
STEP = os.path.join(OUT_DIR, "bracket.step")
STL = os.path.join(OUT_DIR, "bracket.stl")

# --- parameters (single source of truth, also written to Spreadsheet) ---
P = {
    "plate_length": 80.0,
    "plate_width": 50.0,
    "plate_thickness": 6.0,
    "hole_dia": 6.0,
    "hole_inset": 10.0,
    "boss_dia": 28.0,
    "boss_height": 10.0,
    "center_dia": 12.0,
}


def xy_plane(body):
    for f in body.Origin.OriginFeatures:
        if getattr(f, "Role", "") == "XY_Plane":
            return f
    return body.Origin.OriginFeatures[3]


def make_sketch(body, name, z_offset=0.0):
    sk = body.newObject("Sketcher::SketchObject", name)
    plane = xy_plane(body)
    # FreeCAD 1.x renamed Support -> AttachmentSupport; 0.21 uses Support.
    try:
        sk.AttachmentSupport = [(plane, "")]
    except Exception:
        sk.Support = (plane, [""])
    sk.MapMode = "FlatFace"
    if z_offset:
        sk.AttachmentOffset = App.Placement(App.Vector(0, 0, z_offset), App.Rotation())
    return sk


def add_rectangle(sk, length, width):
    """Centred rectangle, fully constrained. Returns geometry indices."""
    hl, hw = length / 2.0, width / 2.0
    pts = [(-hl, -hw), (hl, -hw), (hl, hw), (-hl, hw)]
    lines = []
    for i in range(4):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % 4]
        lines.append(sk.addGeometry(
            Part.LineSegment(App.Vector(x1, y1, 0), App.Vector(x2, y2, 0)), False))
    # coincident corners
    for i in range(4):
        sk.addConstraint(Sketcher.Constraint("Coincident", lines[i], 2, lines[(i + 1) % 4], 1))
    # horizontal / vertical
    sk.addConstraint(Sketcher.Constraint("Horizontal", lines[0]))
    sk.addConstraint(Sketcher.Constraint("Horizontal", lines[2]))
    sk.addConstraint(Sketcher.Constraint("Vertical", lines[1]))
    sk.addConstraint(Sketcher.Constraint("Vertical", lines[3]))
    # centre the rectangle on the origin: one symmetric constraint
    # between opposite corners (bottom-left and top-right) about the origin.
    # Two symmetric constraints would over-constrain the sketch.
    sk.addConstraint(Sketcher.Constraint("Symmetric", lines[0], 1, lines[2], 1, -1, 1))
    # length / width as dimensional constraints (indices returned for expressions)
    c_len = sk.addConstraint(Sketcher.Constraint("DistanceX", lines[0], 1, lines[0], 2, length))
    c_wid = sk.addConstraint(Sketcher.Constraint("DistanceY", lines[1], 1, lines[1], 2, width))
    return lines, c_len, c_wid


def add_circle(sk, x, y, dia, name=""):
    idx = sk.addGeometry(Part.Circle(App.Vector(x, y, 0), App.Vector(0, 0, 1), dia / 2.0), False)
    sk.addConstraint(Sketcher.Constraint("Diameter", idx, dia))
    if x == 0 and y == 0:
        # centre on the origin: a coincident constraint, not two zero distances
        sk.addConstraint(Sketcher.Constraint("Coincident", idx, 3, -1, 1))
    else:
        sk.addConstraint(Sketcher.Constraint("DistanceX", -1, 1, idx, 3, x))
        sk.addConstraint(Sketcher.Constraint("DistanceY", -1, 1, idx, 3, y))
    return idx


def main():
    doc = App.newDocument("Bracket")
    # --- Params spreadsheet ---
    sheet = doc.addObject("Spreadsheet::Sheet", "Params")
    sheet.set("A1", "plate_length"); sheet.set("B1", "80 mm"); sheet.setAlias("B1", "plate_length")
    sheet.set("A2", "plate_width");  sheet.set("B2", "50 mm"); sheet.setAlias("B2", "plate_width")
    sheet.set("A3", "plate_thickness"); sheet.set("B3", "6 mm"); sheet.setAlias("B3", "plate_thickness")
    sheet.set("A4", "hole_dia");     sheet.set("B4", "6 mm");  sheet.setAlias("B4", "hole_dia")
    sheet.set("A5", "boss_dia");     sheet.set("B5", "28 mm"); sheet.setAlias("B5", "boss_dia")
    sheet.set("A6", "boss_height");  sheet.set("B6", "10 mm"); sheet.setAlias("B6", "boss_height")
    sheet.set("A7", "center_dia");   sheet.set("B7", "12 mm"); sheet.setAlias("B7", "center_dia")
    doc.recompute()

    body = doc.addObject("PartDesign::Body", "Body")

    # 1. Base plate
    sk_base = make_sketch(body, "Sketch_Base", 0.0)
    _, c_len, c_wid = add_rectangle(sk_base, P["plate_length"], P["plate_width"])
    sk_base.setExpression(f"Constraints[{c_len}]", "Params.plate_length")
    sk_base.setExpression(f"Constraints[{c_wid}]", "Params.plate_width")
    doc.recompute()
    pad_base = body.newObject("PartDesign::Pad", "Pad_Base")
    pad_base.Profile = sk_base
    pad_base.setExpression("Length", "Params.plate_thickness")
    pad_base.Length = P["plate_thickness"]
    sk_base.Visibility = False
    doc.recompute()

    # 2. Four corner holes, inset 10 mm from each edge
    hx = P["plate_length"] / 2 - P["hole_inset"]   # 30
    hy = P["plate_width"] / 2 - P["hole_inset"]    # 15
    sk_holes = make_sketch(body, "Sketch_Holes", 0.0)
    for (x, y) in [(hx, hy), (-hx, hy), (-hx, -hy), (hx, -hy)]:
        add_circle(sk_holes, x, y, P["hole_dia"])
    doc.recompute()
    pocket_holes = body.newObject("PartDesign::Pocket", "Pocket_Holes")
    pocket_holes.Profile = sk_holes
    pocket_holes.Type = 1  # ThroughAll
    # Sketch is at z=0, solid is above it, so the pocket must go +Z.
    # Pocket's default direction is -Z from the sketch plane.
    pocket_holes.Reversed = True
    sk_holes.Visibility = False
    doc.recompute()

    # 3. Central boss on top of plate (z = 6)
    sk_boss = make_sketch(body, "Sketch_Boss", P["plate_thickness"])
    add_circle(sk_boss, 0, 0, P["boss_dia"])
    doc.recompute()
    pad_boss = body.newObject("PartDesign::Pad", "Pad_Boss")
    pad_boss.Profile = sk_boss
    pad_boss.setExpression("Length", "Params.boss_height")
    pad_boss.Length = P["boss_height"]
    sk_boss.Visibility = False
    doc.recompute()

    # 4. Central through hole D12
    sk_center = make_sketch(body, "Sketch_CenterHole", 0.0)
    add_circle(sk_center, 0, 0, P["center_dia"])
    doc.recompute()
    pocket_center = body.newObject("PartDesign::Pocket", "Pocket_CenterHole")
    pocket_center.Profile = sk_center
    pocket_center.Type = 1  # ThroughAll
    pocket_center.Reversed = True
    sk_center.Visibility = False
    doc.recompute()

    # --- validation ---
    shape = body.Shape
    print("=== VALIDATION ===")
    print(f"isValid: {shape.isValid()}")
    print(f"solids: {len(shape.Solids)}")
    print(f"volume_mm3: {shape.Volume:.2f}")
    print(f"bounding_box: {shape.BoundBox.XLength:.2f} x {shape.BoundBox.YLength:.2f} x {shape.BoundBox.ZLength:.2f}")
    print(f"feature_tree: {[o.Name for o in body.Group]}")
    for name in ["Sketch_Base", "Sketch_Holes", "Sketch_Boss", "Sketch_CenterHole"]:
        sk = doc.getObject(name)
        print(f"{name}: fully_constrained={sk.FullyConstrained if hasattr(sk, 'FullyConstrained') else 'n/a'}")
    # expected volume: plate 80*50*6=24000, minus 4 holes pi*3^2*6, minus centre pi*6^2*6,
    # plus boss pi*14^2*10, minus centre through boss pi*6^2*10
    import math
    expected = (80*50*6 - 4*math.pi*3**2*6 - math.pi*6**2*6
                + math.pi*14**2*10 - math.pi*6**2*10)
    print(f"expected_volume_mm3: {expected:.2f}")
    print(f"volume_error_pct: {abs(shape.Volume-expected)/expected*100:.3f}%")
    assert shape.isValid(), "shape is not valid"
    assert len(shape.Solids) == 1, "expected exactly 1 solid"
    assert abs(shape.Volume - expected) / expected < 0.01, "volume mismatch >1%"

    doc.saveAs(FCSTD)
    # STEP + STL exports
    import Import
    Import.export([body], STEP)
    import Mesh
    Mesh.export([body], STL)
    print(f"saved: {FCSTD}")
    print(f"saved: {STEP}")
    print(f"saved: {STL}")
    print("=== DONE ===")


if __name__ == "__main__" or True:
    main()
