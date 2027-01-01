@echo off
set PATH=C:\msys64\ucrt64\bin;%PATH%
start "" /min python3.exe "%~dp0hub_server.py"