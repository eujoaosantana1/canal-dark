@echo off
rem Precisa de narracao_bruta.wav nesta pasta (gravada no AI Studio).
rem Enxuga + acelera -> transcreve -> alinha (tempos.json) -> renderiza 1080x1920 60 fps com a narracao.
cd /d "%~dp0codigo"
set PYTHONUTF8=1
if not exist "..\narracao_bruta.wav" (echo Falta narracao_bruta.wav na pasta 05 - Padaria & pause & exit /b 1)
python voz.py ..\narracao_bruta.wav 99 || goto erro
python transc.py voz.wav vz.json || goto erro
python alinha.py || goto erro
python montar.py final 6 --limpa || goto erro
echo PRONTO: na_minha_cidade_padaria_v1.mp4
pause
exit /b 0
:erro
echo DEU ERRO - veja a mensagem acima
pause
