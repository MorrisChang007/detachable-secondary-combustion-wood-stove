@echo off
chcp 65001 >nul
setlocal EnableDelayedExpansion
cd /d "%~dp0"
echo ===============================================
echo  DXF 檔名加上板厚 (1mm / 2mm)
echo  Wood stove DXF: add thickness to filenames
echo ===============================================
echo  資料夾 Folder: %CD%
echo.
echo  1mm: 底板 Bottom、頂框 TopFrame、外壁 x4
echo  2mm: 爐柵 Grate、內壁 x4、鍋架 x4
echo.
set "RENAMED=0"
set "SKIPPED=0"
call :rename "wood_stove_bottom.dxf" "wood_stove_bottom_1mm.dxf"
call :rename "wood_stove_top_frame.dxf" "wood_stove_top_frame_1mm.dxf"
call :rename "wood_stove_outer_front.dxf" "wood_stove_outer_front_1mm.dxf"
call :rename "wood_stove_outer_back.dxf" "wood_stove_outer_back_1mm.dxf"
call :rename "wood_stove_outer_left.dxf" "wood_stove_outer_left_1mm.dxf"
call :rename "wood_stove_outer_right.dxf" "wood_stove_outer_right_1mm.dxf"
call :rename "wood_stove_grate.dxf" "wood_stove_grate_2mm.dxf"
call :rename "wood_stove_inner_front.dxf" "wood_stove_inner_front_2mm.dxf"
call :rename "wood_stove_inner_back.dxf" "wood_stove_inner_back_2mm.dxf"
call :rename "wood_stove_inner_left.dxf" "wood_stove_inner_left_2mm.dxf"
call :rename "wood_stove_inner_right.dxf" "wood_stove_inner_right_2mm.dxf"
call :rename "wood_stove_pot_support_X1.dxf" "wood_stove_pot_support_X1_2mm.dxf"
call :rename "wood_stove_pot_support_X2.dxf" "wood_stove_pot_support_X2_2mm.dxf"
call :rename "wood_stove_pot_support_Y1.dxf" "wood_stove_pot_support_Y1_2mm.dxf"
call :rename "wood_stove_pot_support_Y2.dxf" "wood_stove_pot_support_Y2_2mm.dxf"
echo.
echo 完成: !RENAMED! 個已更名, !SKIPPED! 個已跳過 (找不到檔案或目標已存在)
echo Done: !RENAMED! renamed, !SKIPPED! skipped.
echo.
echo 再跑一次也沒關係, 已經改過名的會自動跳過。
echo Safe to run again: already-renamed files are skipped.
echo.
pause
exit /b 0

:rename
if not exist "%~1" (
  echo 跳過 (找不到檔案): %~1
  set /a SKIPPED+=1
  exit /b 0
)
if exist "%~2" (
  echo 跳過 (目標已存在): %~2
  set /a SKIPPED+=1
  exit /b 0
)
ren "%~1" "%~2"
if errorlevel 1 (
  echo 失敗 Failed: %~1
) else (
  echo 已更名: %~1 -^> %~2
  set /a RENAMED+=1
)
exit /b 0
