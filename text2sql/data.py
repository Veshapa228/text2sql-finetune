"""Loading the dataset and making a fixed train/test split.

The split is deterministic (fixed seed), so you, your partner and every
experiment always evaluate on exactly the same held-out questions.
"""

DATASET_NAME = "b-mc2/sql-create-context"
TEST_SIZE = 500   # held-out examples, never trained on
SEED = 42


def load_splits():
    """Return (train, test) Hugging Face datasets."""
    from datasets import load_dataset  # imported here so eval.py works without it

    ds = load_dataset(DATASET_NAME, split="train")
    split = ds.train_test_split(test_size=TEST_SIZE, seed=SEED)
    return split["train"], split["test"]
