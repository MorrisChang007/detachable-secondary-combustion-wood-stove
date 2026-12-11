import FreeCAD as App
import os
doc = App.openDocument(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bracket.FCStd"))
print("objects:", [(o.Name, o.TypeId) for o in doc.Objects])
body = doc.getObject("Body")
print("body group:", [o.Name for o in body.Group])
print("tip:", body.Tip.Name)
print("shape valid:", body.Shape.isValid(), "solids:", len(body.Shape.Solids))
print("volume:", round(body.Shape.Volume, 2), "bbox:", body.Shape.BoundBox.XLength, "x", body.Shape.BoundBox.YLength, "x", body.Shape.BoundBox.ZLength)
# parametric test: change plate_length 80 -> 90 in Params, recompute
sheet = doc.getObject("Params")
print("Params plate_length before:", sheet.get("plate_length"))
sheet.set("B1", "90 mm")
doc.recompute()
print("after change to 90mm:")
print("volume:", round(body.Shape.Volume, 2), "bbox X:", body.Shape.BoundBox.XLength)
print("recompute errors:", [o.Name for o in doc.Objects if hasattr(o, 'State') and 'Invalid' in str(o.State)])
# restore
sheet.set("B1", "80 mm")
doc.recompute()
print("restored volume:", round(body.Shape.Volume, 2))
print("VERIFY OK")
