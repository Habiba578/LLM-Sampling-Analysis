# Decoding Parameter & Sampling Analysis

How do **Temperature, Top-K and Top-P** change the output of local LLMs? This project runs
Llama 3.2 (`llama3.2:latest`) and Qwen 2.5 3B (`qwen2.5:3b`) through Ollama, collects 2,160 generations and measures
run-to-run consistency, factual accuracy, hallucination and JSON validity.

**Full report: [`report.pdf`](report.pdf)**

## Main findings (details and limitations in the report)
- Consistency across seeds drops when Temperature rises from 0.2 to 0.7 (exact agreement of 3 runs:
  Llama 53% -> 35%, Qwen 65% -> 43%). From 0.7 to 1.0 the change is small.
- No clear effect of Top-K (20 vs 40) or Top-P (0.8 vs 0.95) in this design.
- Factual accuracy was 100% for both models (easy questions, so it could not separate the settings).
- Hallucination on the 3 probe prompts depended mainly on the model, not on the settings
  (main rate 3.7% for Llama, 61.1% for Qwen).
- JSON strictly valid: Llama 100%, Qwen 94.2% (most Qwen failures on one prompt).

## Experiment
| | |
|---|---|
| Models | `llama3.2:latest`, `qwen2.5:3b` (Ollama) |
| Prompts | 30: 10 factual, 10 repeated, 10 structured (JSON) |
| Settings | Temperature 0.2/0.7/1.0 x Top-K 20/40 x Top-P 0.8/0.95 = 12 configurations |
| Runs | 3 per prompt with seeds 42, 43, 44; max 256 new tokens; no system prompt |
| Total | 2 x 12 x 30 x 3 = **2,160 generations** (0 errors) |
| Hardware | Google Colab, T4 GPU |

## Repository structure
| Path | Content |
|---|---|
| `report.pdf` | Final project report |
| `run_experiments.py` | Generates the responses (reads `data/`, writes `results/`; resumes if stopped) |
| `data/` | `prompts_dataset.csv` / `.json`, `parameter_grid.csv` |
| `docs/` | `experiment_plan.docx`, `README_dataset_design.md` |
| `results/` | `raw_outputs.csv` / `.json` (unedited model outputs; the JSON is converted from the CSV) |
| `evaluation/` | `evaluate.py`, `MANUAL_REVIEW_LOG.md`, `outputs/` (scored data, tables, figures) |
| `requirements.txt` | Python libraries |

## Quick run on Windows (laptop)
Models already installed: `llama3.2:latest` and `qwen2.5:3b`.
Double-click `RUN_SMALL_TEST.bat` for a 36-generation test run, or
`RUN_EVALUATION.bat` to rebuild the tables and figures from the completed results.

## How to run
1. Install [Ollama](https://ollama.com) and run `ollama pull llama3.2:latest` and `ollama pull qwen2.5:3b`.
2. `pip install -r requirements.txt`
3. `python run_experiments.py` (about 10-60 minutes depending on hardware; the first call of each model loads the model).
4. `python evaluation/evaluate.py` (writes tables and figures to `evaluation/outputs/`).

Step 3 is optional: the generated outputs are already in `results/`.
To run on a laptop with other model tags, a smaller set of configurations, or a different output file, see `LAPTOP_RUN.md`.

## Notes
- Results are about these 30 prompts and two 3B models. Three runs per prompt is a small sample.
- Accuracy and hallucination labels come from keyword rules; flagged rows were checked (see
  `evaluation/MANUAL_REVIEW_LOG.md`), but the check was not independently repeated by a second reviewer.
- The first call of each model includes model loading (about 88 s and 51 s); timing medians exclude it.

## Team
- Member 1: Python setup and model execution
- Member 2: Dataset and experimental design
- Member 3: Evaluation and results
- Member 4: Report, GitHub and integration
