Option Explicit
' ============================================================================
' 診斷巨集:前基準面拉伸測試 (Test_Extrude_Front)
' ----------------------------------------------------------------------------
' 目的:找出外壁前拉伸失敗的原因,一次只測一個變數.
' 測試:在前基準面畫一個簡單 100x50 矩形,退出草圖,選取草圖,
'      逐一試拉伸寫法 A/B/C/D,每種寫法成功或失敗都會跳訊息.
' 結果請把四個訊息(選取、ActiveSketch、A、B、C、D)逐字貼回來.
' 不存檔、不動任何零件,測完可直接關掉不要存.
' ============================================================================
Dim swApp As Object
Dim swModel As Object
Dim swSketchMgr As Object
Dim swFeatMgr As Object

Sub main()
Dim sTemplate As String
Dim sTried As String
Dim bOK As Boolean
Dim bSel As Boolean
Dim sReport As String

On Error Resume Next
Set swApp = Application.SldWorks
If swApp Is Nothing Then Set swApp = CreateObject("SldWorks.Application")
On Error GoTo 0
If swApp Is Nothing Then
MsgBox "找不到 SolidWorks,請先開啟 SolidWorks 2021.", vbCritical, "前基準面拉伸測試"
Exit Sub
End If
MsgBox "診斷開始:前基準面畫 100x50 矩形,逐一試拉伸寫法.", vbInformation, "前基準面拉伸測試"
swApp.Visible = True

' --- 問 SolidWorks 要零件範本 ---
sTemplate = ""
On Error Resume Next
sTemplate = swApp.GetUserPreferenceStringValue(8)
On Error GoTo 0
If Dir(sTemplate) = "" Then
    sTemplate = "C:\ProgramData\SolidWorks\SOLIDWORKS 2021\templates\零件.prtdot"
End If
Set swModel = swApp.NewDocument(sTemplate, 0, 0, 0)
If swModel Is Nothing Then
    MsgBox "開新零件失敗,範本:" & sTemplate, vbCritical, "前基準面拉伸測試"
    Exit Sub
End If
Set swSketchMgr = swModel.SketchManager
Set swFeatMgr = swModel.FeatureManager

' --- 選前基準面,畫 100x50 矩形 ---
Dim aPlanes(0 To 2) As String
aPlanes(0) = "前基準面"
aPlanes(1) = "Front Plane"
aPlanes(2) = "前基准面"
Dim k As Integer
bOK = False
For k = 0 To 2
    bOK = swModel.Extension.SelectByID2(aPlanes(k), "PLANE", 0, 0, 0, False, 0, Nothing, 0)
    If bOK Then Exit For
Next k
If Not bOK Then
MsgBox "選不到前基準面.", vbCritical, "前基準面拉伸測試"
Exit Sub
End If
swSketchMgr.InsertSketch True
' 矩形: X -50..50, Y 0..50 (mm 轉 m)
swSketchMgr.CreateLine -0.05, 0, 0, 0.05, 0, 0
swSketchMgr.CreateLine 0.05, 0, 0, 0.05, 0.05, 0
swSketchMgr.CreateLine 0.05, 0.05, 0, -0.05, 0.05, 0
swSketchMgr.CreateLine -0.05, 0.05, 0, -0.05, 0, 0
swSketchMgr.InsertSketch True

' --- 檢查草圖是否真的退出了 ---
Dim oActive As Object
On Error Resume Next
Set oActive = swSketchMgr.ActiveSketch
On Error GoTo 0
If oActive Is Nothing Then
    sReport = "草圖已退出 (ActiveSketch = Nothing)" & vbCrLf
Else
    sReport = "草圖還開著 (ActiveSketch 不是 Nothing) <- 可疑" & vbCrLf
End If

' --- 選取草圖 ---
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
If bSel Then
    sReport = sReport & "選取草圖:成功" & vbCrLf
Else
    sReport = sReport & "選取草圖:失敗 <- 可疑" & vbCrLf
End If

' --- 逐一試拉伸寫法,每種都回報 ---
Dim swFeat As Object
' 寫法 A:23 參數 FeatureExtrusion2 (底板疑似用這個成功)
On Error Resume Next
Set swFeat = swFeatMgr.FeatureExtrusion2(True, False, False, 0, 0, 0.001, 0.001, False, False, False, False, 0, 0, False, False, False, False, True, True, True, 0, 0, False)
On Error GoTo 0
If Not swFeat Is Nothing Then
    sReport = sReport & "寫法 A (23 參數 Extrusion2):成功"
    MsgBox sReport, vbInformation, "前基準面拉伸測試 - 結果"
    Exit Sub
Else
    sReport = sReport & "寫法 A (23 參數 Extrusion2):失敗" & vbCrLf
End If
' 寫法 B:FeatureExtrusion3, 23 參數
On Error Resume Next
Set swFeat = swFeatMgr.FeatureExtrusion3(True, False, False, 0, 0, 0.001, 0, False, False, False, True, 0, 0, False, False, False, False, True, False, True, 0, 0, False)
On Error GoTo 0
If Not swFeat Is Nothing Then
    sReport = sReport & "寫法 B (23 參數 Extrusion3):成功"
    MsgBox sReport, vbInformation, "前基準面拉伸測試 - 結果"
    Exit Sub
Else
    sReport = sReport & "寫法 B (23 參數 Extrusion3):失敗" & vbCrLf
End If
' 寫法 C:20 參數 FeatureExtrusion2
On Error Resume Next
Set swFeat = swFeatMgr.FeatureExtrusion2(True, False, False, 0, 0, 0.001, 0, False, False, False, False, 0, 0, False, False, True, False, 0, 0, False)
On Error GoTo 0
If Not swFeat Is Nothing Then
    sReport = sReport & "寫法 C (20 參數 Extrusion2):成功"
    MsgBox sReport, vbInformation, "前基準面拉伸測試 - 結果"
    Exit Sub
Else
    sReport = sReport & "寫法 C (20 參數 Extrusion2):失敗" & vbCrLf
End If
' 寫法 D:23 參數 Extrusion2,方向反向
On Error Resume Next
Set swFeat = swFeatMgr.FeatureExtrusion2(True, False, True, 0, 0, 0.001, 0.001, False, False, False, False, 0, 0, False, False, False, False, True, True, True, 0, 0, False)
On Error GoTo 0
If Not swFeat Is Nothing Then
    sReport = sReport & "寫法 D (23 參數 Extrusion2,方向反向):成功"
    MsgBox sReport, vbInformation, "前基準面拉伸測試 - 結果"
    Exit Sub
Else
    sReport = sReport & "寫法 D (23 參數 Extrusion2,方向反向):失敗"
    MsgBox sReport, vbCritical, "前基準面拉伸測試 - 結果"
    Exit Sub
End If
End Sub
