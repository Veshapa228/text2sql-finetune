# 2-week plan (~4 h/day)

## Week 1: learn, baseline, first fine-tune
| Day | Goal | Done |
|---|---|---|
| 1 | Accounts + setup ([SETUP.md](SETUP.md)). Run the notebook through the baseline (cell 11). | ☐ |
| 2 | Read [CONCEPTS.md](CONCEPTS.md). Explore the dataset: question types, schema sizes, SQL patterns. | ☐ |
| 3 | Read `text2sql/` code until you understand prompts, the split and the scoring. Run the tests locally. | ☐ |
| 4–5 | Full notebook run: first fine-tune (10k examples). Record it in `results/experiments.md`. | ☐ |
| 6–7 | Read the "still wrong" examples. Write down error categories. Plan experiments. | ☐ |

## Week 2: improve, ship, document
| Day | Goal | Done |
|---|---|---|
| 8–9 | Experiments, **one change at a time**: 30k examples / 2 epochs / LR 1e-4 / 3B model. | ☐ |
| 10 | Error analysis write-up: what improved, what's still hard, why. | ☐ |
| 11 | Push the best adapter to the Hugging Face Hub (with a model card). | ☐ |
| 12 | Gradio demo on Hugging Face Spaces. | ☐ |
| 13 | Final README: results table, loss chart, examples, limitations, demo link. | ☐ |
| 14 | Buffer + resume bullets + LinkedIn post. | ☐ |

## Suggested split
- **Person A:** data + evaluation + error analysis
- **Person B:** training runs + Hub + demo
- Both: README, and review each other's work.
