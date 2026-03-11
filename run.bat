@echo off
echo Starting Mini Redis Server and Client...
echo.

start "Mini Redis Server" cmd /k "python server.py"
timeout /t 2 /nobreak >nul

echo Server started! Now running client...
timeout /t 1 /nobreak >nul

start "Mini Redis Client" cmd /k "python example_usage.py"

echo.
echo Both windows opened!
echo Close this window when done.
