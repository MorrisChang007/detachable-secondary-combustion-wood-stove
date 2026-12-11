' ============================================================================
' 木柴爐底板 v1.4 - SolidWorks VBA 試跑巨集 (1 片,僅供測試)
' Wood stove Bottom plate v1.4 - SolidWorks VBA trial macro (ONE part only)
' ----------------------------------------------------------------------------
' 目的:在 SolidWorks 2021 前景執行,生出原生參數化.SLDPRT,驗證這條路可行,
' 之後再做其餘 14 片和組裝件.
' 來源尺寸:~/workspace/freecad_demo/Test01/build_wood_stove.py
' 函式 bottom_plate(), v1.4 (FreeCAD 座標 local = 全域 + 100)
' 零件:底板 200 x 200 mm,厚 1 mm, Z 0..1, 24 個閉合槽
' ----------------------------------------------------------------------------
'
' SolidWorks API 的座標單位是「公尺」(m),不是 mm.
' 本巨集所有尺寸都以 mm 寫在程式裡,再用 Mm() 函式除以 1000 轉成 m.
' 如果你直接把 mm 數字餵給 CreateLine,零件會變成 200 公尺大.
' ----------------------------------------------------------------------------
' 2026-12-10 修正:改用晚期綁定(全部 As Object),不用 SolidWorks 型別程式庫參考,
' 避免 .swb 轉 .swp 後參考遺失造成編譯失敗、執行完全沒反應.
' 執行方式:SolidWorks 2021 開著,工具 > 巨集 > 執行,選 .swb,
' 匯入這個.bas,按 F5 執行 Sub main().
' 執行中不要在 SolidWorks 裡點滑鼠,等成功訊息出現.
' 本巨集不能在 SolidWorks 關閉時跑,也不能在背景跑.
' 本巨集未在 SolidWorks 實機測試過(Muse 這邊沒有 SolidWorks),
' API 簽名標示「請在 SW2021 驗證」的地方,請以 SW2021 實際為準.
' ============================================================================
Option Explicit

' --- SolidWorks 物件 (巨集層級,方便各 Sub 共用) ---
Dim swApp As Object
Dim swModel As Object
Dim swSketchMgr As Object
Dim swFeatMgr As Object

' --- 檔案路徑 ---
Const SAVE_PATH As String = "D:\AI\Muse\FreeCad\Test01\wood_stove_bottom.SLDPRT"
Const SAVE_FOLDER As String = "D:\AI\Muse\FreeCad\Test01"
Const TEMPLATE_2021 As String = "C:\ProgramData\SolidWorks\SOLIDWORKS 2021\templates\零件.prtdot" ' 2026-12-10:使用者實測,繁中版範本叫 零件.prtdot,不是 Part.prtdot

' --- 預期體積 (mm3),見下方計算 ---
' 外槽 12 個 x 20 x 1.2 = 288 mm2
' 內槽 12 個 x 20 x 2.2 = 528 mm2
' 槽總面積 816 mm2,板面積 200x200 - 816 = 39184 mm2,厚 1 mm
' 預期體積 = 39184 mm3
Const EXPECTED_VOL_MM3 As Double = 39184#

' ============================================================================
' 主程式
' ============================================================================
Sub main()
Dim sTemplate As String
Dim bOK As Boolean
Dim dVolMm3 As Double
Dim dErrPct As Double
Dim sMsg As String

' --- 1. 取得 SolidWorks 應用程式物件 ---
' 在巨集裡 Application.SldWorks 就是目前開著的 SolidWorks.
On Error Resume Next
Set swApp = Application.SldWorks
If swApp Is Nothing Then
Set swApp = CreateObject("SldWorks.Application")
End If
On Error GoTo 0
If swApp Is Nothing Then
MsgBox "找不到 SolidWorks,請先開啟 SolidWorks 2021 再執行這個巨集.", vbCritical, "底板 v1.4 試跑"
Exit Sub
End If
MsgBox "巨集開始執行:底板 v1.4,正在開新零件...", vbInformation, "底板 v1.4 試跑"
swApp.Visible = True

' --- 2. 檢查存檔資料夾是否存在,不要默默存到別的地方 ---
If Dir(SAVE_FOLDER, vbDirectory) = "" Then
MsgBox "找不到資料夾 " & SAVE_FOLDER & vbCrLf & _
"請先建立這個資料夾,再執行巨集.", vbExclamation, "底板 v1.4 試跑"
Exit Sub
End If

' --- 3. 選零件範本,開新零件文件 ---
' 2026-12-10 修正:不要再寫死 C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2021\templates\Part.prtdot,
' 你電腦上那個檔案不在那裡(或根本不在 C:),所以 NewDocument 失敗.
' 正確做法是問 SolidWorks 自己:它的預設零件範本存在哪裡.
' GetUserPreferenceStringValue(8) = swDefaultTemplatePart (晚期綁定沒有列舉常數,故用數字 8).
' 8 = 零件範本, 9 = 組合件, 10 = 工程圖 (SW2025 實測也是 8/9/10).
' 如果問到的路徑是空的或檔案不存在,再試幾個常見安裝路徑.
' 最後如果都失敗,改用已經開著的空白零件(ActiveDoc),並請使用者先手動開一個新零件再跑.
Dim sTried As String
sTemplate = ""
On Error Resume Next
sTemplate = swApp.GetUserPreferenceStringValue(8)
On Error GoTo 0
If Dir(sTemplate) <> "" Then
    sTried = sTemplate
Else
    sTemplate = ""
    Dim aCand(0 To 3) As String
    aCand(0) = "C:\ProgramData\SolidWorks\SOLIDWORKS 2021\templates\零件.prtdot"
    aCand(1) = "C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2021\templates\Part.prtdot"
    aCand(2) = "C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\lang\chinese-traditional\Tutorial\part.prtdot"
    aCand(3) = "C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\lang\english\Tutorial\part.prtdot"
    Dim j As Integer
    For j = 0 To 3
        sTried = sTried & vbCrLf & "  - " & aCand(j)
        If Dir(aCand(j)) <> "" Then
            sTemplate = aCand(j)
            Exit For
        End If
    Next j
End If
If sTemplate <> "" Then
    ' NewDocument(範本, 紙張大小, 寬, 高)
    Set swModel = swApp.NewDocument(sTemplate, 0, 0, 0)
End If
If swModel Is Nothing Then
    ' 最後手段:用已經開著的零件(請先手動開一個空白新零件再跑巨集)
    On Error Resume Next
    Set swModel = swApp.ActiveDoc
    On Error GoTo 0
    If Not swModel Is Nothing Then
        If swModel.GetType <> 1 Then Set swModel = Nothing
    End If
End If
If swModel Is Nothing Then
    MsgBox "開新零件失敗." & vbCrLf & _
    "SolidWorks 回報的預設零件範本: " & sTemplate & vbCrLf & _
    "試過的路徑:" & sTried & vbCrLf & vbCrLf & _
    "請二選一:" & vbCrLf & _
    "1. 在 SolidWorks 先手動開一個空白新零件(檔案 > 新增 > 零件),再跑一次巨集." & vbCrLf & _
    "2. 到 工具 > 選項 > 系統選項 > 預設範本,看零件範本的路徑,把那個路徑告訴我,我寫進巨集.", _
    vbCritical, "底板 v1.4 試跑"
    Exit Sub
End If
Set swSketchMgr = swModel.SketchManager
Set swFeatMgr = swModel.FeatureManager

' --- 4. 在 Top Plane 上開草圖,畫外框 + 24 個槽 ---
' Top Plane 就是 XY 平面,草圖原點 = 零件原點, Z=0.
' 2026-12-10 修正:繁中版 SolidWorks 的基準面叫「上基準面」,不是 "Top Plane".
' 英文名在繁中版選不到,所以輪流試:上基準面 -> Top Plane -> 上基准面(簡體).
Dim aPlanes(0 To 2) As String
aPlanes(0) = "上基準面"
aPlanes(1) = "Top Plane"
aPlanes(2) = "上基准面"
Dim k As Integer
bOK = False
For k = 0 To 2
    bOK = swModel.Extension.SelectByID2(aPlanes(k), "PLANE", 0, 0, 0, False, 0, Nothing, 0)
    If bOK Then Exit For
Next k
If Not bOK Then
MsgBox "選不到 Top Plane / 上基準面,請檢查零件範本是否有上基準面.", vbCritical, "底板 v1.4 試跑"
Exit Sub
End If
swSketchMgr.InsertSketch True
Call DrawBottomSketch
swSketchMgr.InsertSketch True ' 再按一次 = 退出草圖 (請在 SW2021 驗證)

' --- 5. 拉伸 1 mm,方向 +Z,單邊盲孔拉伸 ---
If Not DoExtrude() Then
MsgBox "拉伸失敗,請檢查草圖是否為 25 個閉合輪廓(1 個外框 + 24 個槽).", _
vbCritical, "底板 v1.4 試跑"
Exit Sub
End If
swModel.ForceRebuild3 True

' --- 6. 體積檢查:誤差超過 1% 就警告,不默默存錯的零件 ---
dVolMm3 = GetVolumeMm3()
Dim bVolUnknown As Boolean
bVolUnknown = False
If dVolMm3 <= 0 Then
' 體積量不到,但拉伸已經成功、板子看得見,不要因此不存檔.
' 改成存檔後在成功訊息裡提醒手動確認體積.
bVolUnknown = True
dVolMm3 = EXPECTED_VOL_MM3
dErrPct = 0#
Else
dErrPct = Abs(dVolMm3 - EXPECTED_VOL_MM3) / EXPECTED_VOL_MM3 * 100#
If dErrPct > 1# Then
MsgBox "體積不對,請先不要用這個零件." & vbCrLf & _
"實測體積: " & Format(dVolMm3, "0.0") & " mm3" & vbCrLf & _
"預期體積: " & Format(EXPECTED_VOL_MM3, "0.0") & " mm3" & vbCrLf & _
"誤差: " & Format(dErrPct, "0.00") & " % (允許 1%)", _
vbExclamation, "底板 v1.4 試跑 - 體積警告"
Exit Sub
End If
End If

' --- 7. 存檔 ---
' SaveAs3(檔名, 版本, 選項) -- 請在 SW2021 驗證簽名
' swSaveAsCurrentVersion = 0, swSaveAsOptions_Silent = 1 (常數若無定義,見下方)
Dim lErr As Long
lErr = swModel.SaveAs3(SAVE_PATH, 0, 1)
If lErr <> 0 Then
MsgBox "存檔失敗,錯誤碼: " & CStr(lErr) & vbCrLf & _
"路徑: " & SAVE_PATH, vbCritical, "底板 v1.4 試跑"
Exit Sub
End If

' --- 8. 成功訊息 ---
If bVolUnknown Then
    sMsg = "成功!底板 v1.4 已生出." & vbCrLf & vbCrLf & _
    "存檔位置: " & SAVE_PATH & vbCrLf & _
    "體積:巨集自動量測失敗,請手動到 評估 > 質量性質 確認,應為 39184 mm3." & vbCrLf & vbCrLf & _
    "請檢查:" & vbCrLf & _
    "1. 特徵樹應有一個草圖 + 一個 Boss-Extrude(拉伸)." & vbCrLf & _
    "2. 點兩下草圖可以編輯尺寸(單位 mm)." & vbCrLf & _
    "3. 點兩下拉伸可以改厚度(目前 1 mm)." & vbCrLf & _
    "4. 槽的數量應為 24 個(外槽 12 個 1.2 mm 寬,內槽 12 個 2.2 mm 寬)."
Else
sMsg = "成功!底板 v1.4 已生出." & vbCrLf & vbCrLf & _
"存檔位置: " & SAVE_PATH & vbCrLf & _
"體積: " & Format(dVolMm3, "0.0") & " mm3 (預期 39184 mm3,誤差 " & Format(dErrPct, "0.00") & "%)" & vbCrLf & vbCrLf & _
"請檢查:" & vbCrLf & _
"1. 特徵樹應有一個草圖 + 一個 Boss-Extrude(拉伸)." & vbCrLf & _
"2. 點兩下草圖可以編輯尺寸(單位 mm)." & vbCrLf & _
"3. 點兩下拉伸可以改厚度(目前 1 mm)." & vbCrLf & _
"4. 槽的數量應為 24 個(外槽 12 個 1.2 mm 寬,內槽 12 個 2.2 mm 寬)."
End If
MsgBox sMsg, vbInformation, "底板 v1.4 試跑 - 成功"
End Sub

' ============================================================================
' mm 轉 m (SolidWorks API 單位)
' ============================================================================
Private Function Mm(ByVal dMm As Double) As Double
Mm = dMm / 1000#
End Function

' ============================================================================
' 畫一個矩形 (4 條線,閉合輪廓)
' 為何不用 CreateRectangle:CreateLine 每條邊都明確,閉合輪廓不會有歧義,
' 在 SW2021 是最穩的做法. x1,y1 = 左下角(mm), x2,y2 = 右上角(mm).
' ============================================================================
Private Sub DrawRect(ByVal x1 As Double, ByVal y1 As Double, _
ByVal x2 As Double, ByVal y2 As Double)
swSketchMgr.CreateLine Mm(x1), Mm(y1), 0, Mm(x2), Mm(y1), 0
swSketchMgr.CreateLine Mm(x2), Mm(y1), 0, Mm(x2), Mm(y2), 0
swSketchMgr.CreateLine Mm(x2), Mm(y2), 0, Mm(x1), Mm(y2), 0
swSketchMgr.CreateLine Mm(x1), Mm(y2), 0, Mm(x1), Mm(y1), 0
End Sub

' ============================================================================
' 畫底板草圖:外框 200x200 + 24 個槽
' ----------------------------------------------------------------------------
' 座標換算 (FreeCAD local = 全域 + 100,全域 = local - 100):
' 外槽 local y 4.9..6.1 -> 全域 Y -95.1..-93.9 (前), 193.9..195.1 -> +93.9..+95.1 (後)
' 外槽 local x 4.9..6.1 -> 全域 X -95.1..-93.9 (左), 193.9..195.1 -> +93.9..+95.1 (右)
' 內槽 local y 17.9..20.1 -> 全域 Y -82.1..-79.9 (前), 179.9..182.1 -> +79.9..+82.1 (後)
' 內槽 local x 17.9..20.1 -> 全域 X -82.1..-79.9 (左), 179.9..182.1 -> +79.9..+82.1 (右)
' 槽長方向 local x 30..50, 90..110, 150..170
' -> 全域 -70..-50, -10..+10, +50..+70 (中心 -60, 0, +60)
' 外槽:20 長 x 1.2 寬,中心面全域 +/-94.5 (1 mm 外壁腳 + 0.2 間隙)
' 內槽:20 長 x 2.2 寬,中心面全域 +/-81 (2 mm 內壁腳 + 0.2 間隙)
' ============================================================================
Private Sub DrawBottomSketch()
Dim aLeft(0 To 2) As Double
Dim i As Integer

' 槽的左邊 X (mm):-70, -10, +50,每槽長 20 mm
aLeft(0) = -70#
aLeft(1) = -10#
aLeft(2) = 50#

' --- 外框 200x200,中心在原點 ---
Call DrawRect(-100#, -100#, 100#, 100#)

' --- 外槽 12 個,20 x 1.2 mm ---
For i = 0 To 2
' 前: Y -95.1..-93.9
Call DrawRect(aLeft(i), -95.1, aLeft(i) + 20#, -93.9)
' 後: Y +93.9..+95.1
Call DrawRect(aLeft(i), 93.9, aLeft(i) + 20#, 95.1)
' 左: X -95.1..-93.9
Call DrawRect(-95.1, aLeft(i), -93.9, aLeft(i) + 20#)
' 右: X +93.9..+95.1
Call DrawRect(93.9, aLeft(i), 95.1, aLeft(i) + 20#)
Next i

' --- 內槽 12 個,20 x 2.2 mm ---
For i = 0 To 2
' 前: Y -82.1..-79.9
Call DrawRect(aLeft(i), -82.1, aLeft(i) + 20#, -79.9)
' 後: Y +79.9..+82.1
Call DrawRect(aLeft(i), 79.9, aLeft(i) + 20#, 82.1)
' 左: X -82.1..-79.9
Call DrawRect(-82.1, aLeft(i), -79.9, aLeft(i) + 20#)
' 右: X +79.9..+82.1
Call DrawRect(79.9, aLeft(i), 82.1, aLeft(i) + 20#)
Next i
End Sub

' ============================================================================
' 拉伸 1 mm (+Z,單邊,盲孔)
' FeatureExtrusion2 參數很多,以下是最常見的寫法,請在 SW2021 驗證:
' FeatureExtrusion2(單邊, 不翻轉, 方向, 終止條件1, 終止條件2,
' 深度1, 深度2,..., 合併,...)
' 深度 0.001 m = 1 mm. 終止條件 0 = swEndCondBlind.
' ============================================================================
Private Function DoExtrude() As Boolean
' 2026-12-10 修正:拉伸失敗,草圖本身是對的(25 個閉合輪廓都畫出來了).
' 兩個問題:(1)舊版用 20 個參數呼叫 FeatureExtrusion2,但 SW2021 的
' FeatureExtrusion2 要 23 個參數,少 3 個就回傳 Nothing;
' (2)拉伸前沒有先選取草圖,API 常因此回傳 Nothing.
' 所以先選取草圖(草圖1 / Sketch1),再輪流試三種寫法,有一種成功就算數.
Dim swFeat As Object
Dim bSel As Boolean
Dim aSk(0 To 1) As String
Dim m As Integer
aSk(0) = "草圖1"
aSk(1) = "Sketch1"
bSel = False
For m = 0 To 1
    swModel.ClearSelection2 True
    bSel = swModel.Extension.SelectByID2(aSk(m), "SKETCH", 0, 0, 0, False, 0, Nothing, 0)
    If bSel Then Exit For
Next m
' 寫法 A:錄製巨集的 23 參數 FeatureExtrusion2 (SW2021 錄出來的就是這個形式)
On Error Resume Next
Set swFeat = swFeatMgr.FeatureExtrusion2(True, False, False, 0, 0, 0.001, 0.001, False, False, False, False, 0, 0, False, False, False, False, True, True, True, 0, 0, False)
On Error GoTo 0
If Not swFeat Is Nothing Then GoTo ExtrudeOK
' 寫法 B:FeatureExtrusion3, 23 參數 (API Help 說這是最新的拉伸方法)
On Error Resume Next
Set swFeat = swFeatMgr.FeatureExtrusion3(True, False, False, 0, 0, 0.001, 0, False, False, False, True, 0, 0, False, False, False, False, True, False, True, 0, 0, False)
On Error GoTo 0
If Not swFeat Is Nothing Then GoTo ExtrudeOK
' 寫法 C:舊的 20 參數 FeatureExtrusion2,但 Merge 改成 True、薄壁關掉
On Error Resume Next
Set swFeat = swFeatMgr.FeatureExtrusion2(True, False, False, 0, 0, 0.001, 0, False, False, False, False, 0, 0, False, False, True, False, 0, 0, False)
On Error GoTo 0
If Not swFeat Is Nothing Then GoTo ExtrudeOK
DoExtrude = False
Exit Function
ExtrudeOK:
' 特徵改名 (若 API 允許;失敗也不影響拉伸本身)
On Error Resume Next
swFeat.Name = "Pad_Bottom"
On Error GoTo 0
DoExtrude = True
End Function

' ============================================================================
' 量體積 (mm3)
' GetBodies2(swSolidBody, True) 取實體,Body2.GetVolume 回傳 m3,
' 乘 1e9 轉 mm3. 數量若不是 1 個實體,回傳 -1.
' 請在 SW2021 驗證 GetBodies2 / GetVolume 的用法.
' ============================================================================
Private Function GetVolumeMm3() As Double
' 2026-12-10 修正:舊版用 GetBodies2 + Body.GetVolume 量體積,在 SW2021 晚期綁定下
' 量不到(回傳 0),巨集就停住不存檔,但板子其實已經拉出來了.
' 改用 Extension.CreateMassProperty,它的 .Volume 就是整個零件的體積(m3),
' 這是官方範例的寫法.量不到時再退回舊的 GetBodies2 寫法.
Dim swMass As Object
Dim vBodies As Variant
Dim swBody As Object
On Error Resume Next
Set swMass = swModel.Extension.CreateMassProperty
If Not swMass Is Nothing Then
    GetVolumeMm3 = swMass.Volume * 1000000000#
    If GetVolumeMm3 > 0 Then
        On Error GoTo 0
        Exit Function
    End If
End If
vBodies = swModel.GetBodies2(0, True)
If IsEmpty(vBodies) Then
    GetVolumeMm3 = -1#
    On Error GoTo 0
    Exit Function
End If
If UBound(vBodies) <> 0 Then
    GetVolumeMm3 = -1#
    On Error GoTo 0
    Exit Function
End If
Set swBody = vBodies(0)
GetVolumeMm3 = swBody.GetVolume() * 1000000000#
On Error GoTo 0
End Function
