@echo off
rem Previa rapida (540x960, 30 fps) com os tempos atuais -> PREVIA_cansaco.mp4
cd /d "%~dp0codigo"
set PYTHONUTF8=1
python montar.py previa 6 --limpa
pause
