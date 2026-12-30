@echo off
cd /d %~dp0
echo Checking Ollama models...
ollama list
if not exist venv (
  echo Creating virtual environment...
  python -m venv venv
)
call venv\Scripts\activate.bat
echo Installing requirements...
pip install -r requirements.txt
echo Running small test: 36 generations...
python run_experiments.py --models llama3.2:latest qwen2.5:3b --per-category 1 --configs C01 C12 --out results/laptop_test --machine laptop
echo.
echo Done. Open results\laptop_test.csv and check the response and error columns.
pause
