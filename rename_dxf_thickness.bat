@echo off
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
if exist "wood_stove_bottom.dxf" if not exist "wood_stove_bottom_1mm.dxf" ren "wood_stove_bottom.dxf" "wood_stove_bottom_1mm.dxf"
if exist "wood_stove_top_frame.dxf" if not exist "wood_stove_top_frame_1mm.dxf" ren "wood_stove_top_frame.dxf" "wood_stove_top_frame_1mm.dxf"
if exist "wood_stove_outer_front.dxf" if not exist "wood_stove_outer_front_1mm.dxf" ren "wood_stove_outer_front.dxf" "wood_stove_outer_front_1mm.dxf"
if exist "wood_stove_outer_back.dxf" if not exist "wood_stove_outer_back_1mm.dxf" ren "wood_stove_outer_back.dxf" "wood_stove_outer_back_1mm.dxf"
if exist "wood_stove_outer_left.dxf" if not exist "wood_stove_outer_left_1mm.dxf" ren "wood_stove_outer_left.dxf" "wood_stove_outer_left_1mm.dxf"
if exist "wood_stove_outer_right.dxf" if not exist "wood_stove_outer_right_1mm.dxf" ren "wood_stove_outer_right.dxf" "wood_stove_outer_right_1mm.dxf"
if exist "wood_stove_grate.dxf" if not exist "wood_stove_grate_2mm.dxf" ren "wood_stove_grate.dxf" "wood_stove_grate_2mm.dxf"
if exist "wood_stove_inner_front.dxf" if not exist "wood_stove_inner_front_2mm.dxf" ren "wood_stove_inner_front.dxf" "wood_stove_inner_front_2mm.dxf"
if exist "wood_stove_inner_back.dxf" if not exist "wood_stove_inner_back_2mm.dxf" ren "wood_stove_inner_back.dxf" "wood_stove_inner_back_2mm.dxf"
if exist "wood_stove_inner_left.dxf" if not exist "wood_stove_inner_left_2mm.dxf" ren "wood_stove_inner_left.dxf" "wood_stove_inner_left_2mm.dxf"
if exist "wood_stove_inner_right.dxf" if not exist "wood_stove_inner_right_2mm.dxf" ren "wood_stove_inner_right.dxf" "wood_stove_inner_right_2mm.dxf"
if exist "wood_stove_pot_support_X1.dxf" if not exist "wood_stove_pot_support_X1_2mm.dxf" ren "wood_stove_pot_support_X1.dxf" "wood_stove_pot_support_X1_2mm.dxf"
if exist "wood_stove_pot_support_X2.dxf" if not exist "wood_stove_pot_support_X2_2mm.dxf" ren "wood_stove_pot_support_X2.dxf" "wood_stove_pot_support_X2_2mm.dxf"
if exist "wood_stove_pot_support_Y1.dxf" if not exist "wood_stove_pot_support_Y1_2mm.dxf" ren "wood_stove_pot_support_Y1.dxf" "wood_stove_pot_support_Y1_2mm.dxf"
if exist "wood_stove_pot_support_Y2.dxf" if not exist "wood_stove_pot_support_Y2_2mm.dxf" ren "wood_stove_pot_support_Y2.dxf" "wood_stove_pot_support_Y2_2mm.dxf"
echo.
echo Done. Renamed files (if the source existed and the target did not):
echo.
dir wood_stove_*.dxf
echo.
pause
