@echo off
echo Starting Eye-Track Hands-Free Laptop Control System...

if not exist "venv\Scripts\activate.bat" (
    echo Creating Python 3.8 virtual environment...
    py -3.8 -m venv venv
    echo Installing dependencies...
    call venv\Scripts\activate.bat
    python -m pip install --upgrade pip
    pip install opencv-python mediapipe pyautogui numpy
) else (
    call venv\Scripts\activate.bat
)

echo.
echo Press 'q' in the camera window to exit.
python eye_track.py
pause
