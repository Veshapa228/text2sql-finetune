# Experiment log

One row per training run. Change **one thing at a time** so you know what caused a difference.
The notebook's last cells print a ready-made row to paste here.

Eval set: first 200 examples of the fixed test split (`text2sql/data.py`, seed 42).

| Run | Model | Train examples | Epochs | LR | LoRA r | valid SQL % (base → ft) | exact match % (base → ft) | Train time | Notes |
|---|---|---|---|---|---|---|---|---|---|
| _format example (not real numbers; delete this row)_ | Qwen2.5-1.5B-Instruct | 10000 | 1 | 0.0002 | 16 | 80 → 95 | 30 → 75 | 20 min | first run |
