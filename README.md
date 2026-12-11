# 可拆式二次燃燒柴火爐 / Detachable Secondary-Combustion Wood Stove

> 200×200×200 mm 雙層壁 TLUD 露營爐，304 不鏽鋼平板雷射切割、卡槽組裝、免焊接，可完全拆成平板。
> A 200×200×200 mm double-wall TLUD camp stove. 304 stainless flat laser-cut plates, slot assembly, no welding, fully disassembles into flat plates.

## 規格 / Specifications

| 項目 / Item | 內容 / Value |
|---|---|
| 外形尺寸 / Assembled size | 200 × 200 × 200 mm |
| 結構 / Structure | 雙層壁 TLUD / Double-wall TLUD (Solo 式) |
| 材質 / Material | 304 不鏽鋼 / 304 stainless steel |
| 板件數 / Plates | 15 片 / 15 plates |
| 板厚 / Thickness | 混合：外壁、底板、頂框 1 mm；內壁、爐柵、鍋架 2 mm / Hybrid: outer walls, bottom, top frame 1 mm; inner walls, grate, pot supports 2 mm |
| 組裝 / Assembly | 全卡槽＋插銷，徒手拆裝，免焊接、免折彎 / Slot + pin, hand assembly, no welding, no bending |
| 內膛 / Inner clear opening | 160 × 160 mm |
| 壁間距 / Wall gap | 12 mm |
| 一次進氣 / Primary air | 24 個 20×6 mm 槽，2,880 mm² / 24 slots 20×6 mm, 2,880 mm² |
| 二次進氣 / Secondary air | 24 個 D6 孔，678.6 mm² / 24 × D6 holes, 678.6 mm² |
| 重量 / Weight | 約 3,736 g / approx. 3,736 g |
| 鍋架 / Pot supports | 4 片 2 mm 井字交叉，頂部齊平 Z 200 / Four 2 mm plates in a 井 cross, tops flush at Z 200 |

## 檔案結構 / Contents

- `build_wood_stove.py` — FreeCAD 參數化建模原始碼（v1.4，**此為設計本源**；`.FCStd` / `.step` / `.dxf` 皆為由此產生的輸出）
  FreeCAD parametric build script (v1.4, **the source of truth**; `.FCStd` / `.step` / `.dxf` are generated outputs)
- `build_wood_stove_v1.0.py` ~ `build_wood_stove_v1.3.py` — 舊版建模腳本 / Previous version build scripts
- `wood_stove.step`、`wood_stove_*.dxf` — STEP 與雷射切割用 DXF / STEP model and laser-cutting DXFs
- `solidworks/` — SolidWorks 2021 VBA 巨集（`.bas` / `.swb`），可產生可編輯的 `.SLDPRT` 零件與 `.SLDASM` 組裝件
  SolidWorks 2021 VBA macros (`.bas` / `.swb`) that generate editable `.SLDPRT` parts and a `.SLDASM` assembly
- `CHANGELOG.md` — 版本紀錄 / Version history
- `README_版本管理.md` — 版本管理說明 / Version management guide

> 注意：`.FCStd` 模型檔因 GitHub 上傳工具僅接受 UTF-8 純文字，未包含在此 repo 中；可由 `build_wood_stove.py` 重新產生。SolidWorks 巨集（`.bas` / `.swb`）已由本地 Big5 原檔轉為 UTF-8 上傳，內容相同；在 SolidWorks 中執行請用本地 Big5 原檔，UTF-8 版的中文訊息可能顯示亂碼。
> Note: `.FCStd` model files are not in this repo, because the GitHub upload tool accepts UTF-8 text only; the FreeCAD model can be regenerated from `build_wood_stove.py`. The SolidWorks macros (`.bas` / `.swb`) have been converted from the local Big5 originals to UTF-8 and uploaded; their content is identical. Run the local Big5 originals in SolidWorks — Chinese messages in the UTF-8 versions may display garbled.

## 如何製作 / How to build

1. **FreeCAD 26.3**：以 FreeCADCmd 執行 `build_wood_stove.py`，產生 `wood_stove.FCStd`、STEP 與 15 張 DXF。
   Run `build_wood_stove.py` with FreeCADCmd (FreeCAD 26.3) to generate `wood_stove.FCStd`, the STEP file and 15 DXFs.
2. **雷射切割**：304 不鏽鋼，1 mm 板用 1.2 mm 槽、2 mm 板用 2.2 mm 槽（已留 0.2 mm 間隙）；切割前先試切一組卡槽確認配合。
   Laser cut 304 stainless; 1.2 mm slots for 1 mm plates, 2.2 mm slots for 2 mm plates (0.2 mm clearance included). Test-fit one slot joint before cutting the full set.
3. **SolidWorks 2021**：在 `solidworks/` 中依 README 順序執行巨集，產生 15 個 `.SLDPRT` 與 `wood_stove.SLDASM`。
   Run the macros in `solidworks/` in the order given in its README to generate 15 `.SLDPRT` parts and `wood_stove.SLDASM`.

## 組裝順序 / Assembly order

底板 → 外壁與內壁插入底板卡槽（角落指接咬合）→ 爐柵放入（Z 39–41）→ 頂框平放於壁頂（Z 183–184）→ 井字鍋架（先 Y1/Y2，再 X1/X2 由上放入），頂部齊平 Z 200。拆卸為反向順序。

Bottom → outer and inner walls into the bottom slots (corner finger joints engaged) → grate dropped in (Z 39–41) → top frame laid on the wall tops (Z 183–184) → 井 pot supports (Y1/Y2 first, then X1/X2 from above), tops flush at Z 200. Disassembly is the reverse.

## 狀態與限制 / Status and limitations

- 目前版本 **v1.4**（2026-12-10），FreeCAD 驗證通過：15 個實體皆有效、包絡 200×200×200 mm、無重疊、鍋架承靠檢查 16/16。
  Current version **v1.4** (2026-12-10), verified in FreeCAD: 15 valid solids, 200×200×200 mm bounding box, no overlap, pot-support bearing check 16/16.
- **尚未實體測試**：卡槽配合、二次燃燒效果、承重皆未經實測；無認證，僅限戶外使用。
  **Not physically tested**: slot fit, secondary combustion performance and load capacity are untested; no certification, outdoor use only.
- 鍋具建議：直徑 120–200 mm、總重 10–15 kg 為宜，約 20 kg 為實務上限；小於 80 mm 的鍋可能掉入中央 80×80 mm 開口。
  Pot guidance: 120–200 mm diameter, 10–15 kg total load recommended, about 20 kg practical upper limit; a pot under 80 mm may fall into the central 80×80 mm opening.
