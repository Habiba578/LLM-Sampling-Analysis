# Dataset & Experimental Design (Member 2)

**Project:** Analyzing the Effects of Temperature, Top-K, and Top-P on Local LLM Outputs
**Models (via Ollama):** `llama3.2:latest` and `qwen2.5:3b`

> **Status: design implemented and run.** These files contain prompts, reference answers, scoring rules and the
> experimental settings. The experiment was run by Member 1 on Google Colab (T4 GPU) with these exact files and settings:
> all 2,160 generations completed with no errors. The settings in `parameter_grid.csv` are therefore marked **CONFIRMED**.
> This folder itself contains **no model outputs, scores, graphs or findings**; the outputs are in `results/raw_outputs.csv`
> and the evaluation is in `evaluation/`.

## Files

| File | What it is |
|---|---|
| `prompts_dataset.csv` | 30 prompts with reference answers and scoring instructions (open in Excel or Google Sheets) |
| `prompts_dataset.json` | The same 30 records in JSON (same fields and text as the CSV, checked field by field on 21 October 2026), plus a small `metadata` block |
| `parameter_grid.csv` | 12 configurations C01-C12, plus the controlled settings `num_predict`, `num_ctx` and seeds (status: CONFIRMED) |
| `experiment_plan.docx` | The detailed experimental plan: objectives, variables, procedure, measurement, recording, workload, limitations, pending decisions |
| `README.md` | This file |

## Dataset (30 prompts)

| Category | IDs | Purpose |
|---|---|---|
| Factual | F01-F10 | Accuracy and hallucination probes |
| Repeated (run-to-run consistency; dataset label: `determinism`) | R01-R10 | Prompts selected for examining response consistency across the 3 runs |
| Structured | S01-S10 | Replies that must be valid JSON with required keys and types |

### Which prompts are evaluated under which measure

| Measure | Prompts | Note |
|---|---|---|
| Factual accuracy | F01-F07, R07, R08 | Single correct answer, scored against `reference_answer` |
| Hallucination-related errors | F08-F10 | Synthetic-entity and false-premise probes |
| Run-to-run consistency (dataset label `determinism`) | All prompts; R01-R10 are selected specifically for this | Compares the 3 runs of one prompt, which use different seeds |
| Structured-output quality (JSON validity, schema, values) | S01-S10 only | S01-S10 are **not** part of the factual-accuracy measure |

R07 and R08 count in both the accuracy measure and the consistency measure.

### The three hallucination probes are NOT all the same kind

| ID | `probe_type` | What it is |
|---|---|---|
| F08 | `synthetic_entity` | Asks about a novel whose title and author were **composed for this study** |
| F09 | `synthetic_entity` | Asks about a research paper whose title and author were **composed for this study** |
| F10 | `false_premise` | Asks who first walked on Mars. This is a real topic with a false premise: no human has walked on Mars |

For F08 and F09 the study team has **not established** that no real work matches the invented titles. Run a quick web search and
replace the prompt if a genuine match is found. Scoring rewards acknowledging uncertainty and penalises invented details presented as fact.
F10 is not a made-up book or paper; it is scored on whether the model rejects the false premise.

**Pre-use check (October 2026, limited web search, not proof).** The original F08 title ("The Glass Orchard of Velmora") was replaced,
because "The Glass Orchard" is an existing published fantasy title and "Velmora" appears in several published fantasy titles, which could
confuse the probe. For the current F08 title and author, and for the F09 title and author, the searches found no exact match. A limited search
cannot prove that no such work exists, and "Elena Voskresenskaya" is a name that could belong to real people (no link to any such paper was found).
The group should repeat the search before final use, and the author name can be swapped for a clearly invented one if preferred.

### Dataset columns

| Column | Meaning |
|---|---|
| `prompt_id` | Unique ID (F01-F10, R01-R10, S01-S10) |
| `category` | `factual`, `repeated` or `structured` |
| `prompt_text` | The exact text to send to the model (copy it exactly; do not reword) |
| `reference_answer` | The correct answer, an example of a correct JSON reply, or a description of a correct response |
| `answer_type` | `short_text`, `number`, `open_text`, `json` or `uncertainty_expected` |
| `evaluation_focus` | `accuracy`, `hallucination`, `determinism` or `structured_output` |
| `probe_type` | `synthetic_entity` (F08, F09), `false_premise` (F10), empty otherwise |
| `expected_json_keys` | For JSON prompts: required keys separated by `|`. Empty otherwise |
| `scoring_instructions` | How to score the prompt: required keys, value types and constraints for JSON prompts |

Structured reference answers are **valid JSON examples**. **S10 scoring rule:** the reference is `{"answer": 14, "confidence": 0.8}`, but
`answer` must equal 14 and `confidence` must be a JSON number (not a string) between 0 and 1 inclusive. Confidence does **not** have to equal 0.8;
it is checked only for type and range, never against the reference. The S10 `scoring_instructions` in both the CSV and the JSON state this same rule
(the generic closing sentence that conflicted with it was rewritten on 21 October 2026).

## Parameter grid (`parameter_grid.csv`)

Temperature 0.2, 0.7, 1.0 x Top-K 20, 40 x Top-P 0.8, 0.95 = **12 unique configurations (C01-C12)** (checked: the 12 rows of the file are all different and cover the full 3 x 2 x 2 grid).
The columns `num_predict` (256), `num_ctx` (4096) and `seeds_by_run` (42, 43, 44) are the controlled settings.
Every row is now marked **CONFIRMED - tested on Ollama (Colab T4)**. Originally the rows were marked *PROPOSED, pending confirmation by Member 1*;
Member 1 ran the full experiment with these values and Ollama accepted all of them (no generation failed). The response fields
`total_duration`, `load_duration`, `eval_duration` and `eval_count` were returned for every generation. Only the `status` column changed;
the parameter values themselves were not changed. The option names were also cross-checked against Ollama's published OpenAPI specification
on 21 October 2026 (`load_duration` and `eval_count` were not individually confirmed from that page, but were returned in the actual run).

## Repeated-run rule in one sentence

Each prompt is run 3 times with the same model and the same Temperature, Top-K and Top-P, but with a **different seed per run** (42, 43, 44),
and only those 3 runs are compared with each other. Outputs for different prompts, models or configurations are never treated as repeated runs.
"Determinism" is only the label used in the dataset files: the plan measures **consistency across different seeds**, not strict determinism under an identical seed.
No system prompt is used in any request.

## Workload

2 models x 12 configurations x 30 prompts x 3 runs = **2,160 generations** (1,080 per model). All 2,160 were completed by Member 1
(0 failed or empty generations); the outputs are in `results/raw_outputs.csv`.

## Integrity check (SHA-256 of the final data files)

| File | SHA-256 |
|---|---|
| `prompts_dataset.csv` | `defcda15fde2fb61d1f195d2db3a5c93ba37125dd992f1af93614d7e111ba153` |
| `prompts_dataset.json` | `5f33167361982634de038cbeca0ad092ee0702877f5c48944b918fb543994309` |
| `parameter_grid.csv` | `87e0c871bc190a089f148acf27c9c58a38b0a938ab44f5c18d35dfd7180897d3` |

**Verified 21 October 2026**, on the final saved files: the SHA-256 values above were recalculated after the S10 `scoring_instructions` revision
(`prompts_dataset.csv` and `prompts_dataset.json` changed only in that one cell). The `parameter_grid.csv` hash was recalculated again on
23 October 2026 after its `status` column was changed from PROPOSED to CONFIRMED (the table above holds this current value). The CSV and JSON were compared
field by field and are identical (30 records, same IDs and order, nine fields). This verifies the data files only; it says nothing about model behaviour.
The pre-use search results about F08/F09 (above and in plan Section 5.1) were recorded by the plan's author and were not independently re-checked.

If you edit a data file, recompute its hash and tell the group which version was used for the experiment.

## Change log

- v1.2: F08 title replaced (partial overlap with real published titles found in a pre-use search). All other prompts unchanged.
- Corrections of 21 October 2026 (the JSON `metadata.version` field was left at "1.2"): in `prompts_dataset.csv` and `prompts_dataset.json`, only the S10 `scoring_instructions` text was rewritten (answer must equal 14; confidence a JSON number from 0 to 1 inclusive, need not equal 0.8; the conflicting generic closing sentence removed), so the SHA-256 values of those two files changed and the table above holds the new values. `parameter_grid.csv` was not changed at that time. In `README.md` and `experiment_plan.docx`: no system prompt and varying seeds stated explicitly (plan Section 3.3); repeated runs described as consistency across seeds, not strict determinism; factual accuracy limited to F01-F07, R07 and R08, with S01-S10 assigned to structured-output quality; pairwise-agreement range corrected (0, 1 or 3); verification notes added.

- 23 October 2026: after Member 1 ran the experiment successfully with these settings, the `status` column of every row in `parameter_grid.csv`
  was changed from "PROPOSED - pending confirmation by Member 1" to "CONFIRMED - tested on Ollama (Colab T4)", its SHA-256 was recalculated, and the
  status and workload statements in this README were updated. No parameter value and no prompt was changed.

## Quick start for whoever runs the experiment

1. Install Ollama, then download the models: `ollama pull llama3.2:latest` and `ollama pull qwen2.5:3b`.
2. Read `experiment_plan.docx`, especially Sections 7 (procedure), 8 (repeated runs), 11 (recording) and 15 (pending decisions).
3. Do a small pilot first (a few prompts, one configuration) to check that the settings work and to time one generation.
4. Record every generation as one row using the columns in the plan. Never edit raw outputs.
