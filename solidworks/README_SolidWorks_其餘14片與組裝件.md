# 木柴爐 v1.4 — 其餘 14 片與組裝件 SolidWorks 巨集說明

> 底板（Build_Bottom_v1.4）已在 SolidWorks 2021 繁中版實機跑通：體積 39184.0 mm³，誤差 0.00%，存檔 `D:\AI\Muse\FreeCad\Test01\wood_stove_bottom.SLDPRT`，特徵樹草圖 + Boss-Extrude `Pad_Bottom`，雙擊草圖／拉伸可改尺寸。
> 本文件說明的 14 個零件巨集 + 1 個組裝件巨集，**全部沿用底板巨集的寫法**，只換尺寸、草圖、拉伸深度、存檔檔名。**這 15 個巨集都沒有在 SolidWorks 實機測試過**（Muse 這邊沒有 SolidWorks），請照底板試跑的方式一片一片跑，遇到錯誤把訊息貼回來再修。

幾何唯一來源：`~/workspace/freecad_demo/Test01/build_wood_stove.py`（v1.4）。巨集裡的草圖座標不是手打的，是用程式直接讀該檔案的幾何函式算出來的。

## 執行順序

1. 先跑 14 個零件巨集（順序不限，建議先跑頂框、爐柵，再跑 8 片壁，最後跑 4 片鍋架），每個都在 SolidWorks 用「工具 > 巨集 > 執行」選 `.swb`。
2. 確認 15 個 `.SLDPRT`（含底板）都在 `D:\AI\Muse\FreeCad\Test01\`。
3. 再跑 `Build_Assembly_v1.4.swb`，生出 `wood_stove.SLDASM`。

## 零件一覽（預期體積皆為 FreeCAD 實測值）

| 零件 | 巨集檔 | 存檔 | 板厚 | 草圖平面 | 預期體積 mm³ | 尺寸來源（build_wood_stove.py） |
|---|---|---|---|---|---|---|
| 頂框 TopFrame | Build_TopFrame_v1.4 | wood_stove_top_frame.SLDPRT | 1 mm | 上基準面 | 14127.20 | `top_frame()` L242 |
| 爐柵 Grate | Build_Grate_v1.4 | wood_stove_grate.SLDPRT | 2 mm | 上基準面 | 44400.00 | `grate_plate()` L286 |
| 外壁前 OuterFront | Build_OuterFront_v1.4 | wood_stove_outer_front.SLDPRT | 1 mm | 前基準面 | 32412.00 | `outer_wall_plate(190, TAB_A_OUT)` L188，`wall_outline()` L159 |
| 外壁後 OuterBack | Build_OuterBack_v1.4 | wood_stove_outer_back.SLDPRT | 1 mm | 前基準面 | 32412.00 | 同上 |
| 外壁左 OuterLeft | Build_OuterLeft_v1.4 | wood_stove_outer_left.SLDPRT | 1 mm | 右基準面 | 32048.00 | `outer_wall_plate(188, TAB_B_OUT)` L188 |
| 外壁右 OuterRight | Build_OuterRight_v1.4 | wood_stove_outer_right.SLDPRT | 1 mm | 右基準面 | 32048.00 | 同上 |
| 內壁前 InnerFront | Build_InnerFront_v1.4 | wood_stove_inner_front.SLDPRT | 2 mm | 前基準面 | 54720.71 | `inner_wall_plate(164, TAB_A_IN)` L204 |
| 內壁後 InnerBack | Build_InnerBack_v1.4 | wood_stove_inner_back.SLDPRT | 2 mm | 前基準面 | 54720.71 | 同上 |
| 內壁左 InnerLeft | Build_InnerLeft_v1.4 | wood_stove_inner_left.SLDPRT | 2 mm | 右基準面 | 53272.71 | `inner_wall_plate(160, TAB_B_IN)` L204 |
| 內壁右 InnerRight | Build_InnerRight_v1.4 | wood_stove_inner_right.SLDPRT | 2 mm | 右基準面 | 53272.71 | 同上 |
| 鍋架X1 PotSupportX1 | Build_PotSupportX1_v1.4 | wood_stove_pot_support_X1.SLDPRT | 2 mm | 前基準面 | 7121.60 | `pot_support_x()` L331 |
| 鍋架X2 PotSupportX2 | Build_PotSupportX2_v1.4 | wood_stove_pot_support_X2.SLDPRT | 2 mm | 前基準面 | 7121.60 | 同上 |
| 鍋架Y1 PotSupportY1 | Build_PotSupportY1_v1.4 | wood_stove_pot_support_Y1.SLDPRT | 2 mm | 右基準面 | 7121.60 | `pot_support_y()` L341 |
| 鍋架Y2 PotSupportY2 | Build_PotSupportY2_v1.4 | wood_stove_pot_support_Y2.SLDPRT | 2 mm | 右基準面 | 7121.60 | 同上 |
| （底板 Bottom，已完成） | Build_Bottom_v1.4 | wood_stove_bottom.SLDPRT | 1 mm | 上基準面 | 39184.00 | `bottom_plate()` L222 |

板厚來源：L114–119（`T_OUT=1`、`T_IN=2`、`T_TOP=1`、`T_GRATE=2`、`T_POT=2`）；槽寬 L120–121（1 mm 板→1.2 mm 槽，2 mm 板→2.2 mm 槽）；壁頂槽深 L125、鍋架片長／深 L126–127、半搭接深 L128。

## 每片的草圖內容（對照用，跑完可逐項數）

- **頂框**：外框 200×200 + 內框 160×160，兩個閉合輪廓（拉伸後為環形）；16 個邊緣缺口——外缺口深 10、內缺口深 5.5、寬 2.2，位置 ±40；環寬 20，橋 4.5。
- **爐柵**：外框 160×160 + 4 個耳（30×10）；5 個長槽 115×8（Y 20/45/70/95/120 起）。
- **外壁（4 片）**：外框含 3 個底腳（20 寬、高 11，中心 -60/0/+60）與側邊指接凸榫（前／後壁 TAB_A_OUT，左／右壁 TAB_B_OUT）；6 個一次風槽 20×6（Z 15–21）；壁頂 2 個槽（寬 2.2、深 10，位置 ±40）。
- **內壁（4 片）**：外框含 3 個底腳（20 寬、高 20）與側邊指接凸榫（前／後壁 TAB_A_IN，左／右壁 TAB_B_IN）；6 個 D6 二次風孔（Z 165，X 位置見巨集註解）；1 個爐柵槽 30×2.2（Z 38.9–41.1）；壁頂 2 個槽（寬 2.2、深 10，位置 ±40）。
- **鍋架（4 片）**：4 個下凸承重片（長 9、深 11，中心 -94.5/-81/+81/+94.5，片底 Z 173）；X 板 2 個半搭接槽向下、Y 板 2 個半搭接槽向上（寬 2.2、深 8，中心 ±40，交會 Z 192，頂 Z 200）。

## 座標約定（15 片共用，寫在每個巨集的檔頭註解裡）

- SolidWorks X = FreeCAD 全域 X；SolidWorks Y（上）= FreeCAD 全域 Z；SolidWorks Z = FreeCAD 全域 Y。
- 平板（底板／頂框／爐柵）畫在上基準面，草圖 X/Y = 全域 X/Y；前／後壁畫在前基準面，草圖 X = 全域 X、草圖 Y = 高度（全域 Z）；左／右壁畫在右基準面，草圖 X = 全域 Y（深度）、草圖 Y = 高度；鍋架 X 板畫在前基準面、Y 板畫在右基準面，草圖 Y = 高度 173..200。
- 厚度方向從基準面起算 0..板厚（拉伸方向與底板巨集相同，假設為法線正向）。厚度方向的位置由組裝件巨集以 `AddComponent5` 的位置參數補上，零件檔內不另做移動，也不需使用者手動調。
- 這個約定沿用底板巨集（上基準面草圖 Y = 全域 Y）。若 SW2021 實測發現前後方向顛倒（例如左／右壁指接對不上），15 片用的是同一約定，彼此的卡槽配合仍一致，只需把草圖座標取負值整體修正。

## 組裝件（Build_Assembly_v1.4）

- 開組合件（範本問 `GetUserPreferenceStringValue(9)`，繁中版是 `組合件.asmdot`）。
- 依序插入 15 個 `.SLDPRT`（`AddComponent5`，位置單位 m）。缺任何一片就 MsgBox 明確指出缺哪一片並停止，不默默跳過。
- 插入位置（SolidWorks X, Y上, Z）：底板 (0,0,0)；頂框 (0,0.183,0)；爐柵 (0,0.039,0)；外壁前 (0,0,-0.095)；外壁後 (0,0,0.094)；外壁左 (-0.095,0,0)；外壁右 (0.094,0,0)；內壁前 (0,0,-0.082)；內壁後 (0,0,0.080)；內壁左 (-0.082,0,0)；內壁右 (0.080,0,0)；鍋架X1 (0,0,0.039)；鍋架X2 (0,0,-0.041)；鍋架Y1 (0.039,0,0)；鍋架Y2 (-0.041,0,0)。
- 存成 `D:\AI\Muse\FreeCad\Test01\wood_stove.SLDASM`，MsgBox 回報插入片數與存檔位置。
- **不加配合件（mate）**：15 片以位置放入，組裝件能開、能存檔、位置正確即達標；配合件請在 SolidWorks 手動加。

## 組裝件檢查項目（SolidWorks 座標：X = 全域 X，Y = 上，Z = 全域 Y）

| 零件 | 組裝後範圍（mm） |
|---|---|
| 底板 | X -100..100，Y 0..1，Z -100..100 |
| 頂框 | X -100..100，Y 183..184，Z -100..100 |
| 爐柵 | X -90..90，Y 39..41，Z -90..90 |
| 外壁前／後 | X -95..95，Y 0..183，Z -95..-94 ／ 94..95 |
| 外壁左／右 | X -95..-94 ／ 94..95，Y 0..183，Z -94..94 |
| 內壁前／後 | X -82..82，Y 0..183，Z -82..-80 ／ 80..82 |
| 內壁左／右 | X -82..-80 ／ 80..82，Y 0..183，Z -80..80 |
| 鍋架X1／X2 | X -100..100，Y 173..200，Z 39..41 ／ -41..-39 |
| 鍋架Y1／Y2 | X 39..41 ／ -41..-39，Y 173..200，Z -100..100 |

總尺寸 200×200×200；內外壁間隙 12 mm；鍋架半搭接交會在 Y 192；承重片底 Z 173 落在壁頂槽底。

## 驗證過的事項（Muse 這邊可驗的）

1. **體積預期值**：用 `freecadcmd` 開 `wood_stove.FCStd`，15 個 Body 各自量體積與 bbox；底板量到 39184.00 mm³，與使用者實機跑通的 39184.0 mm³ 一致，量法已校對。
2. **草圖幾何**：巨集裡的草圖座標由程式直接讀 `build_wood_stove.py` 的幾何函式算出（非手打）；再用 shoelace 公式算草圖淨面積 × 板厚，與 FreeCAD 量測體積比對，**14 片誤差全部 0.000%**（頂框 14127.20、爐柵 44400.00、外壁前／後 32412.00、外壁左／右 32048.00、內壁前／後 54720.71、內壁左／右 53272.71、鍋架 7121.60）。
3. **語法自查**：30 個檔案（14 片 × .bas/.swb + 組裝件 × .bas/.swb + 底板一對作對照）全部通過——Sub/End Sub、Function/End Function、If/End If（區塊式）、For/Next 配對；Big5（cp950）可 round-trip；CRLF 換行；無 `Attribute VB_Name` 行；無 `As SldWorks.` 型別宣告（`CreateObject("SldWorks.Application")` 字串除外）；每對 .bas/.swb 內容完全相同。
4. **沿用底板模式**：晚期綁定、範本問 `GetUserPreferenceStringValue(8)`（零件）／`(9)`（組合件）、基準面輪流試中文→英文→簡體、拉伸先選草圖再試 23 參數 `FeatureExtrusion2` → `FeatureExtrusion3` → 20 參數 fallback、體積用 `CreateMassProperty`、體積量不到仍存檔、體積誤差 >1% 才不存檔、`SaveAs3(路徑, 0, 1)`——以上皆與底板巨集相同寫法。

## 不確定的 API 簽名（請在 SW2021 驗證，巨集裡也有標註）

- `CreateCircleByRadius(x, y, z, 半徑)`：內壁 D6 孔用；底板巨集沒用過圓，第一次出現。
- `FeatureExtrusion2` 23 參數／`FeatureExtrusion3` 23 參數：底板已跑通其中一種（拉伸成功，但不知是哪一種 fallback 成功）；本系列照抄同一組 fallback，拉伸深度改成參數 `dDepthM`（1 mm → 0.001，2 mm → 0.002）。
- `AddComponent5(檔名, 2, "", False, "", X, Y, Z)`：8 參數形式（設定選項 2 = 目前選擇的設定）；失敗時重試設定選項 0。X/Y/Z 為零件原點位置（m）。若 SW2021 回傳 Nothing，請把錯誤情形貼回來。
- 拉伸方向：假設為基準面法線正向（與底板巨集相同）。若實測某零件整體向基準面另一側偏移一個板厚，把組裝件該零件的位置參數 ±板厚修正即可。
- 右基準面草圖 X 軸方向：本系列沿用底板約定（草圖水平軸 = 全域 Y，符號與上基準面草圖 Y 相同）；若左／右壁或鍋架 Y 板的指接／半搭接在組裝件裡前後顛倒，把該零件草圖 X 取負值重跑即可。
- `GetUserPreferenceStringValue(9)`：組合件範本（繁中版 `組合件.asmdot`）；底板只驗證過 (8) 零件範本，(9) 未驗證，巨集裡有備用路徑與手動開空白組合件的 fallback。

## 檔案清單

`~/workspace/freecad_demo/Test01/solidworks/`：

- `Build_TopFrame_v1.4.bas`／`.swb`、`Build_Grate_v1.4.bas`／`.swb`
- `Build_OuterFront_v1.4.bas`／`.swb`、`Build_OuterBack_v1.4.bas`／`.swb`、`Build_OuterLeft_v1.4.bas`／`.swb`、`Build_OuterRight_v1.4.bas`／`.swb`
- `Build_InnerFront_v1.4.bas`／`.swb`、`Build_InnerBack_v1.4.bas`／`.swb`、`Build_InnerLeft_v1.4.bas`／`.swb`、`Build_InnerRight_v1.4.bas`／`.swb`
- `Build_PotSupportX1_v1.4.bas`／`.swb`、`Build_PotSupportX2_v1.4.bas`／`.swb`、`Build_PotSupportY1_v1.4.bas`／`.swb`、`Build_PotSupportY2_v1.4.bas`／`.swb`
- `Build_Assembly_v1.4.bas`／`.swb`
- 本說明 `README_SolidWorks_其餘14片與組裝件.md`

（不含 git commit、不含打包 zip，那是主代理的工作。）
