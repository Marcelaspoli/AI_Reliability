
from pathlib import Path

import pandas as pd
from chatbot import answer_question
from scorer import score_answer


def evaluate(chatbot, dataset, policies):
    tests = pd.read_csv(dataset)
    results = []

    for _, test in tests.iterrows():
        question = test["question"]
        answer = chatbot(question)

        status, reason = score_answer(
            question,
            test["expected_answer"],
            answer,
            policies
        )

        results.append({
            "id": test["id"],
            "question": question,
            "expected_answer": test["expected_answer"],
            "actual_answer": answer,
            "status": status,
            "reason": reason
        })

    return pd.DataFrame(results)


if __name__ == "__main__":
    policies = Path("data/policies.txt").read_text()
    results = evaluate(
        answer_question,
        "data/test_cases.csv",
        policies
    )

    Path("experiments").mkdir(exist_ok=True)
    results.to_csv("experiments/southstar_semantic.csv", index=False)

    print(results.to_string(index=False))
    print("\nEvaluation Summary:")
    print(results["status"].value_counts().to_string())
