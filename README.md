<img src="assets/icon.svg" width="64" height="64" alt="">

# Text-to-SQL: fine-tuning a small LLM with QLoRA

Fine-tuning **Qwen2.5-1.5B-Instruct** to turn plain-English questions into SQL queries, using
[Unsloth](https://github.com/unslothai/unsloth) + QLoRA on a free Google Colab T4 GPU.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Veshapa228/text2sql-finetune/blob/main/notebooks/01_baseline_and_finetune.ipynb)

> **Status:** 🚧 in progress. Results table below fills in as experiments run.

## Results

| Model | valid SQL % | exact match % |
|---|---|---|
| Qwen2.5-1.5B-Instruct (base) | _tbd_ | _tbd_ |
| + QLoRA fine-tune (ours) | _tbd_ | _tbd_ |

Evaluated on 200 held-out questions from `b-mc2/sql-create-context`. Full experiment log:
[results/experiments.md](results/experiments.md).

## How it works

```
schema + question ──► chat prompt ──► Qwen2.5-1.5B (4-bit) + LoRA adapter ──► SQL
                                                                          │
                                         score: runs in SQLite? matches reference?
```

* **Data:** [b-mc2/sql-create-context](https://huggingface.co/datasets/b-mc2/sql-create-context),
  ~78k (schema, question, SQL) triples. A fixed 500-example test split is held out (`text2sql/data.py`).
* **Training:** QLoRA (4-bit base model + rank-16 LoRA adapters on all attention/MLP layers),
  loss computed on the SQL answer only.
* **Evaluation:** (`text2sql/eval.py`)
  * *valid SQL*: query executes against the schema in SQLite
  * *exact match*: query equals the reference after normalizing case, whitespace and quotes
  * About 2.4% of the dataset's own reference answers are invalid SQL, so ~97.6% is the ceiling for *valid SQL*.

## Repo layout

```
notebooks/01_baseline_and_finetune.ipynb   ← the main Colab notebook (start here)
text2sql/prompts.py                        ← prompt format (shared by training + eval)
text2sql/data.py                           ← dataset loading + fixed train/test split
text2sql/eval.py                           ← scoring
tests/                                     ← tests for the scoring code
results/experiments.md                     ← log of every training run
docs/SETUP.md                              ← account + environment setup
docs/CONCEPTS.md                           ← beginner's guide to the concepts used
docs/PLAN.md                               ← the 2-week plan
```

## Quick start

1. Follow [docs/SETUP.md](docs/SETUP.md) (accounts, HF token, Colab).
2. Open `notebooks/01_baseline_and_finetune.ipynb` in Colab and run it top to bottom.

Local (optional, no GPU needed; runs the tests and data exploration):

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python -m pytest -q
```
