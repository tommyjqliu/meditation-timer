@echo off
pip install pyinstaller
pyinstaller --onefile --windowed --add-data "assets/bowl.mp3;assets" --name meditation-timer main.py
echo.
echo Build complete. Find meditation-timer.exe in dist/
