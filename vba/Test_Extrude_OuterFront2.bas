Option Explicit
' ============================================================================
' 診斷巨集 2:外壁前草圖分段測試 (Test_Extrude_OuterFront2)
' ----------------------------------------------------------------------------
' 診斷 1 的結果:前基準面簡單矩形,寫法 A 成功.
' 所以問題不在基準面、不在選取、不在草圖退出,剩下的是外壁前草圖本身.
' 本巨集開兩個新零件,各只試寫法 A (23 參數 Extrusion2):
'   測試 1:完整外壁前草圖 (48 段外框 + 6 個風槽)
'   測試 2:只有 48 段外框,不畫 6 個風槽
' 結果請把兩個測試的成功/失敗逐字貼回來.不存檔,測完可直接關掉不要存.
' ============================================================================
Dim swApp As Object
Dim swModel As Object
Dim swSketchMgr As Object
Dim swFeatMgr As Object

Sub main()
Dim sTemplate As String
Dim bOK As Boolean
Dim sReport As String

On Error Resume Next
Set swApp = Application.SldWorks
If swApp Is Nothing Then Set swApp = CreateObject("SldWorks.Application")
On Error GoTo 0
If swApp Is Nothing Then
MsgBox "找不到 SolidWorks,請先開啟 SolidWorks 2021.", vbCritical, "外壁前草圖分段測試"
Exit Sub
End If
swApp.Visible = True
sTemplate = ""
On Error Resume Next
sTemplate = swApp.GetUserPreferenceStringValue(8)
On Error GoTo 0
If Dir(sTemplate) = "" Then sTemplate = "C:\ProgramData\SolidWorks\SOLIDWORKS 2021\templates\零件.prtdot"

' --- 測試 1:完整草圖 ---
If Not OpenNewPart(sTemplate) Then Exit Sub
If Not SelectFrontPlane() Then Exit Sub
swSketchMgr.InsertSketch True
Call DrawOuterFrontSketch
swSketchMgr.InsertSketch True
If TryExtrudeA() Then
    sReport = "測試 1 (完整草圖 外框+6 風槽):成功" & vbCrLf
Else
    sReport = "測試 1 (完整草圖 外框+6 風槽):失敗" & vbCrLf
End If

' --- 測試 2:只有外框 ---
If Not OpenNewPart(sTemplate) Then
    MsgBox sReport, vbInformation, "外壁前草圖分段測試 - 結果"
    Exit Sub
End If
If Not SelectFrontPlane() Then
    MsgBox sReport, vbInformation, "外壁前草圖分段測試 - 結果"
    Exit Sub
End If
swSketchMgr.InsertSketch True
Call DrawOuterFrontOutlineOnly
swSketchMgr.InsertSketch True
If TryExtrudeA() Then
    sReport = sReport & "測試 2 (只有外框,不畫風槽):成功"
Else
    sReport = sReport & "測試 2 (只有外框,不畫風槽):失敗"
End If
MsgBox sReport, vbInformation, "外壁前草圖分段測試 - 結果"
End Sub

Private Function OpenNewPart(ByVal sTemplate As String) As Boolean
Set swModel = swApp.NewDocument(sTemplate, 0, 0, 0)
If swModel Is Nothing Then
MsgBox "開新零件失敗.", vbCritical, "外壁前草圖分段測試"
OpenNewPart = False
Exit Function
End If
Set swSketchMgr = swModel.SketchManager
Set swFeatMgr = swModel.FeatureManager
OpenNewPart = True
End Function

Private Function SelectFrontPlane() As Boolean
Dim aPlanes(0 To 2) As String
aPlanes(0) = "前基準面"
aPlanes(1) = "Front Plane"
aPlanes(2) = "前基准面"
Dim k As Integer
Dim bOK As Boolean
bOK = False
For k = 0 To 2
    bOK = swModel.Extension.SelectByID2(aPlanes(k), "PLANE", 0, 0, 0, False, 0, Nothing, 0)
    If bOK Then Exit For
Next k
If Not bOK Then MsgBox "選不到前基準面.", vbCritical, "外壁前草圖分段測試"
SelectFrontPlane = bOK
End Function

' 只試寫法 A (23 參數 Extrusion2,診斷 1 證明它在前基準面能用)
Private Function TryExtrudeA() As Boolean
Dim swFeat As Object
Dim bSel As Boolean
Dim aSk(0 To 1) As String
aSk(0) = "草圖1"
aSk(1) = "Sketch1"
bSel = False
Dim m As Integer
For m = 0 To 1
    swModel.ClearSelection2 True
    bSel = swModel.Extension.SelectByID2(aSk(m), "SKETCH", 0, 0, 0, False, 0, Nothing, 0)
    If bSel Then Exit For
Next m
If Not bSel Then
TryExtrudeA = False
Exit Function
End If
On Error Resume Next
Set swFeat = swFeatMgr.FeatureExtrusion2(True, False, False, 0, 0, 0.001, 0.001, False, False, False, False, 0, 0, False, False, False, False, True, True, True, 0, 0, False)
On Error GoTo 0
TryExtrudeA = Not swFeat Is Nothing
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

Private Sub DrawOuterFrontSketch()
' 草圖內容: 1 個多邊形輪廓, 6 個矩形切口, 0 個圓孔
' 座標為 SolidWorks 草圖座標 (mm),已由 FreeCAD local 座標換算:
'   草圖 X = local X - 95#, 草圖 Y = local Y + (0#)
' --- 多邊形輪廓 (48 點,閉合) ---
swSketchMgr.CreateLine Mm(-94#), Mm(11#), 0, Mm(-70#), Mm(11#), 0
swSketchMgr.CreateLine Mm(-70#), Mm(11#), 0, Mm(-70#), Mm(0#), 0
swSketchMgr.CreateLine Mm(-70#), Mm(0#), 0, Mm(-50#), Mm(0#), 0
swSketchMgr.CreateLine Mm(-50#), Mm(0#), 0, Mm(-50#), Mm(11#), 0
swSketchMgr.CreateLine Mm(-50#), Mm(11#), 0, Mm(-10#), Mm(11#), 0
swSketchMgr.CreateLine Mm(-10#), Mm(11#), 0, Mm(-10#), Mm(0#), 0
swSketchMgr.CreateLine Mm(-10#), Mm(0#), 0, Mm(10#), Mm(0#), 0
swSketchMgr.CreateLine Mm(10#), Mm(0#), 0, Mm(10#), Mm(11#), 0
swSketchMgr.CreateLine Mm(10#), Mm(11#), 0, Mm(50#), Mm(11#), 0
swSketchMgr.CreateLine Mm(50#), Mm(11#), 0, Mm(50#), Mm(0#), 0
swSketchMgr.CreateLine Mm(50#), Mm(0#), 0, Mm(70#), Mm(0#), 0
swSketchMgr.CreateLine Mm(70#), Mm(0#), 0, Mm(70#), Mm(11#), 0
swSketchMgr.CreateLine Mm(70#), Mm(11#), 0, Mm(94#), Mm(11#), 0
swSketchMgr.CreateLine Mm(94#), Mm(11#), 0, Mm(94#), Mm(12#), 0
swSketchMgr.CreateLine Mm(94#), Mm(12#), 0, Mm(95#), Mm(12#), 0
swSketchMgr.CreateLine Mm(95#), Mm(12#), 0, Mm(95#), Mm(42#), 0
swSketchMgr.CreateLine Mm(95#), Mm(42#), 0, Mm(94#), Mm(42#), 0
swSketchMgr.CreateLine Mm(94#), Mm(42#), 0, Mm(94#), Mm(72#), 0
swSketchMgr.CreateLine Mm(94#), Mm(72#), 0, Mm(95#), Mm(72#), 0
swSketchMgr.CreateLine Mm(95#), Mm(72#), 0, Mm(95#), Mm(102#), 0
swSketchMgr.CreateLine Mm(95#), Mm(102#), 0, Mm(94#), Mm(102#), 0
swSketchMgr.CreateLine Mm(94#), Mm(102#), 0, Mm(94#), Mm(132#), 0
swSketchMgr.CreateLine Mm(94#), Mm(132#), 0, Mm(95#), Mm(132#), 0
swSketchMgr.CreateLine Mm(95#), Mm(132#), 0, Mm(95#), Mm(162#), 0
swSketchMgr.CreateLine Mm(95#), Mm(162#), 0, Mm(94#), Mm(162#), 0
swSketchMgr.CreateLine Mm(94#), Mm(162#), 0, Mm(94#), Mm(183#), 0
swSketchMgr.CreateLine Mm(94#), Mm(183#), 0, Mm(41.1), Mm(183#), 0
swSketchMgr.CreateLine Mm(41.1), Mm(183#), 0, Mm(41.1), Mm(173#), 0
swSketchMgr.CreateLine Mm(41.1), Mm(173#), 0, Mm(38.9), Mm(173#), 0
swSketchMgr.CreateLine Mm(38.9), Mm(173#), 0, Mm(38.9), Mm(183#), 0
swSketchMgr.CreateLine Mm(38.9), Mm(183#), 0, Mm(-38.9), Mm(183#), 0
swSketchMgr.CreateLine Mm(-38.9), Mm(183#), 0, Mm(-38.9), Mm(173#), 0
swSketchMgr.CreateLine Mm(-38.9), Mm(173#), 0, Mm(-41.1), Mm(173#), 0
swSketchMgr.CreateLine Mm(-41.1), Mm(173#), 0, Mm(-41.1), Mm(183#), 0
swSketchMgr.CreateLine Mm(-41.1), Mm(183#), 0, Mm(-94#), Mm(183#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(183#), 0, Mm(-94#), Mm(162#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(162#), 0, Mm(-95#), Mm(162#), 0
swSketchMgr.CreateLine Mm(-95#), Mm(162#), 0, Mm(-95#), Mm(132#), 0
swSketchMgr.CreateLine Mm(-95#), Mm(132#), 0, Mm(-94#), Mm(132#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(132#), 0, Mm(-94#), Mm(102#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(102#), 0, Mm(-95#), Mm(102#), 0
swSketchMgr.CreateLine Mm(-95#), Mm(102#), 0, Mm(-95#), Mm(72#), 0
swSketchMgr.CreateLine Mm(-95#), Mm(72#), 0, Mm(-94#), Mm(72#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(72#), 0, Mm(-94#), Mm(42#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(42#), 0, Mm(-95#), Mm(42#), 0
swSketchMgr.CreateLine Mm(-95#), Mm(42#), 0, Mm(-95#), Mm(12#), 0
swSketchMgr.CreateLine Mm(-95#), Mm(12#), 0, Mm(-94#), Mm(12#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(12#), 0, Mm(-94#), Mm(11#), 0
Call DrawRect(-80#, 15#, -60#, 21#)
Call DrawRect(-50#, 15#, -30#, 21#)
Call DrawRect(-20#, 15#, 0#, 21#)
Call DrawRect(10#, 15#, 30#, 21#)
Call DrawRect(40#, 15#, 60#, 21#)
Call DrawRect(70#, 15#, 90#, 21#)
End Sub
Private Sub DrawOuterFrontOutlineOnly()
' 草圖內容: 1 個多邊形輪廓, 6 個矩形切口, 0 個圓孔
' 座標為 SolidWorks 草圖座標 (mm),已由 FreeCAD local 座標換算:
'   草圖 X = local X - 95#, 草圖 Y = local Y + (0#)
' --- 多邊形輪廓 (48 點,閉合) ---
swSketchMgr.CreateLine Mm(-94#), Mm(11#), 0, Mm(-70#), Mm(11#), 0
swSketchMgr.CreateLine Mm(-70#), Mm(11#), 0, Mm(-70#), Mm(0#), 0
swSketchMgr.CreateLine Mm(-70#), Mm(0#), 0, Mm(-50#), Mm(0#), 0
swSketchMgr.CreateLine Mm(-50#), Mm(0#), 0, Mm(-50#), Mm(11#), 0
swSketchMgr.CreateLine Mm(-50#), Mm(11#), 0, Mm(-10#), Mm(11#), 0
swSketchMgr.CreateLine Mm(-10#), Mm(11#), 0, Mm(-10#), Mm(0#), 0
swSketchMgr.CreateLine Mm(-10#), Mm(0#), 0, Mm(10#), Mm(0#), 0
swSketchMgr.CreateLine Mm(10#), Mm(0#), 0, Mm(10#), Mm(11#), 0
swSketchMgr.CreateLine Mm(10#), Mm(11#), 0, Mm(50#), Mm(11#), 0
swSketchMgr.CreateLine Mm(50#), Mm(11#), 0, Mm(50#), Mm(0#), 0
swSketchMgr.CreateLine Mm(50#), Mm(0#), 0, Mm(70#), Mm(0#), 0
swSketchMgr.CreateLine Mm(70#), Mm(0#), 0, Mm(70#), Mm(11#), 0
swSketchMgr.CreateLine Mm(70#), Mm(11#), 0, Mm(94#), Mm(11#), 0
swSketchMgr.CreateLine Mm(94#), Mm(11#), 0, Mm(94#), Mm(12#), 0
swSketchMgr.CreateLine Mm(94#), Mm(12#), 0, Mm(95#), Mm(12#), 0
swSketchMgr.CreateLine Mm(95#), Mm(12#), 0, Mm(95#), Mm(42#), 0
swSketchMgr.CreateLine Mm(95#), Mm(42#), 0, Mm(94#), Mm(42#), 0
swSketchMgr.CreateLine Mm(94#), Mm(42#), 0, Mm(94#), Mm(72#), 0
swSketchMgr.CreateLine Mm(94#), Mm(72#), 0, Mm(95#), Mm(72#), 0
swSketchMgr.CreateLine Mm(95#), Mm(72#), 0, Mm(95#), Mm(102#), 0
swSketchMgr.CreateLine Mm(95#), Mm(102#), 0, Mm(94#), Mm(102#), 0
swSketchMgr.CreateLine Mm(94#), Mm(102#), 0, Mm(94#), Mm(132#), 0
swSketchMgr.CreateLine Mm(94#), Mm(132#), 0, Mm(95#), Mm(132#), 0
swSketchMgr.CreateLine Mm(95#), Mm(132#), 0, Mm(95#), Mm(162#), 0
swSketchMgr.CreateLine Mm(95#), Mm(162#), 0, Mm(94#), Mm(162#), 0
swSketchMgr.CreateLine Mm(94#), Mm(162#), 0, Mm(94#), Mm(183#), 0
swSketchMgr.CreateLine Mm(94#), Mm(183#), 0, Mm(41.1), Mm(183#), 0
swSketchMgr.CreateLine Mm(41.1), Mm(183#), 0, Mm(41.1), Mm(173#), 0
swSketchMgr.CreateLine Mm(41.1), Mm(173#), 0, Mm(38.9), Mm(173#), 0
swSketchMgr.CreateLine Mm(38.9), Mm(173#), 0, Mm(38.9), Mm(183#), 0
swSketchMgr.CreateLine Mm(38.9), Mm(183#), 0, Mm(-38.9), Mm(183#), 0
swSketchMgr.CreateLine Mm(-38.9), Mm(183#), 0, Mm(-38.9), Mm(173#), 0
swSketchMgr.CreateLine Mm(-38.9), Mm(173#), 0, Mm(-41.1), Mm(173#), 0
swSketchMgr.CreateLine Mm(-41.1), Mm(173#), 0, Mm(-41.1), Mm(183#), 0
swSketchMgr.CreateLine Mm(-41.1), Mm(183#), 0, Mm(-94#), Mm(183#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(183#), 0, Mm(-94#), Mm(162#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(162#), 0, Mm(-95#), Mm(162#), 0
swSketchMgr.CreateLine Mm(-95#), Mm(162#), 0, Mm(-95#), Mm(132#), 0
swSketchMgr.CreateLine Mm(-95#), Mm(132#), 0, Mm(-94#), Mm(132#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(132#), 0, Mm(-94#), Mm(102#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(102#), 0, Mm(-95#), Mm(102#), 0
swSketchMgr.CreateLine Mm(-95#), Mm(102#), 0, Mm(-95#), Mm(72#), 0
swSketchMgr.CreateLine Mm(-95#), Mm(72#), 0, Mm(-94#), Mm(72#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(72#), 0, Mm(-94#), Mm(42#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(42#), 0, Mm(-95#), Mm(42#), 0
swSketchMgr.CreateLine Mm(-95#), Mm(42#), 0, Mm(-95#), Mm(12#), 0
swSketchMgr.CreateLine Mm(-95#), Mm(12#), 0, Mm(-94#), Mm(12#), 0
swSketchMgr.CreateLine Mm(-94#), Mm(12#), 0, Mm(-94#), Mm(11#), 0
End Sub
