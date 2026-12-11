' 問 SolidWorks:你的預設零件範本 Part.prtdot 在哪裡?
' 跑這個會跳一個訊息,顯示 SolidWorks 自己設定的範本路徑
' 把那個路徑複製給我,我就知道你電腦上的 Part.prtdot 在哪
Sub main()
    Dim swApp As Object
    Dim sPart As String
    Dim sAsm As String
    Dim sDrw As String
    Set swApp = Application.SldWorks
    On Error Resume Next
    sPart = swApp.GetUserPreferenceStringValue(8)
    sAsm = swApp.GetUserPreferenceStringValue(9)
    sDrw = swApp.GetUserPreferenceStringValue(10)
    On Error GoTo 0
    MsgBox "零件範本(8): " & sPart & vbCrLf & "組合件範本(9): " & sAsm & vbCrLf & "工程圖範本(10): " & sDrw, vbInformation, "SolidWorks 預設範本路徑"
End Sub
