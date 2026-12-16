"""Run with:  python -m pytest -q"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from text2sql.eval import extract_sql, is_valid_sql, normalize_sql, score_all
from text2sql.prompts import build_training_messages

CONTEXT = "CREATE TABLE head (age INTEGER, name VARCHAR)"
EXAMPLE = {
    "question": "How many heads are older than 56?",
    "context": CONTEXT,
    "answer": "SELECT COUNT(*) FROM head WHERE age > 56",
}


def test_extract_sql_from_code_fence_and_chatter():
    raw = "Sure! Here you go:\n```sql\nSELECT COUNT(*) FROM head WHERE age > 56;\n```\nHope this helps."
    assert extract_sql(raw) == "SELECT COUNT(*) FROM head WHERE age > 56"


def test_extract_sql_strips_label():
    assert extract_sql("SQL: SELECT name FROM head") == "SELECT name FROM head"


def test_normalize_ignores_case_spacing_quotes():
    a = 'SELECT name FROM head WHERE name = "Bob";'
    b = "select  name from head where name='bob'"
    assert normalize_sql(a) == normalize_sql(b)


def test_valid_sql():
    assert is_valid_sql("SELECT COUNT(*) FROM head WHERE age > 56", CONTEXT)
    assert not is_valid_sql("SELECT salary FROM head", CONTEXT)  # no such column
    assert not is_valid_sql("", CONTEXT)


def test_multi_table_context():
    ctx = "CREATE TABLE a (id INTEGER); CREATE TABLE b (id INTEGER, a_id INTEGER)"
    assert is_valid_sql("SELECT * FROM a JOIN b ON a.id = b.a_id", ctx)


def test_score_all():
    result = score_all(
        ["SELECT COUNT(*) FROM head WHERE age > 56", "SELECT nope FROM head"],
        [EXAMPLE, EXAMPLE],
    )
    assert result["n"] == 2
    assert result["exact_match"] == 50.0
    assert result["valid_sql"] == 50.0


def test_training_messages_end_with_answer():
    msgs = build_training_messages(EXAMPLE)
    assert [m["role"] for m in msgs] == ["system", "user", "assistant"]
    assert msgs[-1]["content"] == EXAMPLE["answer"]
    assert "Question: How many heads" in msgs[1]["content"]
