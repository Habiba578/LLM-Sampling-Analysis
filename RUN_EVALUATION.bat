@echo off
cd /d %~dp0
if not exist venv (
  echo Creating virtual environment...
  python -m venv venv
)
call venv\Scripts\activate.bat
pip install -r requirements.txt
echo Running evaluation on the completed results...
python evaluation\evaluate.py
echo.
echo Done. Tables and figures are in evaluation\outputs
pause
