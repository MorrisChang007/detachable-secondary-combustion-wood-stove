Option Explicit
' ============================================================================
' 木柴爐外壁前 v1.4 - SolidWorks VBA 巨集 (矩形版, 2 個拉伸特徵)
' ----------------------------------------------------------------------------
' 為何改成矩形版 (2026-12-11):
' 48 段多邊形外框 + 多段線, API 都不接受(拉伸失敗、CreatePolyline 回傳 Nothing),
' 但手動拉伸同一張草圖可以, 原因至今不明.
' 已證實能用的只有矩形: 底板 25 個矩形 API 拉伸成功、診斷 1 前基準面矩形成功.
' 所以外壁前改成「只用矩形」: 特徵 1 主體矩形 + 6 風槽孔, 特徵 2 用 12 個矩形
' 補上頂部條、底腳、側邊凸榫, 兩個特徵合併成 1 個實體, 體積與原設計相同.
' 幾何來源: build_wood_stove.py v1.4, outer_wall_plate(190, TAB_A_OUT).
' 驗算: 特徵 1 = 188x162 - 6x20x6 = 30456 - 720 = 29736 mm3.
' 特徵 2 = 頂條 1836 + 底腳 660 + 凸榫 180 = 2676 mm3.
' 合計 29736 + 2676 = 32412 mm3 = FreeCAD 量測值, 誤差須 < 1%.
' ============================================================================
Dim swApp As Object
Dim swModel As Object
Dim swSketchMgr As Object
Dim swFeatMgr As Object

Const SAVE_PATH As String = "D:\AI\Muse\FreeCad\Test01\wood_stove_outer_front.SLDPRT"
Const SAVE_FOLDER As String = "D:\AI\Muse\FreeCad\Test01"
Const TEMPLATE_2021 As String = "C:\ProgramData\SolidWorks\SOLIDWORKS 2021\templates\零件.prtdot"
Const EXPECTED_VOL_MM3 As Double = 32412#
Const EXPECTED_VOL1_MM3 As Double = 29736#

Sub main()
Dim sTemplate As String
Dim sTried As String
Dim bOK As Boolean
Dim dVolMm3 As Double
Dim dErrPct As Double
Dim lBodies As Long
Dim sMsg As String

On Error Resume Next
Set swApp = Application.SldWorks
If swApp Is Nothing Then Set swApp = CreateObject("SldWorks.Application")
On Error GoTo 0
If swApp Is Nothing Then
MsgBox "找不到 SolidWorks,請先開啟 SolidWorks 2021 再執行這個巨集.", vbCritical, "外壁前 v1.4 矩形版"
Exit Sub
End If
MsgBox "巨集開始執行:外壁前 v1.4 矩形版,正在開新零件...", vbInformation, "外壁前 v1.4 矩形版"
swApp.Visible = True

If Dir(SAVE_FOLDER, vbDirectory) = "" Then
MsgBox "找不到資料夾 " & SAVE_FOLDER, vbExclamation, "外壁前 v1.4 矩形版"
Exit Sub
End If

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
    Set swModel = swApp.NewDocument(sTemplate, 0, 0, 0)
End If
If swModel Is Nothing Then
    On Error Resume Next
    Set swModel = swApp.ActiveDoc
    On Error GoTo 0
    If Not swModel Is Nothing Then
        If swModel.GetType <> 1 Then Set swModel = Nothing
    End If
End If
If swModel Is Nothing Then
    MsgBox "開新零件失敗.範本:" & sTemplate & vbCrLf & "試過:" & sTried, vbCritical, "外壁前 v1.4 矩形版"
    Exit Sub
End If
Set swSketchMgr = swModel.SketchManager
Set swFeatMgr = swModel.FeatureManager

' --- 特徵 1:主體矩形 + 6 風槽孔 (底板做法,已證實能用) ---
If Not SelectPlane("前") Then Exit Sub
swSketchMgr.InsertSketch True
Call DrawSketchMain
swSketchMgr.InsertSketch True
If Not DoExtrude("草圖1", 0.001, False, "Pad_OuterFront_Main") Then
MsgBox "特徵 1 拉伸失敗(主體矩形+風槽孔).請把這個訊息貼回來.", vbCritical, "外壁前 v1.4 矩形版"
Exit Sub
End If
swModel.ForceRebuild3 True
dVolMm3 = GetVolumeMm3()
If dVolMm3 > 0 Then
    dErrPct = Abs(dVolMm3 - EXPECTED_VOL1_MM3) / EXPECTED_VOL1_MM3 * 100#
    If dErrPct > 1# Then
    MsgBox "特徵 1 體積不對.實測:" & Format(dVolMm3, "0.0") & " 預期:" & Format(EXPECTED_VOL1_MM3, "0.0") & " 誤差:" & Format(dErrPct, "0.00") & "%", vbExclamation, "外壁前 v1.4 矩形版"
    Exit Sub
    End If
End If

' --- 特徵 2:頂條 + 底腳 + 凸榫, 12 個矩形, 合併成同一實體 ---
If Not SelectPlane("前") Then Exit Sub
swSketchMgr.InsertSketch True
Call DrawSketchDetails
swSketchMgr.InsertSketch True
If Not DoExtrude("草圖2", 0.001, True, "Pad_OuterFront_Details") Then
MsgBox "特徵 2 拉伸失敗(頂條+底腳+凸榫,合併).請把這個訊息貼回來.", vbCritical, "外壁前 v1.4 矩形版"
Exit Sub
End If
swModel.ForceRebuild3 True

' --- 體積與實體數檢查 ---
dVolMm3 = GetVolumeMm3()
lBodies = GetBodyCount()
Dim bVolUnknown As Boolean
bVolUnknown = False
If dVolMm3 <= 0 Then
bVolUnknown = True
dVolMm3 = EXPECTED_VOL_MM3
dErrPct = 0#
Else
dErrPct = Abs(dVolMm3 - EXPECTED_VOL_MM3) / EXPECTED_VOL_MM3 * 100#
If dErrPct > 1# Then
MsgBox "總體積不對,請先不要用這個零件." & vbCrLf & _
"實測體積: " & Format(dVolMm3, "0.0") & " mm3" & vbCrLf & _
"預期體積: " & Format(EXPECTED_VOL_MM3, "0.0") & " mm3" & vbCrLf & _
"誤差: " & Format(dErrPct, "0.00") & " % (允許 1%)" & vbCrLf & _
"實體數: " & CStr(lBodies), _
vbExclamation, "外壁前 v1.4 矩形版 - 體積警告"
Exit Sub
End If
End If
If lBodies <> 1 Then
MsgBox "體積對了,但實體數是 " & CStr(lBodies) & " 個,不是 1 個(合併沒成功)." & vbCrLf & _
"檔案還是會存,但請把這個訊息貼回來,我再加合併步驟.", vbExclamation, "外壁前 v1.4 矩形版 - 實體數警告"
End If

' --- 存檔 ---
Dim lErr As Long
lErr = swModel.SaveAs3(SAVE_PATH, 0, 1)
If lErr <> 0 Then
MsgBox "存檔失敗,錯誤碼: " & CStr(lErr) & vbCrLf & "路徑: " & SAVE_PATH, vbCritical, "外壁前 v1.4 矩形版"
Exit Sub
End If

If bVolUnknown Then
    sMsg = "成功!外壁前 v1.4 已生出(矩形版)." & vbCrLf & vbCrLf & _
    "存檔位置: " & SAVE_PATH & vbCrLf & _
    "體積:巨集自動量測失敗,請手動到 評估 > 質量性質 確認,應為 32412.0 mm3." & vbCrLf & _
    "實體數: " & CStr(lBodies) & " (應為 1)" & vbCrLf & vbCrLf & _
    "請檢查:特徵樹應有 2 個草圖 + 2 個 Boss-Extrude,雙擊草圖可改尺寸,雙擊拉伸可改厚度(目前 1 mm)."
Else
sMsg = "成功!外壁前 v1.4 已生出(矩形版)." & vbCrLf & vbCrLf & _
"存檔位置: " & SAVE_PATH & vbCrLf & _
"體積: " & Format(dVolMm3, "0.0") & " mm3 (預期 32412.0 mm3,誤差 " & Format(dErrPct, "0.00") & "%)" & vbCrLf & _
"實體數: " & CStr(lBodies) & " (應為 1)" & vbCrLf & vbCrLf & _
"請檢查:特徵樹應有 2 個草圖 + 2 個 Boss-Extrude,雙擊草圖可改尺寸,雙擊拉伸可改厚度(目前 1 mm)."
End If
MsgBox sMsg, vbInformation, "外壁前 v1.4 矩形版 - 成功"
End Sub

' 選基準面:前基準面 / Front Plane / 前基准面
Private Function SelectPlane(ByVal sWhich As String) As Boolean
Dim aPlanes(0 To 2) As String
If sWhich = "前" Then
    aPlanes(0) = "前基準面"
    aPlanes(1) = "Front Plane"
    aPlanes(2) = "前基准面"
Else
    aPlanes(0) = "上基準面"
    aPlanes(1) = "Top Plane"
    aPlanes(2) = "上基准面"
End If
Dim k As Integer
Dim bOK As Boolean
bOK = False
For k = 0 To 2
    bOK = swModel.Extension.SelectByID2(aPlanes(k), "PLANE", 0, 0, 0, False, 0, Nothing, 0)
    If bOK Then Exit For
Next k
If Not bOK Then MsgBox "選不到基準面,請檢查零件範本.", vbCritical, "外壁前 v1.4 矩形版"
SelectPlane = bOK
End Function

Private Function Mm(ByVal dMm As Double) As Double
Mm = dMm / 1000#
End Function

Private Sub DrawRect(ByVal x1 As Double, ByVal y1 As Double, _
ByVal x2 As Double, ByVal y2 As Double)
swSketchMgr.CreateLine Mm(x1), Mm(y1), 0, Mm(x2), Mm(y1), 0
swSketchMgr.CreateLine Mm(x2), Mm(y1), 0, Mm(x2), Mm(y2), 0
swSketchMgr.CreateLine Mm(x2), Mm(y2), 0, Mm(x1), Mm(y2), 0
swSketchMgr.CreateLine Mm(x1), Mm(y2), 0, Mm(x1), Mm(y1), 0
End Sub

' 草圖 1:主體矩形 X -94..94, Y 11..173 + 6 個一次風槽 20x6 (Y 15..21)
Private Sub DrawSketchMain()
Call DrawRect(-94#, 11#, 94#, 173#)
Call DrawRect(-80#, 15#, -60#, 21#)
Call DrawRect(-50#, 15#, -30#, 21#)
Call DrawRect(-20#, 15#, 0#, 21#)
Call DrawRect(10#, 15#, 30#, 21#)
Call DrawRect(40#, 15#, 60#, 21#)
Call DrawRect(70#, 15#, 90#, 21#)
End Sub

' 草圖 2:頂條 3 個 + 底腳 3 個 + 側邊凸榫 6 個,共 12 個矩形
Private Sub DrawSketchDetails()
' 頂條 (Y 173..183, 留 2 個 2.2 寬頂槽)
Call DrawRect(-94#, 173#, -41.1#, 183#)
Call DrawRect(-38.9#, 173#, 38.9#, 183#)
Call DrawRect(41.1#, 173#, 94#, 183#)
' 底腳 (Y 0..11, 20 寬)
Call DrawRect(-70#, 0#, -50#, 11#)
Call DrawRect(-10#, 0#, 10#, 11#)
Call DrawRect(50#, 0#, 70#, 11#)
' 側邊凸榫右 (X 94..95)
Call DrawRect(94#, 12#, 95#, 42#)
Call DrawRect(94#, 72#, 95#, 102#)
Call DrawRect(94#, 132#, 95#, 162#)
' 側邊凸榫左 (X -95..-94)
Call DrawRect(-95#, 12#, -94#, 42#)
Call DrawRect(-95#, 72#, -94#, 102#)
Call DrawRect(-95#, 132#, -94#, 162#)
End Sub

' 拉伸:先選草圖,再試寫法 A (23 參數),不行再試寫法 C (20 參數).
' bMerge=True 時第 16 個參數改成 True,與現有實體合併成同一個.
Private Function DoExtrude(ByVal sSketch As String, ByVal dDepthM As Double, ByVal bMerge As Boolean, ByVal sFeatName As String) As Boolean
Dim swFeat As Object
Dim bSel As Boolean
Dim sAlt As String
If sSketch = "草圖1" Then sAlt = "Sketch1" Else sAlt = "Sketch2"
bSel = False
swModel.ClearSelection2 True
bSel = swModel.Extension.SelectByID2(sSketch, "SKETCH", 0, 0, 0, False, 0, Nothing, 0)
If Not bSel Then
    swModel.ClearSelection2 True
    bSel = swModel.Extension.SelectByID2(sAlt, "SKETCH", 0, 0, 0, False, 0, Nothing, 0)
End If
If Not bSel Then
    MsgBox "拉伸前選不到草圖 " & sSketch & ",請檢查特徵樹裡的草圖名稱.", vbCritical, "外壁前 v1.4 矩形版"
    DoExtrude = False
    Exit Function
End If
' 寫法 A:23 參數 FeatureExtrusion2
On Error Resume Next
If bMerge Then
Set swFeat = swFeatMgr.FeatureExtrusion2(True, False, False, 0, 0, dDepthM, dDepthM, False, False, False, False, 0, 0, False, False, True, False, True, True, True, 0, 0, False)
Else
Set swFeat = swFeatMgr.FeatureExtrusion2(True, False, False, 0, 0, dDepthM, dDepthM, False, False, False, False, 0, 0, False, False, False, False, True, True, True, 0, 0, False)
End If
On Error GoTo 0
If Not swFeat Is Nothing Then GoTo ExtrudeOK
' 寫法 C:20 參數 FeatureExtrusion2
On Error Resume Next
If bMerge Then
Set swFeat = swFeatMgr.FeatureExtrusion2(True, False, False, 0, 0, dDepthM, 0, False, False, False, False, 0, 0, False, False, True, False, 0, 0, False)
Else
Set swFeat = swFeatMgr.FeatureExtrusion2(True, False, False, 0, 0, dDepthM, 0, False, False, False, False, 0, 0, False, False, False, False, 0, 0, False)
End If
On Error GoTo 0
If Not swFeat Is Nothing Then GoTo ExtrudeOK
DoExtrude = False
Exit Function
ExtrudeOK:
On Error Resume Next
swFeat.Name = sFeatName
On Error GoTo 0
DoExtrude = True
End Function

Private Function GetVolumeMm3() As Double
Dim swMass As Object
Dim dVol As Double
dVol = 0#
On Error Resume Next
Set swMass = swModel.Extension.CreateMassProperty
If Not swMass Is Nothing Then dVol = swMass.Volume * 1000000000#
On Error GoTo 0
If dVol <= 0 Then
    Dim vBodies As Variant
    Dim oBody As Object
    On Error Resume Next
    vBodies = swModel.GetBodies2(0, True)
    If Not IsEmpty(vBodies) Then
        Dim i As Integer
        For i = LBound(vBodies) To UBound(vBodies)
            Set oBody = vBodies(i)
            dVol = dVol + oBody.GetVolume() * 1000000000#
        Next i
    End If
    On Error GoTo 0
End If
GetVolumeMm3 = dVol
End Function

Private Function GetBodyCount() As Long
Dim vBodies As Variant
Dim lCount As Long
lCount = 0
On Error Resume Next
vBodies = swModel.GetBodies2(0, True)
If Not IsEmpty(vBodies) Then lCount = UBound(vBodies) - LBound(vBodies) + 1
On Error GoTo 0
GetBodyCount = lCount
End Function
