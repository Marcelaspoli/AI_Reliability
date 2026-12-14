
from pathlib import Path

import pandas as pd
from chatbot import answer_question


def evaluate(chatbot, dataset):
    tests = pd.read_csv(dataset)
    results = []

    for _, test in tests.iterrows():
        response = chatbot(test["question"])

        results.append({
            "id": test["id"],
            "question": test["question"],
            "expected_answer": test["expected_answer"],
            "actual_answer": response,
            "status": "needs_review"
        })

    return pd.DataFrame(results)


if __name__ == "__main__":
    results = evaluate(answer_question, "data/test_cases.csv")

    Path("experiments").mkdir(exist_ok=True)
    results.to_csv("experiments/southstar_baseline.csv", index=False)

    print(results.to_string(index=False))
    print(f"\nEvaluated {len(results)} questions.")
