@echo off
title Render Pabrik INScom
cd /d "%~dp0"
set "BL="
set "PY="
for /d %%D in ("%ProgramFiles%\Blender Foundation\Blender*") do if exist "%%D\blender.exe" set "BL=%%D"
if not defined BL goto kosong
for /d %%V in ("%BL%\*") do if exist "%%V\python\bin\python.exe" set "PY=%%V\python\bin\python.exe"
if not defined PY goto kosong
echo Blender: %BL%
echo Colok charger dan taruh laptop di meja. Jendela ini boleh diminimalkan.
echo Tutup jendela untuk jeda, klik dua kali lagi untuk lanjut.
echo.
"%PY%" -I "paket\antre.py" "%BL%\blender.exe"
pause
exit /b
:kosong
echo Blender tidak ditemukan di Program Files. Kabari Claude.
pause
