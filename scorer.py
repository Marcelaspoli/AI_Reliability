
def score_answer(expected, actual):
    expected = expected.strip().lower()
    actual = actual.strip().lower()

    if expected == actual:
        return "pass"

    return "needs_review"
