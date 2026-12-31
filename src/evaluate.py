"""Step 7 (Week 2): the accuracy scorecard. This is your midterm.

Measures, overall and by question type:
hit@k: Was the gold page among the top k retrieved chunks?
rr: Reciprocal rank of the first correct chunk (mean = MRR).
num_ok: Does the answer contain the gold number? (numeric questions only)
cite_ok: Does "Source: p. N" name the gold page?

Usage:
    python src/evaluate.py
"""

import ast
import re
import numpy as np
import pandas as pd

from config import QUESTIONS_CSV, RESULTS_CSV


def _to_number(text):
    """Convert readable numbers to floats."""
    text = text.strip()
    negative = text.startswith("(") and text.endswith(")")
    text = re.sub(r"[(),\s]", "", text)

    try:
        value = float(text)
    except ValueError:
        return None

    return -value if negative else value


def hit_at_k(row, k):
    return row["gold_page"] in row["retrieved_pages"][:k]


def reciprocal_rank(row):
    pages = row["retrieved_pages"]
    gold_page = row["gold_page"]

    if gold_page in pages:
        return 1 / (pages.index(gold_page) + 1)

    return 0.0


def numbers_in(text):
    text = re.sub(r"Source:.*", "", text)
    text = re.sub(r"FY\s?\d{2,4}(-\d{2})?", "", text)

    found = [
        _to_number(number)
        for number in re.findall(r"\(?[\d,]*\d(?:\.\d+)?\)?", text)
    ]

    return [number for number in found if number is not None]


def numeric_match(row, rel_tol=0.001):
    gold = float(row["gold_answer"])

    return any(
        abs(number - gold) <= rel_tol * abs(gold)
        for number in numbers_in(row["model_answer"])
    )


def cited_page(text):
    match = re.search(r"Source:\s*p\.?\s*(\d+)", text)
    return int(match.group(1)) if match else None


def is_number(value):
    """Check whether a gold answer is a number."""
    return (
        str(value)
        .strip()
        .lstrip("-")
        .replace(".", "", 1)
        .isdigit()
    )


def scorecard(results_csv=RESULTS_CSV, questions_csv=QUESTIONS_CSV):
    res = pd.read_csv(results_csv)

    res["retrieved_pages"] = res["retrieved_pages"].apply(ast.literal_eval)

    questions = pd.read_csv(questions_csv)[["id", "type"]]
    res = res.merge(questions, on="id")

    for k in (1, 3, 5):
        res[f"hit{k}"] = res.apply(hit_at_k, axis=1, k=k)

    res["rr"] = res.apply(reciprocal_rank, axis=1)

    res["cite_ok"] = res.apply(
        lambda row: cited_page(str(row["model_answer"])) == row["gold_page"],
        axis=1,
    )

    numeric = (
        (res["type"] == "numeric")
        & res["gold_answer"].apply(is_number)
    )

    res["num_ok"] = np.nan

    res.loc[numeric, "num_ok"] = (
        res[numeric].apply(numeric_match, axis=1).astype(float)
    )

    return res


if __name__ == "__main__":
    res = scorecard()

    cols = ["hit1", "hit3", "hit5", "rr", "num_ok", "cite_ok"]

    print(f"Questions evaluated: {len(res)}\n")

    print("OVERALL (rr column = MRR)")
    print(res[cols].mean().round(3).to_string())

    print("\nBY QUESTION TYPE")
    print(res.groupby("type")[cols].mean().round(3).to_string())

    print("\nWrong or uncited answers to study:")
    print(
        res.loc[
            ~res["cite_ok"] | (res["num_ok"] == 0),
            ["id", "type", "gold_page", "retrieved_pages"],
        ].to_string(index=False)
    )
