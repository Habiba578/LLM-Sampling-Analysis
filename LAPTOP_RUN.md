# Running the experiment on a laptop (Windows)

Models used on the laptop: `llama3.2:latest` (Llama 3.2 3B) and `qwen2.5:3b`.
Check the exact names with `ollama list` and use them in the commands below.

## One-time setup (Command Prompt)
```
cd Desktop\llm-sampling-analysis
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
Ollama must be running (the lama icon in the taskbar, or run `ollama serve`).

## 1. Small test (36 generations, a few minutes)
```
python run_experiments.py --models llama3.2:latest qwen2.5:3b --per-category 1 --configs C01 C12 --out results/laptop_test --machine laptop
```
Open `results/laptop_test.csv`: the `response` column should contain real answers and `error` should be empty.

## 2. Real laptop run
Reduced run (4 configurations, 720 generations):
```
python run_experiments.py --models llama3.2:latest qwen2.5:3b --configs C01 C04 C09 C12 --out results/laptop_outputs --machine laptop
```
Full run (all 12 configurations, 2160 generations, can take hours on a CPU):
```
python run_experiments.py --models llama3.2:latest qwen2.5:3b --out results/laptop_outputs --machine laptop
```
If the run is stopped (Ctrl + C, sleep, power cut), run the same command again: finished rows are skipped.

## 3. Evaluate the laptop results
```
python evaluation/evaluate.py --raw results/laptop_outputs.csv --out-dir evaluation/outputs_laptop
```
Tables, figures and `scored_outputs.csv` are written to `evaluation/outputs_laptop/`.
