@echo off
setlocal EnableDelayedExpansion
cd /d "%~dp0"
echo ===============================================
echo  Wood stove DXF: add thickness to filenames
echo  DXF filenames: add 1mm / 2mm suffix
echo ===============================================
echo  Folder: %CD%
echo.
echo  1mm: Bottom, TopFrame, Outer x4
echo  2mm: Grate, Inner x4, PotSupport x4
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
echo Done: !RENAMED! renamed, !SKIPPED! skipped (not found or target exists).
echo Safe to run again: already-renamed files are skipped.
echo.
pause
exit /b 0

:rename
if not exist "%~1" (
  echo Skipped (not found): %~1
  set /a SKIPPED+=1
  exit /b 0
)
if exist "%~2" (
  echo Skipped (target exists): %~2
  set /a SKIPPED+=1
  exit /b 0
)
ren "%~1" "%~2"
if errorlevel 1 (
  echo FAILED: %~1
) else (
  echo Renamed: %~1 -^> %~2
  set /a RENAMED+=1
)
exit /b 0
