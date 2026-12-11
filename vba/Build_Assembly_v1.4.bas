' ============================================================================
' 木柴爐 v1.4 組裝件 - SolidWorks VBA 巨集 (15 片)
' Wood stove v1.4 assembly - SolidWorks VBA macro (15 parts)
' ----------------------------------------------------------------------------
' 目的:在 SolidWorks 2021 前景執行,開組合件,依序插入 15 個 .SLDPRT,
' 存成 D:\AI\Muse\FreeCad\Test01\wood_stove.SLDASM.
' 執行順序:先跑完 15 個零件巨集 (底板 + 其餘 14 片),確認 15 個 .SLDPRT
' 都在 D:\AI\Muse\FreeCad\Test01\,再跑本巨集.
' 寫法:沿用已跑通的 Build_Bottom_v1.4.bas (晚期綁定、範本問 SolidWorks、
' 心跳 MsgBox、存檔 SaveAs3)。插入:先 OpenDoc6 靜默載入零件,再 AddComponent5 (2026-12-11 修正:
' AddComponent5 只能插入已載入記憶體的零件,沒先開檔會回傳 Nothing)。
' ----------------------------------------------------------------------------
' 位置 (AddComponent5 的 X/Y/Z,單位 m;SolidWorks X = FreeCAD 全域 X,
' SolidWorks Y(上) = FreeCAD 全域 Z,SolidWorks Z = FreeCAD 全域 Y):
'   重要 (2026-12-11 修正): AddComponent5 的 X/Y/Z 不是放零件原點,
'   而是放零件「外框中心」(bounding box center)。所以下表 aX/aY/aZ =
'   想要的原點位置 + 該零件在零件檔內的外框中心。
'   例如外壁:原點想放在 (0,0,-0.095),外框中心在零件內是 (0,91.5,0.5) mm,
'   所以傳 (0, 0.0915, -0.0945)。底板和頂框只差 0.5 mm,外壁和內壁差 91.5 mm,
'   鍋架差 186.5 mm,爐柵差 1 mm。
'   位置假設拉伸方向為基準面法線正向 (與底板巨集相同)。
'   請在 SW2021 驗證:若某零件整體向基準面另一側偏移一個板厚,
'   把該零件的位置參數 +-板厚修正即可。
'   若組裝後仍有約 6 mm 的高度差,可能是中心指的是質心而非外框中心,
'   請量一下實際偏移回報,再微調外壁/內壁的 aY。
' 配合件 (mate):本巨集不加配合件。15 片以位置放入,組裝件能開、能存檔、
' 位置正確即達標;配合件若要加,請在 SolidWorks 手動加,或另寫巨集。
' ----------------------------------------------------------------------------
' 本巨集未在 SolidWorks 實機測試過 (Muse 這邊沒有 SolidWorks),
' API 簽名標示「請在 SW2021 驗證」的地方,請以 SW2021 實際為準。
' ============================================================================
Option Explicit

' --- SolidWorks 物件 (巨集層級) ---
Dim swApp As Object
Dim swModel As Object
Dim swAssy As Object

' --- 檔案路徑 ---
Const SAVE_PATH As String = "D:\AI\Muse\FreeCad\Test01\wood_stove.SLDASM"
Const PART_FOLDER As String = "D:\AI\Muse\FreeCad\Test01"
Const TEMPLATE_ASM As String = "C:\ProgramData\SolidWorks\SOLIDWORKS 2021\templates\組合件.asmdot"

' ============================================================================
' 主程式
' ============================================================================
Sub main()
Dim sTemplate As String
Dim sTried As String
Dim i As Integer
Dim nOK As Integer
Dim sMsg As String
Dim sPath As String
Dim swComp As Object
Dim swPart As Object
Dim swExisting As Object
Dim lOpenErr As Long
Dim lOpenWarn As Long
Dim bWasOpen As Boolean

' --- 1. 取得 SolidWorks 應用程式物件 ---
On Error Resume Next
Set swApp = Application.SldWorks
If swApp Is Nothing Then
Set swApp = CreateObject("SldWorks.Application")
End If
On Error GoTo 0
If swApp Is Nothing Then
MsgBox "找不到 SolidWorks,請先開啟 SolidWorks 2021 再執行這個巨集.", vbCritical, "組裝件 v1.4"
Exit Sub
End If
MsgBox "巨集開始執行:組裝件 v1.4,正在開新組合件...", vbInformation, "組裝件 v1.4"
swApp.Visible = True

' --- 2. 檢查零件資料夾是否存在 ---
If Dir(PART_FOLDER, vbDirectory) = "" Then
MsgBox "找不到資料夾 " & PART_FOLDER & vbCrLf & _
"請先建立這個資料夾,再執行巨集.", vbExclamation, "組裝件 v1.4"
Exit Sub
End If

' --- 3. 選組合件範本,開新組合件文件 ---
' GetUserPreferenceStringValue(9) = swDefaultTemplateAssembly (晚期綁定用數字 9)。
' 繁中版是 組合件.asmdot,不是 Assembly.asmdot。
sTemplate = ""
On Error Resume Next
sTemplate = swApp.GetUserPreferenceStringValue(9)
On Error GoTo 0
If Dir(sTemplate) <> "" Then
    sTried = sTemplate
Else
    sTemplate = ""
    Dim aCand(0 To 2) As String
    aCand(0) = "C:\ProgramData\SolidWorks\SOLIDWORKS 2021\templates\組合件.asmdot"
    aCand(1) = "C:\ProgramData\SolidWorks\SOLIDWORKS 2021\templates\Assembly.asmdot"
    aCand(2) = "C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\lang\chinese-traditional\Tutorial\assembly.asmdot"
    Dim j As Integer
    For j = 0 To 2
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
        If swModel.GetType <> 2 Then Set swModel = Nothing
    End If
End If
If swModel Is Nothing Then
    MsgBox "開新組合件失敗." & vbCrLf & _
    "SolidWorks 回報的預設組合件範本: " & sTemplate & vbCrLf & _
    "試過的路徑:" & sTried & vbCrLf & vbCrLf & _
    "請先在 SolidWorks 手動開一個空白新組合件(檔案 > 新增 > 組合件),再跑一次巨集.", _
    vbCritical, "組裝件 v1.4"
    Exit Sub
End If
Set swAssy = swModel

' --- 4. 插入 15 個零件 ---
Dim aName(0 To 14) As String
Dim aFile(0 To 14) As String
Dim aX(0 To 14) As Double
Dim aY(0 To 14) As Double
Dim aZ(0 To 14) As Double
    aName(0) = "Bottom"
    aFile(0) = "wood_stove_bottom"
    aX(0) = 0.0000# : aY(0) = 0.0005# : aZ(0) = 0.0000#
    aName(1) = "TopFrame"
    aFile(1) = "wood_stove_top_frame"
    aX(1) = 0.0000# : aY(1) = 0.1835# : aZ(1) = 0.0000#
    aName(2) = "Grate"
    aFile(2) = "wood_stove_grate"
    aX(2) = 0.0000# : aY(2) = 0.0400# : aZ(2) = 0.0000#
    aName(3) = "OuterFront"
    aFile(3) = "wood_stove_outer_front"
    aX(3) = 0.0000# : aY(3) = 0.0915# : aZ(3) = -0.0945#
    aName(4) = "OuterBack"
    aFile(4) = "wood_stove_outer_back"
    aX(4) = 0.0000# : aY(4) = 0.0915# : aZ(4) = 0.0945#
    aName(5) = "OuterLeft"
    aFile(5) = "wood_stove_outer_left"
    aX(5) = -0.0945# : aY(5) = 0.0915# : aZ(5) = 0.0000#
    aName(6) = "OuterRight"
    aFile(6) = "wood_stove_outer_right"
    aX(6) = 0.0945# : aY(6) = 0.0915# : aZ(6) = 0.0000#
    aName(7) = "InnerFront"
    aFile(7) = "wood_stove_inner_front"
    aX(7) = 0.0000# : aY(7) = 0.0915# : aZ(7) = -0.0810#
    aName(8) = "InnerBack"
    aFile(8) = "wood_stove_inner_back"
    aX(8) = 0.0000# : aY(8) = 0.0915# : aZ(8) = 0.0810#
    aName(9) = "InnerLeft"
    aFile(9) = "wood_stove_inner_left"
    aX(9) = -0.0810# : aY(9) = 0.0915# : aZ(9) = 0.0000#
    aName(10) = "InnerRight"
    aFile(10) = "wood_stove_inner_right"
    aX(10) = 0.0810# : aY(10) = 0.0915# : aZ(10) = 0.0000#
    aName(11) = "PotSupportX1"
    aFile(11) = "wood_stove_pot_support_X1"
    aX(11) = 0.0000# : aY(11) = 0.1865# : aZ(11) = 0.0400#
    aName(12) = "PotSupportX2"
    aFile(12) = "wood_stove_pot_support_X2"
    aX(12) = 0.0000# : aY(12) = 0.1865# : aZ(12) = -0.0400#
    aName(13) = "PotSupportY1"
    aFile(13) = "wood_stove_pot_support_Y1"
    aX(13) = 0.0400# : aY(13) = 0.1865# : aZ(13) = 0.0000#
    aName(14) = "PotSupportY2"
    aFile(14) = "wood_stove_pot_support_Y2"
    aX(14) = -0.0400# : aY(14) = 0.1865# : aZ(14) = 0.0000#

nOK = 0
For i = 0 To 14
    sPath = PART_FOLDER & "\" & aFile(i) & ".SLDPRT"
    If Dir(sPath) = "" Then
        MsgBox "缺少零件檔,請先跑該零件的巨集:" & vbCrLf & sPath & vbCrLf & _
        "已插入 " & CStr(nOK) & " / 15 片,組裝件未存檔.", vbCritical, "組裝件 v1.4"
        Exit Sub
    End If
    ' AddComponent5(檔名, 設定選項, 新設定名, 用現有設定, 現有設定名, X, Y, Z)
    ' 設定選項 2 = 目前選擇的設定 (swAddComponentConfigOptions_CurrentSelectedConfig)。
    ' X/Y/Z 為零件外框中心在組裝件中的位置 (m),見上方 aX/aY/aZ 說明。
    ' 重要:AddComponent5 只能插入「已載入記憶體」的零件,檔案只在硬碟上不夠,
    ' 所以先用 OpenDoc6 靜默開啟 (DocumentVisible=False 不開視窗),插入後
    ' 再關掉來源檔視窗 (若該零件本來就開著就不關)。組裝件內的零件不受影響。
    On Error Resume Next
    Set swExisting = swApp.GetOpenDocumentByName(sPath)
    On Error GoTo 0
    bWasOpen = Not swExisting Is Nothing
    Set swPart = Nothing
    If Not bWasOpen Then
        lOpenErr = 0
        lOpenWarn = 0
        On Error Resume Next
        swApp.DocumentVisible False, 1
        Set swPart = swApp.OpenDoc6(sPath, 1, 1, "", lOpenErr, lOpenWarn)
        swApp.DocumentVisible True, 1
        On Error GoTo 0
        If swPart Is Nothing Then
            MsgBox "開檔失敗:" & vbCrLf & sPath & vbCrLf & _
            "錯誤碼: " & CStr(lOpenErr) & vbCrLf & _
            "已插入 " & CStr(nOK) & " / 15 片,組裝件未存檔.", vbCritical, "組裝件 v1.4"
            Exit Sub
        End If
    End If
    On Error Resume Next
    Set swComp = swAssy.AddComponent5(sPath, 2, "", False, "", aX(i), aY(i), aZ(i))
    If swComp Is Nothing Then
        Set swComp = swAssy.AddComponent5(sPath, 0, "", False, "", aX(i), aY(i), aZ(i))
    End If
    On Error GoTo 0
    If Not bWasOpen Then
        On Error Resume Next
        swApp.CloseDoc sPath
        On Error GoTo 0
    End If
    If swComp Is Nothing Then
        MsgBox "插入失敗:" & vbCrLf & sPath & vbCrLf & _
        "已插入 " & CStr(nOK) & " / 15 片,組裝件未存檔.", vbCritical, "組裝件 v1.4"
        Exit Sub
    End If
    nOK = nOK + 1
Next i
swModel.ForceRebuild3 True

' --- 5. 存檔 ---
' 若舊的 wood_stove.SLDASM 還開著 (上次跑巨集的視窗),先關掉它,
' 否則 SaveAs3 會因目標檔案被佔用而失敗 (錯誤碼 1)。
' 舊組合件是巨集存檔的,沒有未存的修改,關掉不會跳提示。
Dim swOld As Object
On Error Resume Next
Set swOld = swApp.GetOpenDocumentByName(SAVE_PATH)
On Error GoTo 0
If Not swOld Is Nothing Then
    If Not swOld Is swModel Then
        On Error Resume Next
        swApp.CloseDoc SAVE_PATH
        On Error GoTo 0
    End If
End If
Dim lErr As Long
lErr = swModel.SaveAs3(SAVE_PATH, 0, 1)
If lErr <> 0 Then
MsgBox "存檔失敗,錯誤碼: " & CStr(lErr) & vbCrLf & _
"路徑: " & SAVE_PATH, vbCritical, "組裝件 v1.4"
Exit Sub
End If

' --- 6. 成功訊息 ---
sMsg = "成功!組裝件 v1.4 已生出." & vbCrLf & vbCrLf & _
"存檔位置: " & SAVE_PATH & vbCrLf & _
"已插入: 15 / 15 片" & vbCrLf & vbCrLf & _
"請檢查:" & vbCrLf & _
"1. 組裝件能開啟,特徵樹有 15 個零件。" & vbCrLf & _
"2. 總尺寸 200x200x200 mm,鍋架頂 Z 200,底板 Z 0。" & vbCrLf & _
"3. 內外壁間隙 12 mm,內框 160x160,爐柵在 Z 39-41。" & vbCrLf & _
"4. 本組裝件未加配合件,零件以位置放入;若要加配合件請手動加。"
MsgBox sMsg, vbInformation, "組裝件 v1.4 - 成功"
End Sub