@echo off
setlocal
if "%~1"=="assemble" goto assemble
if "%~1"=="test" goto test
if "%~1"=="interpret" goto interpret
echo Usage: run.bat assemble^|interpret^|test [arguments]
exit /b 2
:assemble
py -3 "%~dp0src\assembler.py" "%~2" "%~3" %4 %5 %6
exit /b %errorlevel%
:test
py -3 -B -m unittest discover -s "%~dp0tests" -v
exit /b %errorlevel%
:interpret
py -3 "%~dp0src\interpreter.py" "%~2" "%~3" %4 %5 %6 %7
exit /b %errorlevel%
