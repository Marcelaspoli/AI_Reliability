
import re


def normalise(text):
    return re.sub(r"\s+", " ", str(text).strip().lower())


def score_answer(expected, actual):
    expected = normalise(expected)
    actual = normalise(actual)

    if expected == actual:
        return "pass"

    return "needs_review"
