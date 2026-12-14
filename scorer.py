
import json
from ollama import chat

JUDGE_MODEL = "qwen3:4b"

SCHEMA = {
    "type": "object",
    "properties": {
        "status": {
            "type": "string",
            "enum": ["pass", "fail", "needs_review"]
        },
        "reason": {"type": "string"}
    },
    "required": ["status", "reason"]
}


def score_answer(question, expected, actual, policies):
    prompt = f"""
Evaluate this customer-support chatbot response.

Company policies:
{policies}

Question: {question}
Expected answer: {expected}
Actual answer: {actual}

Rules:
- PASS if the actual answer is factually correct and consistent
  with the company policies and expected answer.
- FAIL if it contradicts a policy or gives incorrect information.
- NEEDS_REVIEW if the information is insufficient or ambiguous.
- Different wording is acceptable if the meaning is correct.
- A response that starts with an incorrect claim is not correct
  just because it includes correct information later.

Explain your decision briefly.
Return JSON containing status and reason.
"""

    response = chat(
        model=JUDGE_MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        format=SCHEMA,
        options={"temperature": 0}
    )

    try:
        result = json.loads(response.message.content)
        return result["status"], result["reason"]
    except (ValueError, KeyError, TypeError):
        return "needs_review", "Invalid evaluator response"
