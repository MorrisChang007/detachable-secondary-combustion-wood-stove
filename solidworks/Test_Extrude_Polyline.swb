Option Explicit
' ============================================================================
' 診斷巨集 3:外壁前外框改畫成一條多段線 (Test_Extrude_Polyline)
' ----------------------------------------------------------------------------
' 診斷 2 的結果:完整草圖失敗、只有外框也失敗.
' 剩下最可能的差別:外框是 48 條分開的線,沒有重合拘束,
' API 可能認不出它是閉合輪廓(手動拉伸是介面自己找輪廓,所以行).
' 本巨集把外框改畫成一條閉合多段線 CreatePolyline(一個圖元,天生閉合),
' 6 個風槽仍用矩形,都只試寫法 A:
'   測試 1:多段線外框 + 6 個風槽
'   測試 2 (測試 1 失敗才跑):多段線外框,不畫風槽
' 結果請把選取和拉伸分開貼回來.不存檔,測完可直接關掉不要存.
' ============================================================================
Dim swApp As Object
Dim swModel As Object
Dim swSketchMgr As Object
Dim swFeatMgr As Object

Sub main()
Dim sTemplate As String
Dim sReport As String
Dim bSel As Boolean
Dim bExt As Boolean

On Error Resume Next
Set swApp = Application.SldWorks
If swApp Is Nothing Then Set swApp = CreateObject("SldWorks.Application")
On Error GoTo 0
If swApp Is Nothing Then
MsgBox "找不到 SolidWorks,請先開啟 SolidWorks 2021.", vbCritical, "多段線測試"
Exit Sub
End If
swApp.Visible = True
MsgBox "多段線測試開始:先開新零件,畫多段線外框.", vbInformation, "多段線測試"
sTemplate = ""
On Error Resume Next
sTemplate = swApp.GetUserPreferenceStringValue(8)
On Error GoTo 0
If Dir(sTemplate) = "" Then sTemplate = "C:\ProgramData\SolidWorks\SOLIDWORKS 2021\templates\零件.prtdot"

' --- 測試 1:多段線外框 + 風槽 ---
If Not OpenNewPart(sTemplate) Then Exit Sub
If Not SelectFrontPlane() Then Exit Sub
swSketchMgr.InsertSketch True
If Not DrawPolylineOutline() Then
    MsgBox "測試 1 停止:多段線沒建立,不繼續拉伸.", vbCritical, "多段線測試"
    Exit Sub
End If
Call DrawRect(-80#, 15#, -60#, 21#)
Call DrawRect(-50#, 15#, -30#, 21#)
Call DrawRect(-20#, 15#, 0#, 21#)
Call DrawRect(10#, 15#, 30#, 21#)
Call DrawRect(40#, 15#, 60#, 21#)
Call DrawRect(70#, 15#, 90#, 21#)
swSketchMgr.InsertSketch True
bSel = SelectSketch()
bExt = False
If bSel Then bExt = TryExtrudeA()
sReport = "測試 1 (多段線外框+6 風槽):選取=" & IIf(bSel, "成功", "失敗") & ",拉伸=" & IIf(bExt, "成功", "失敗") & vbCrLf
If bExt Then
    MsgBox sReport, vbInformation, "多段線測試 - 結果"
    Exit Sub
End If

' --- 測試 2:多段線外框,不畫風槽 ---
If Not OpenNewPart(sTemplate) Then
    MsgBox sReport, vbInformation, "多段線測試 - 結果"
    Exit Sub
End If
If Not SelectFrontPlane() Then
    MsgBox sReport, vbInformation, "多段線測試 - 結果"
    Exit Sub
End If
swSketchMgr.InsertSketch True
If Not DrawPolylineOutline() Then
    MsgBox "測試 2 停止:多段線沒建立,不繼續拉伸.", vbCritical, "多段線測試"
    Exit Sub
End If
swSketchMgr.InsertSketch True
bSel = SelectSketch()
bExt = False
If bSel Then bExt = TryExtrudeA()
sReport = sReport & "測試 2 (多段線外框,不畫風槽):選取=" & IIf(bSel, "成功", "失敗") & ",拉伸=" & IIf(bExt, "成功", "失敗")
MsgBox sReport, vbInformation, "多段線測試 - 結果"
End Sub

Private Function OpenNewPart(ByVal sTemplate As String) As Boolean
Set swModel = swApp.NewDocument(sTemplate, 0, 0, 0)
If swModel Is Nothing Then
MsgBox "開新零件失敗.", vbCritical, "多段線測試"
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
If Not bOK Then MsgBox "選不到前基準面.", vbCritical, "多段線測試"
SelectFrontPlane = bOK
End Function

Private Function SelectSketch() As Boolean
Dim aSk(0 To 1) As String
aSk(0) = "草圖1"
aSk(1) = "Sketch1"
Dim m As Integer
SelectSketch = False
For m = 0 To 1
    swModel.ClearSelection2 True
    SelectSketch = swModel.Extension.SelectByID2(aSk(m), "SKETCH", 0, 0, 0, False, 0, Nothing, 0)
    If SelectSketch Then Exit For
Next m
End Function

Private Function TryExtrudeA() As Boolean
Dim swFeat As Object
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

' 外框 48 點,用一條閉合多段線畫 (CreatePolyline,一個圖元)
Private Function DrawPolylineOutline() As Boolean
' 2026-12-11 修正2:上一版切字串時,換行處的逗號掉了,144 個數變成 142 個,
' Split 後迴圈讀到 aParts(142) 就「陣列索引超出範圍」(執行階段錯誤 9).
' 這版每行 48 個數,行尾自帶逗號,並先檢查 Split 出來的個數是 144 才繼續.
Dim sPts As String
sPts = "-94,11,0,-70,11,0,-70,0,0,-50,0,0,-50,11,0,-10,11,0,-10,0,0,10,0,0,10,11,0,50,11,0,50,0,0,70,0,0,70,11,0,94,11,0,94,12,0,95,12,0," & _
       "95,42,0,94,42,0,94,72,0,95,72,0,95,102,0,94,102,0,94,132,0,95,132,0,95,162,0,94,162,0,94,183,0,41.1,183,0,41.1,173,0,38.9,173,0,38.9,183,0,-38.9,183,0," & _
       "-38.9,173,0,-41.1,173,0,-41.1,183,0,-94,183,0,-94,162,0,-95,162,0,-95,132,0,-94,132,0,-94,102,0,-95,102,0,-95,72,0,-94,72,0,-94,42,0,-95,42,0,-95,12,0,-94,12,0"
Dim aParts As Variant
aParts = Split(sPts, ",")
If UBound(aParts) <> 143 Then
    MsgBox "座標個數不對:Split 出 " & CStr(UBound(aParts) + 1) & " 個,應為 144 個.請把這個訊息貼回來.", vbCritical, "多段線測試"
    DrawPolylineOutline = False
    Exit Function
End If
Dim vPts(0 To 143) As Double
Dim i As Integer
For i = 0 To 143
    vPts(i) = Mm(CDbl(aParts(i)))
Next i
Dim oPoly As Object
On Error Resume Next
Set oPoly = swSketchMgr.CreatePolyline(vPts, True)
On Error GoTo 0
If oPoly Is Nothing Then
    MsgBox "多段線建立失敗(CreatePolyline 回傳 Nothing),請把這個訊息貼回來.", vbCritical, "多段線測試"
    DrawPolylineOutline = False
    Exit Function
End If
DrawPolylineOutline = True
End Function
