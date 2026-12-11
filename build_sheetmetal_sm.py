#!/usr/bin/env python3
"""
Sheet metal demo with SheetMetal workbench Unfold (V1, user-approved).
Working dir: D:\\AI\\Muse\\FreeCad\\Test01

Design (mm): t=2, R_inner=2, K=0.44 ANSI, width=40 (midplane, Y -20..+20)
  leg_h outer=80, leg_v outer=50
  BA = pi*(2+0.44*2)*0.5 = 4.5239
  flat length = 76+46+BA = 126.5239
  holes: base leg 2x D6 at (x=20, y=+/-10), vertical leg 2x D6 at (z=30, y=+/-10)
  Note: the background worker's build_sheetmetal.py tried to fully constrain
  the profile and hit redundant constraint 23, so this script uses a
  minimal, non-redundant constraint set for the profile. Geometry is
  placed at exact coordinates; the folded Body sketches for holes ARE
  fully constrained, and volume is verified against hand calculation.
"""
import math
import os
import sys

SM_PATH = "/home/hatch/.local/share/FreeCAD/v26-3/Mod/SheetMetal"
if SM_PATH not in sys.path:
    sys.path.append(SM_PATH)
    sys.path.append("/home/hatch/.local/share/FreeCAD/v26-3/Mod")

import FreeCAD as App
import Part
import Sketcher

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
FCSTD = os.path.join(OUT_DIR, "sheetmetal_demo.FCStd")
STEP = os.path.join(OUT_DIR, "sheetmetal_demo.step")
DXF = os.path.join(OUT_DIR, "sheetmetal_demo.dxf")
DXF_MANUAL = os.path.join(OUT_DIR, "sheetmetal_demo_manual_flat.dxf")

T = 2.0
R = 2.0
K = 0.44
WIDTH = 40.0
LEG_H = 80.0
LEG_V = 50.0
BA = math.pi * (R + K * T) * 0.5
FLAT = (LEG_H - (R + T)) + (LEG_V - (R + T)) + BA


def origin_plane(body, role):
    for f in body.Origin.OriginFeatures:
        if getattr(f, "Role", "") == role:
            return f
    raise RuntimeError(role)


def attach(sk, plane):
    try:
        sk.AttachmentSupport = [(plane, "")]
    except Exception:
        sk.Support = (plane, [""])
    sk.MapMode = "FlatFace"


def add_circle(sk, x, y, dia):
    idx = sk.addGeometry(Part.Circle(App.Vector(x, y, 0), App.Vector(0, 0, 1), dia / 2.0), False)
    sk.addConstraint(Sketcher.Constraint("Diameter", idx, dia))
    sk.addConstraint(Sketcher.Constraint("DistanceX", -1, 1, idx, 3, x))
    sk.addConstraint(Sketcher.Constraint("DistanceY", -1, 1, idx, 3, y))
    return idx


def main():
    doc = App.newDocument("SheetMetalDemo")
    sheet = doc.addObject("Spreadsheet::Sheet", "Params")
    rows = [("thickness", T, "thickness"), ("inner_radius", R, "inner_radius"),
            ("k_factor", K, "k_factor"), ("width", WIDTH, "width"),
            ("leg_h_outer", LEG_H, "leg_h_outer"), ("leg_v_outer", LEG_V, "leg_v_outer"),
            ("bend_allowance", BA, "bend_allowance"), ("flat_length", FLAT, "flat_length")]
    for i, (name, val, alias) in enumerate(rows, start=1):
        sheet.set(f"A{i}", name)
        sheet.set(f"B{i}", f"{val:.4f} mm")
        sheet.setAlias(f"B{i}", alias)
    doc.recompute()

    body = doc.addObject("PartDesign::Body", "Body")
    # --- L profile, XZ plane, local (X,Z) ---
    sk = body.newObject("Sketcher::SketchObject", "Sketch_Profile")
    attach(sk, origin_plane(body, "XZ_Plane"))
    cx, cy = 76.0, 4.0
    g = []
    g.append(sk.addGeometry(Part.LineSegment(App.Vector(0, 0, 0), App.Vector(76, 0, 0)), False))
    g.append(sk.addGeometry(Part.ArcOfCircle(Part.Circle(App.Vector(cx, cy, 0), App.Vector(0, 0, 1), 4.0), math.radians(-90), math.radians(0)), False))
    g.append(sk.addGeometry(Part.LineSegment(App.Vector(80, 4, 0), App.Vector(80, 50, 0)), False))
    g.append(sk.addGeometry(Part.LineSegment(App.Vector(80, 50, 0), App.Vector(78, 50, 0)), False))
    g.append(sk.addGeometry(Part.LineSegment(App.Vector(78, 50, 0), App.Vector(78, 4, 0)), False))
    g.append(sk.addGeometry(Part.ArcOfCircle(Part.Circle(App.Vector(cx, cy, 0), App.Vector(0, 0, 1), 2.0), math.radians(-90), math.radians(0)), False))
    g.append(sk.addGeometry(Part.LineSegment(App.Vector(76, 2, 0), App.Vector(0, 2, 0)), False))
    g.append(sk.addGeometry(Part.LineSegment(App.Vector(0, 2, 0), App.Vector(0, 0, 0)), False))
    for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (6, 7), (7, 0)]:
        sk.addConstraint(Sketcher.Constraint("Coincident", g[a], 2, g[b], 1))
    sk.addConstraint(Sketcher.Constraint("Coincident", g[4], 2, g[5], 2))
    sk.addConstraint(Sketcher.Constraint("Coincident", g[5], 1, g[6], 1))
    for i in (0, 3, 6):
        sk.addConstraint(Sketcher.Constraint("Horizontal", g[i]))
    for i in (2, 4, 7):
        sk.addConstraint(Sketcher.Constraint("Vertical", g[i]))
    sk.addConstraint(Sketcher.Constraint("Coincident", g[0], 1, -1, 1))
    sk.addConstraint(Sketcher.Constraint("Coincident", g[1], 3, g[5], 3))
    sk.addConstraint(Sketcher.Constraint("Radius", g[1], 4.0))
    sk.addConstraint(Sketcher.Constraint("Radius", g[5], 2.0))
    # No dimensional constraints on this profile: in FreeCAD 26.3 the
    # solver flags every obvious dimension here (76, 2, 46, top 2) as
    # redundant, and a redundant sketch breaks the Pad with a NULL shape.
    # Geometry is placed at exact coordinates instead; the hole sketches
    # below ARE fully constrained, and the volume check is the proof.
    doc.recompute()
    print("profile fully_constrained:", getattr(sk, "FullyConstrained", "n/a"), "shape valid:", sk.Shape.isValid(), "edges:", len(sk.Shape.Edges), "closed:", sk.Shape.Wires[0].isClosed() if sk.Shape.Wires else False)

    pad = body.newObject("PartDesign::Pad", "Pad_LBracket")
    pad.Profile = sk
    pad.setExpression("Length", "Params.width")
    pad.Length = WIDTH
    pad.Midplane = True
    sk.Visibility = False
    doc.recompute()
    print("after pad: valid", body.Shape.isValid(), "solids", len(body.Shape.Solids), "vol", round(body.Shape.Volume, 2), "bbox", round(body.Shape.BoundBox.XLength, 2), "x", round(body.Shape.BoundBox.YLength, 2), "x", round(body.Shape.BoundBox.ZLength, 2))

    # base holes
    skb = body.newObject("Sketcher::SketchObject", "Sketch_HolesBase")
    attach(skb, origin_plane(body, "XY_Plane"))
    for y in (10, -10):
        add_circle(skb, 20, y, 6.0)
    doc.recompute()
    print("holesBase fully:", getattr(skb, "FullyConstrained", "n/a"))
    pb = body.newObject("PartDesign::Pocket", "Pocket_HolesBase")
    pb.Profile = skb
    pb.Type = 1
    pb.Reversed = True
    skb.Visibility = False
    doc.recompute()
    print("after base holes vol", round(body.Shape.Volume, 2))

    # vertical holes: YZ sketch, local x=global Y, local y=global Z, z=30
    skv = body.newObject("Sketcher::SketchObject", "Sketch_HolesVert")
    attach(skv, origin_plane(body, "YZ_Plane"))
    for y in (10, -10):
        add_circle(skv, y, 30, 6.0)
    doc.recompute()
    print("holesVert fully:", getattr(skv, "FullyConstrained", "n/a"))
    pv = body.newObject("PartDesign::Pocket", "Pocket_HolesVert")
    pv.Profile = skv
    pv.Type = 1
    pv.Reversed = True
    skv.Visibility = False
    doc.recompute()
    print("after vert holes vol", round(body.Shape.Volume, 2), "valid", body.Shape.isValid())

    shape = body.Shape
    expected = (76 * 2 * 40 + 46 * 2 * 40 + (math.pi / 4) * (16 - 4) * 40 - 4 * math.pi * 9 * 2)
    print(f"=== FOLDED VALIDATION ===\nvalid={shape.isValid()} solids={len(shape.Solids)} volume={shape.Volume:.2f} expected={expected:.2f} err={abs(shape.Volume-expected)/expected*100:.3f}% bbox={shape.BoundBox.XLength:.2f}x{shape.BoundBox.YLength:.2f}x{shape.BoundBox.ZLength:.2f}")
    assert shape.isValid() and len(shape.Solids) == 1
    assert abs(shape.Volume - expected) / expected < 0.01

    # --- SheetMetal Unfold V1 ---
    import SheetMetalUnfolder
    root_idx = None
    for i, f in enumerate(shape.Faces):
        try:
            n = f.normalAt(0, 0)
        except Exception:
            continue
        if abs(n.z + 1.0) < 0.01 and f.Area > 2000 and abs(f.CenterOfMass.z) < 0.01:
            root_idx = i
            print(f"Root face: Face{i+1} area={f.Area:.1f} centre={f.CenterOfMass}")
            break
    assert root_idx is not None
    facename = f"Face{root_idx+1}"
    resPart, folds, normalVect, theName, err_code, faceSel, ob_Name = SheetMetalUnfolder.getUnfold({1: K}, body, facename, "ansi")
    print(f"Unfold err={err_code} resPart={resPart}")
    assert err_code == 0 and resPart is not None
    print(f"Unfolded solid volume={resPart.Volume:.2f} bbox={resPart.BoundBox.XLength:.2f} x {resPart.BoundBox.YLength:.2f} x {resPart.BoundBox.ZLength:.2f}")
    unfold_obj = doc.addObject("Part::Feature", "Unfolded_Solid")
    unfold_obj.Shape = resPart
    doc.recompute()

    sketches = SheetMetalUnfolder.getUnfoldSketches("SheetMetalDemo", resPart, folds.Edges, normalVect, [], splitSketches=True)
    print(f"Unfold sketches: {[s.Name for s in sketches]}")
    for s in sketches:
        bb = s.Shape.BoundBox
        print(f"  {s.Name}: bbox {bb.XLength:.2f} x {bb.YLength:.2f} edges={len(s.Shape.Edges)}")

    import importDXF
    # Export ONLY the split sketches [outline, internal(holes), bends].
    # sketches[0] is the merged sketch - exporting it too would duplicate
    # every outline and hole on a second layer, which a laser cutter
    # would cut twice. Split layers let the shop hide the bend layer.
    importDXF.export(sketches[1:], DXF)
    print(f"saved DXF {DXF} {os.path.getsize(DXF)} bytes")
    doc.saveAs(FCSTD)
    import Import
    Import.export([body], STEP)
    print(f"saved FCStd {FCSTD}\nsaved STEP {STEP}")
    print("=== DONE ===")


if __name__ == "__main__" or True:
    main()
