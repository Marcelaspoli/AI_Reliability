# AI Reliability Lab
### Automated LLM Evaluation & Reliability Engineering

**Python · Ollama · LLM-as-a-Judge · Pandas · scikit-learn**

An experimental AI evaluation framework designed to test how reliably language models follow instructions, interpret reference information, and respond to real-world questions.

The long-term goal is to develop a reusable platform that organisations can use to evaluate their own AI assistants against company-specific data, requirements, and expected behaviour.

The project focuses on **measurable reliability, transparent evaluation, and reproducible experiments**, rather than assuming that AI-generated assessments are always correct.

---

## 01. Project Overview

As language models become part of business applications, evaluating their reliability is increasingly important. A response may sound convincing while contradicting the information it was supposed to follow.

AI Reliability Lab explores how these errors can be identified, classified, and measured through automated testing.

**Core objectives**

- Evaluate chatbot responses against reference information and expected behaviour.
- Detect factual errors, contradictions, and incorrect refusals or abstentions.
- Compare model responses using semantic evaluation rather than exact text matching.
- Validate automated assessments against human-labelled results.
- Develop an evaluation framework that can be adapted to different AI applications.

The project is under active development. Current experiments use a fictional company to establish and validate the evaluation process before expanding to external AI systems.

## 02. How It Works

The current implementation uses two locally running language models with different responsibilities.

- **Gemma 3 (1B)** acts as the customer-support chatbot being tested.
- **Qwen3 (4B)** acts as the independent semantic evaluator.

Both models run locally through Ollama.

```mermaid
flowchart TD
    A["SouthStar Policies & Test Dataset"] --> B["Evaluation Engine"]
    B --> C["Gemma 3 — Chatbot"]
    C --> D["Generated Response"]
    D --> E["Qwen3 — Semantic Evaluator"]
    A --> E
    E --> F["Pass / Fail / Needs Review"]
    F --> G["CSV Results & Explanations"]
    G --> H["Human-Label Validation"]

    style B fill:#e8f0ed,stroke:#77998b,color:#243c33
    style E fill:#e8f0ed,stroke:#77998b,color:#243c33
    style H fill:#e8f0ed,stroke:#77998b,color:#243c33
```

**Evaluation process**

1. Load a dataset containing test questions and expected answers.
2. Send each question to the chatbot.
3. Collect the generated responses.
4. Evaluate responses against the company's policies using a separate language model.
5. Assign a classification and generate an explanation.
6. Save the results for analysis and comparison.
7. Compare automated classifications with human-labelled examples.

The framework currently supports local experiments. External chatbot connections and company-provided datasets are planned extensions.

## 03. Initial Experiment — SouthStar

SouthStar is a fictional online retailer with documented policies covering returns, refunds, delivery, and order cancellations.

Its customer-support chatbot is instructed to answer questions using only these policies.

The initial benchmark contains 10 questions designed to assess factual correctness, interpretation of policy conditions, and appropriate handling of customer requests.

### Semantic Evaluation Results

| Metric | Result |
| :--- | ---: |
| Test cases | 10 |
| Passed | 7 |
| Failed | 3 |
| Pass rate | 70% |
| Evaluator | Qwen3 4B |
| Chatbot | Gemma 3 1B |

The evaluator identified three problematic responses:

- **Incorrect abstention:** The chatbot failed to answer a question about returns after 45 days, despite the policy providing sufficient information.
- **Policy contradiction:** The chatbot incorrectly stated that orders could not be cancelled before dispatch.
- **Contradictory response:** The chatbot denied offering free delivery while simultaneously describing the conditions under which free delivery was available.

These findings illustrate different ways an AI assistant can fail even when the relevant information is explicitly provided.

*The reported pass rate describes the results of this specific evaluation run, not the model's general reliability.*

### Evaluator Validation

To assess the semantic evaluator itself, its classifications were compared against manually reviewed labels.

| Metric | Result |
| :--- | ---: |
| Agreement | 100% |
| Precision | 1.00 |
| Recall | 1.00 |
| F1-score | 1.00 |
| Evaluated examples | 10 |

All 10 automated classifications agreed with the manually assigned labels.

**Limitations:** These results are preliminary. The dataset is small, and the human labels were assigned after the evaluator's output had already been examined. The results therefore demonstrate agreement on the initial sample, not independently established evaluation accuracy.

Larger, independently labelled datasets are required before drawing broader conclusions.

## 04. Technologies & Methods

| Area | Technologies / Concepts |
| :--- | :--- |
| Programming | Python |
| Data Processing | Pandas, CSV |
| Language Models | Gemma 3, Qwen3 |
| Local Model Execution | Ollama |
| AI Evaluation | LLM-as-a-Judge, Semantic Evaluation |
| Model Validation | scikit-learn, Precision, Recall, F1-score, Confusion Matrix |
| Development | Git, GitHub, Virtual Environments |

### Current Implementation

- `chatbot.py` — Runs the SouthStar customer-support model through Ollama.
- `evaluator.py` — Executes test cases and records model responses and evaluation results.
- `scorer.py` — Uses a separate language model to evaluate response correctness and generate explanations.
- `validate_scorer.py` — Compares automated evaluations with manually assigned labels.
- `data/` — Contains company policies, test questions, and reference labels.
- `experiments/` — Stores evaluation outputs for subsequent analysis.

Some components and experiment files may be present locally before being committed to the repository.

## 05. Development Roadmap

### Completed

- [x] Set up the Python project and GitHub repository.
- [x] Create the fictional company knowledge base and initial test dataset.
- [x] Integrate a local language model using Ollama.
- [x] Implement automated question-and-response testing.
- [x] Introduce an independent semantic evaluation model.
- [x] Generate classifications and explanations for chatbot responses.
- [x] Compare initial automated assessments with human-reviewed labels.
- [x] Calculate precision, recall, F1-score, and a confusion matrix.

### Next Development Priorities

- [ ] Expand the benchmark with more varied policies, exceptions, and ambiguous questions.
- [ ] Create independently labelled evaluation data and measure evaluator performance on unseen examples.
- [ ] Improve the evaluation framework to handle different companies, datasets, and chatbot models.
- [ ] Add reusable chatbot connectors, including authorised external APIs.
- [ ] Introduce structured experiment tracking and model-version comparisons.

### Longer-Term Development

- [ ] Implement consistency and adversarial robustness testing.
- [ ] Evaluate reliability across multiple models and configurations.
- [ ] Build an interactive dashboard for uploading datasets, running tests, and reviewing results.
- [ ] Add performance and inference-cost monitoring.
- [ ] Develop secure data handling, access controls, and deployment workflows for organisational use.

## 06. Long-Term Vision

AI Reliability Lab aims to become an adaptable evaluation framework for AI-powered business applications.

The intended workflow is straightforward: an organisation connects an authorised AI assistant, provides relevant reference information and evaluation criteria, and runs an automated assessment.

The platform would then generate a reproducible report highlighting correct responses, confirmed failures, uncertain cases, and areas requiring further investigation.

A central research question guides the project:

**How accurately and efficiently can automated evaluation methods identify real failures in AI-generated responses?**

Future development will focus on answering this question through larger benchmarks, independent human validation, comparisons between evaluation methods, and experiments across different AI systems.

The objective is not to guarantee perfect AI reliability, but to help developers understand, measure, and improve it through evidence.

---

**Project status:** Active development — experimental prototype.

*AI Reliability Lab is an independent portfolio and research project. It is not currently a production-ready enterprise evaluation service.*