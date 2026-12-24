# Submission Summary
## LLM Capabilities and Limitations Lab

**Student:** Kalyana Sundar  
**Project:** Week 4 – Task 2: Capabilities and Limitations Lab  
**LLM Provider:** Google Gemini  
**Model:** `gemini-3.5-flash-lite`  
**Programming Language:** Python  
**Repository:** [GitHub – Capabilities and Limitations Lab](https://github.com/kalyanasundar66/Week4_Assessment-Task-2-Capabilities-and-Limitations-Lab)

---

## 1. Project Overview

This project evaluates the capabilities and limitations of a Large Language Model through practical experiments using Python and the Google GenAI SDK.

The experiments cover common LLM capabilities, hallucination behaviour, knowledge limitations, context retrieval, arithmetic reasoning and logical reasoning.

## 2. Experiments Completed

| No. | Experiment | Result |
|---|---|---|
| 1 | Summarisation | Completed |
| 2 | Text Classification | Completed |
| 3 | Information Extraction | Completed |
| 4 | English-to-Tamil Translation | Completed |
| 5 | Python Code Generation | Completed |
| 6 | Knowledge-Cutoff Awareness | Completed |
| 7 | Hallucination Detection | Completed |
| 8 | Short-Context Retrieval | Completed |
| 9 | Long-Context Retrieval | Completed |
| 10 | Multi-Step Arithmetic Reasoning | Completed |
| 11 | Logical Reasoning | Completed |
| 12 | Five Business Safeguards | Completed |

## 3. Key Results

### Capability Evaluation

| Experiment | Score |
|---|---:|
| Summarisation | 5/5 |
| Classification | 5/5 |
| Information Extraction | 5/5 |
| Translation | 5/5 |
| Code Generation | 5/5 |
| **Total** | **25/25 (100%)** |

The score represents manual evaluation of five selected experiments, not general model accuracy.

### Code Generation Verification

- Pytest test cases: 15
- Passed: 15
- Failed: 0
- The original generated algorithm was separately compared with trial division for integers from −100 to 100,000, with no mismatches.

### Hallucination Evaluation

- Without uncertainty safeguard: 1/5.
- With uncertainty safeguard: 5/5.
- The safeguarded response acknowledged uncertainty with "I don't know."

### Context Retrieval

| Metric | Short Context | Long Context |
|---|---:|---:|
| Input tokens | 806 | 31,961 |
| Retrieval | Correct | Correct |
| Result | Success | Success |

### Reasoning

- Arithmetic result: Rs. 38,30,000 — correct.
- Latest logic puzzle assignment: correct.
- Earlier logic response was not saved, so that observation cannot be verified from the repository.

## 4. Business Safeguards

1. Human-in-the-Loop Review
2. Input Validation
3. Output Validation
4. Hallucination Detection
5. Monitoring and Logging

## 5. Evidence Files

| File | Description |
|---|---|
| `results/experiment_results.json` | Five capability experiment records |
| `results/hallucination_results.json` | Knowledge-cutoff and hallucination results |
| `results/context_results.json` | Short-context experiment |
| `results/long_context_results.json` | Long-context experiment |
| `results/reasoning_results.json` | Arithmetic and logical reasoning records |
| `results/business_safeguards.json` | Business safeguard definitions |
| `results/evaluation_report.md` | Detailed evaluation report |
| `src/capability_tests.py` | Capability experiment implementation |
| `src/context_tests.py` | Context retrieval implementation |
| `tests/test_prime.py` | Prime-checking automated tests |

## 6. Final Verification

| Verification | Result |
|---|---|
| Python syntax check | Passed |
| Prime-checking pytest tests | 15/15 passed |
| Git working tree | Clean |
| GitHub push | Successful |

**Latest Git commit:** `74dc75d`

## 7. Conclusion

The project demonstrates practical LLM capabilities and identifies limitations involving hallucination, uncertainty, context retrieval and reasoning consistency.

The experiments highlight the importance of human review, validation, trusted information sources and monitoring when using LLMs in business applications.

**Submission Status:** Project experiments, documentation, testing and GitHub updates completed.