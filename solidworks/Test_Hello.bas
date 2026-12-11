' SolidWorks 巨集執行測試 - 只有一行訊息,沒有任何建模
' 如果這個跑了會跳訊息,代表巨集執行本身沒問題,問題在底板巨集的程式碼
' 如果這個跑了也完全沒反應,代表 SolidWorks 巨集被擋住了,不是底板程式的問題
Sub main()
    MsgBox "巨集有跑起來!這是測試訊息.", vbInformation, "巨集測試"
End Sub
