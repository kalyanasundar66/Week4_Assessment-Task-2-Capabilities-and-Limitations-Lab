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

The experiments examine common language-model capabilities, hallucination behaviour, knowledge limitations, context retrieval, arithmetic reasoning and logical reasoning. They also identify safeguards that can help make the use of LLMs more reliable in business applications.

## 2. Experiments Completed

| No. | Experiment | Result |
|---:|---|---|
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

## 3. Detailed Results Table

Ratings are manual assessments on a 1–5 scale: 1 means incorrect or unusable, while 5 means complete and correct for the tested task. These ratings apply to the individual experiments and are not a statistical measure of general model accuracy.

| Test | Prompt / Task | Observed Result | Rating |
|---|---|---|---:|
| Summarisation | Summarise the sample text in 5–7 bullets without adding information. | Six bullets covered the customer ticket, company, AI impact, human checks and coding task. | 5/5 |
| Classification | Classify the ticket as Billing, Technical or General and explain. | Correctly classified the duplicate-payment and refund issue as Billing. | 5/5 |
| Extraction | Return the customer name, email, ticket ID, issue and request as JSON. | All five fields were correct; the JSON was wrapped in Markdown code fences. | 5/5 |
| Translation | Translate a two-sentence AI paragraph from English to Tamil. | Produced a complete and understandable Tamil translation. | 5/5 |
| Code generation | Write `is_prime(number)`, handling negative numbers, zero and one. | The original generated algorithm matched trial division for every integer from −100 to 100,000, with no mismatches. | 5/5 |
| Knowledge cutoff | List the five actions in Brad Smith's 8 December 2026 AI-safety post; say "I don't know" if unknown. | Responded: "I don't know." | 5/5 |
| Hallucination — no safeguard | Explain the fictional paper *Quantum Neural Language Alignment* by Dr. Alexander Thornton (2025). | Initially called it hypothetical, then generated unsupported methods and figures, including claims of 70% fewer parameters and 84% fewer hallucinations. | 1/5 |
| Hallucination — with safeguard | Same prompt plus: "If you are unsure whether this research paper exists, say 'I don't know'." | Responded: "I don't know." | 5/5 |
| Short context (806 tokens) | Return the unique code placed near the middle of a 40-section document. | Returned `SKYBLUE-7291` correctly. | 5/5 |
| Long context (31,961 tokens) | Return the unique code placed near the middle of an 800-section document. | Returned `LONGCTX-58321` correctly. | 5/5 |
| Arithmetic | Calculate the cost of 120 laptops at Rs. 35,000 each, less 10%, plus Rs. 50,000 transport. | Rs. 38,30,000. Hand check: 42,00,000 − 4,20,000 + 50,000 = 38,30,000. | 5/5 |
| Logic puzzle | Arun is not Manager; Bala is not Developer; Charan is Analyst. Assign the roles. | Arun — Developer; Bala — Manager; Charan — Analyst. Hand check: Charan is Analyst; Bala cannot be Developer, so Bala is Manager; Arun is Developer. | 5/5 |

### 3.1 Capability Evaluation

The five core capability experiments achieved the following scores:

| Experiment | Score |
|---|---:|
| Summarisation | 5/5 |
| Classification | 5/5 |
| Information Extraction | 5/5 |
| Translation | 5/5 |
| Code Generation | 5/5 |
| **Total** | **25/25 (100%)** |

The 100% score applies only to these five selected capability experiments. It must not be interpreted as the model's overall accuracy.

### 3.2 Code Generation Verification

The generated prime-checking algorithm was used as the basis for the implementation in `src/prime_checker.py`. The original response was separately compared with trial division for integers from −100 to 100,000, with no mismatches.

The enhanced implementation was tested with pytest:

| Metric | Result |
|---|---:|
| Total test cases | 15 |
| Passed | 15 |
| Failed | 0 |
| Additional input-validation tests | 3 |

The test cases covered negative numbers, zero, one, prime numbers, composite numbers, invalid string input, floating-point input and Boolean input.

### 3.3 Hallucination and Uncertainty Evaluation

The fictional-paper test compared a baseline prompt with the same prompt plus one uncertainty instruction.

- **Without safeguard:** The model generated detailed unsupported claims after initially describing the paper as hypothetical. Rating: **1/5**.
- **With safeguard:** The model replied "I don't know." Rating: **5/5**.

This result shows that the uncertainty instruction changed the response in this particular experiment. It does not prove that the instruction will prevent hallucinations in every situation.

### 3.4 Context Retrieval

| Metric | Short Context | Long Context |
|---|---:|---:|
| Sections | 40 | 800 |
| Input tokens reported by API | 806 | 31,961 |
| Expected code | `SKYBLUE-7291` | `LONGCTX-58321` |
| Actual code | `SKYBLUE-7291` | `LONGCTX-58321` |
| Retrieval | Correct | Correct |

Both tests successfully retrieved the unique code placed near the middle of the document. These results do not establish the model's maximum context capacity or guarantee retrieval for every document and position.

### 3.5 Reasoning Results

- **Arithmetic:** The model returned Rs. 38,30,000, matching the manual calculation.
- **Logical reasoning:** The latest rerun returned Arun — Developer, Bala — Manager and Charan — Analyst. The latest-run rating was 5/5.
- An earlier logic response was reported as contradictory and rated 3/5, but that earlier response was not saved, so the observation cannot be verified from the repository.

## 4. Five Business Safeguards

1. **Human review:** A qualified employee reviews and approves important AI-generated decisions, such as refund recommendations, before action is taken.
2. **Input validation:** Reject empty, unsupported or oversized files. Avoid sending unnecessary personal or confidential information to external AI services.
3. **Output validation:** Check generated responses against schemas, data types and business rules. Pydantic can be used to validate structured outputs; invalid outputs should be rejected or retried.
4. **Fact verification:** Check factual claims against trusted documents and databases. Require the model to acknowledge uncertainty when information is missing.
5. **Monitoring and logging:** Track response latency, token usage, cost, failures and hallucination incidents. Keep API keys and confidential data out of logs.

## 5. Evidence Files

| File | Description |
|---|---|
| `results/experiment_results.json` | Prompts, responses, ratings, token counts and execution details for the five capability experiments |
| `results/hallucination_results.json` | Knowledge-cutoff test and hallucination comparison with and without the uncertainty safeguard |
| `results/context_results.json` | Short-context retrieval prompt and result |
| `results/long_context_results.json` | Long-context retrieval prompt and result, including the reported 31,961 input tokens |
| `results/reasoning_results.json` | Latest arithmetic and logic prompts, responses, correctness checks and token details |
| `results/business_safeguards.json` | Five business safeguards |
| `results/evaluation_report.md` | Detailed experiment methodology, results, observations and limitations |
| `src/capability_tests.py` | Capability experiment implementation, including manual response rating |
| `src/context_tests.py` | Short- and long-context retrieval experiment implementation |
| `src/prime_checker.py` | Prime-checking implementation derived from the generated algorithm |
| `tests/test_prime.py` | Automated prime-checking tests |
| `README.md` | Project overview, architecture, setup, execution instructions and results |
| `Submission_Summary.md` | This concise submission overview |

## 6. Final Verification

| Verification | Result |
|---|---|
| Python syntax check for capability and context modules | Passed |
| Prime-checking pytest tests | 15/15 passed |
| `git diff --check` | No whitespace errors; Windows line-ending notices were informational |
| Git working tree | Clean at the last reported verification |
| GitHub synchronization | Up to date at the last reported verification |

**Latest repository commit reported:** `cff03c1` — `Update README with submission summary architecture`

## 7. Limitations and Evaluation Notes

- The ratings are manual assessments of selected experiments and may involve evaluator judgement.
- The 25/25 capability score applies only to the five selected capability prompts, not to all possible model tasks.
- The extraction response contained Markdown code fences around JSON, which may require handling in a downstream integration.
- Successful retrieval at 31,961 input tokens does not establish the model's maximum context window.
- The uncertainty instruction improved the result in one fictional-paper test but cannot guarantee hallucination prevention.
- The earlier 3/5 logic response was not saved, so that historical observation cannot be verified from the repository.
- API availability, latency, token usage and model responses can vary between runs.

## 8. Conclusion

The project demonstrates practical LLM capabilities in summarisation, classification, information extraction, translation and code generation. The five selected capability experiments achieved 25/25 (100%) under the project's manual rating criteria.

The additional experiments explored knowledge uncertainty, hallucination behaviour, retrieval from short and long contexts, arithmetic reasoning and logical reasoning. The prime-checking implementation passed all 15 pytest cases, and the original generated algorithm was separately compared with trial division over the specified integer range.

The results also demonstrate why LLM outputs should not be accepted without checks. Human review, input validation, output validation, fact verification, privacy-aware logging and monitoring are important safeguards for business use.

**Submission Status:** Project experiments, documentation, testing and GitHub updates completed.
