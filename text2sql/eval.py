"""Scoring model outputs against reference SQL.

Two metrics, both reported as a percentage:

* valid_sql   - the predicted query runs without error in SQLite against the
                example's schema (tables are created empty from CREATE TABLE).
* exact_match - the predicted query equals the reference after normalization
                (case, whitespace, quote style, trailing semicolon).

Exact match is strict: a correct query written differently counts as wrong.
That makes it a conservative "lower bound" on real accuracy, which is fine for
comparing baseline vs. fine-tuned models as long as both use the same metric.
"""

import re
import sqlite3

_FENCE_RE = re.compile(r"```(?:sql|sqlite)?\s*(.*?)```", re.DOTALL | re.IGNORECASE)


def extract_sql(text: str) -> str:
    """Pull the SQL query out of a raw model response.

    Handles markdown code fences, a leading "SQL:" label, and extra text after
    the first statement.
    """
    text = text.strip()
    fenced = _FENCE_RE.search(text)
    if fenced:
        text = fenced.group(1).strip()
    text = re.sub(r"^(sql|sqlite|query)\s*:\s*", "", text, flags=re.IGNORECASE)
    # Keep only the first statement.
    text = text.split(";")[0].strip()
    return text


def normalize_sql(sql: str) -> str:
    sql = sql.strip().rstrip(";").strip()
    sql = sql.replace('"', "'")
    sql = re.sub(r"\s+", " ", sql)
    sql = re.sub(r"\s*([(),=<>])\s*", r"\1", sql)  # spacing around punctuation
    return sql.lower()


def is_valid_sql(sql: str, context: str) -> bool:
    """True if `sql` runs against an empty in-memory database built from `context`."""
    if not sql:
        return False
    conn = sqlite3.connect(":memory:")
    try:
        conn.executescript(context)
    except sqlite3.Error:
        conn.close()
        return False  # schema itself is broken; don't blame the model
    try:
        conn.execute(sql).fetchall()
        return True
    except (sqlite3.Error, sqlite3.Warning):
        return False
    finally:
        conn.close()


def score_one(prediction: str, reference: str, context: str) -> dict:
    sql = extract_sql(prediction)
    return {
        "predicted_sql": sql,
        "valid_sql": is_valid_sql(sql, context),
        "exact_match": normalize_sql(sql) == normalize_sql(reference),
    }


def score_all(predictions: list[str], examples: list[dict]) -> dict:
    """Score a list of raw model outputs against dataset examples.

    Returns {"valid_sql": %, "exact_match": %, "n": count, "rows": [...]}.
    """
    assert len(predictions) == len(examples), "one prediction per example"
    rows = []
    for pred, ex in zip(predictions, examples):
        row = score_one(pred, ex["answer"], ex["context"])
        row.update(question=ex["question"], reference=ex["answer"], raw_output=pred)
        rows.append(row)
    n = len(rows)
    return {
        "n": n,
        "valid_sql": round(100 * sum(r["valid_sql"] for r in rows) / n, 1),
        "exact_match": round(100 * sum(r["exact_match"] for r in rows) / n, 1),
        "rows": rows,
    }
