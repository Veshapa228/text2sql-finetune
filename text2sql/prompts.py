"""How a dataset example is turned into a chat conversation for the model.

Keep this identical between baseline, training and evaluation: if the prompt
changes, old results are no longer comparable.
"""

SYSTEM_PROMPT = (
    "You are an expert SQL assistant. Given a database schema and a question, "
    "write a single SQLite query that answers the question. "
    "Return only the SQL query, with no explanation."
)


def user_message(context: str, question: str) -> str:
    return f"Schema:\n{context.strip()}\n\nQuestion: {question.strip()}"


def build_prompt_messages(context: str, question: str) -> list[dict]:
    """Messages used at inference time (no answer included)."""
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message(context, question)},
    ]


def build_training_messages(example: dict) -> list[dict]:
    """Full conversation used for training: prompt + the reference SQL answer.

    `example` is a row of b-mc2/sql-create-context with keys
    `context`, `question` and `answer`.
    """
    return build_prompt_messages(example["context"], example["question"]) + [
        {"role": "assistant", "content": example["answer"].strip()},
    ]
