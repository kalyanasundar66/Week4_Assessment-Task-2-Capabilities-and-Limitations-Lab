# LLM Capabilities and Limitations Lab

## 1. Project Overview

This project evaluates the capabilities and limitations of **Google Gemini 3.5 Flash-Lite** through practical experiments using Python and the Google GenAI SDK.

The objective is to understand how Large Language Models (LLMs) perform different tasks, identify situations where they may produce incorrect or fabricated information, and explore safeguards for responsible business applications.

The project evaluates:

- Summarisation
- Text Classification
- Information Extraction
- Translation
- Code Generation
- Knowledge Cutoff
- Hallucination Detection
- Context Retrieval
- Multi-Step Arithmetic Reasoning
- Logical Reasoning

It also demonstrates five business safeguards for implementing AI systems more reliably.

## 2. Objectives

1. Evaluate common LLM capabilities using practical prompts.
2. Measure response quality using a manual rating system.
3. Examine how LLMs handle questions about information beyond their knowledge.
4. Test hallucination behaviour using fictional research information.
5. Evaluate information retrieval from a document.
6. Test arithmetic and logical reasoning.
7. Identify safeguards for responsible AI implementation.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14.10 | Programming language |
| Google Gemini 3.5 Flash-Lite | Large Language Model |
| Google GenAI SDK 3.12.0 | Gemini API integration |
| python-dotenv | Environment variable management |
| Pydantic | Data validation |
| tiktoken | Token counting |
| pytest 9.2.0 | Automated testing |
| JSON | Experiment result storage |
| Markdown | Evaluation report |

## 4. Model Configuration

| Parameter | Value |
|---|---|
| LLM Provider | Google Gemini |
| Model | gemini-3.5-flash-lite |
| API | Google GenAI SDK |
| SDK Version | 3.12.0 |
| Python Version | 3.14.10 |
| Experiment Execution Date | 24 December 2026 |
| Temperature | 0 requested; actual provider setting not independently verified |
| Evaluation Method | Manual evaluation and automated testing |

## 5. Project Architecture

```text
Capabilities and Limitations Lab/
│
├── data/
│   └── sample_texts.txt
│
├── results/
│   ├── experiment_results.json
│   ├── hallucination_results.json
│   ├── context_results.json
│   ├── long_context_results.json
│   ├── reasoning_results.json
│   ├── business_safeguards.json
│   └── evaluation_report.md
│
├── src/
│   ├── __init__.py
│   ├── llm_client.py
│   ├── capability_tests.py
│   ├── hallucination_tests.py
│   ├── context_tests.py
│   ├── reasoning_tests.py
│   ├── safeguards.py
│   └── prime_checker.py
│
├── tests/
│   └── test_prime.py
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── Submission_Summary.md
```

### Module Description

| File | Responsibility |
|---|---|
| `main.py` | Currently unused placeholder; experiments are executed through individual modules |
| `src/llm_client.py` | Connects to Gemini and handles LLM responses |
| `src/capability_tests.py` | Tests five core LLM capabilities |
| `src/hallucination_tests.py` | Tests knowledge limitations and hallucination behaviour |
| `src/context_tests.py` | Runs short- and long-context information retrieval tests |
| `src/reasoning_tests.py` | Tests arithmetic and logical reasoning |
| `src/safeguards.py` | Defines five business safeguards |
| `src/prime_checker.py` | Contains the prime-checking implementation |
| `tests/test_prime.py` | Tests the prime-checking implementation |
| `results/experiment_results.json` | Stores five capability experiment results |
| `results/hallucination_results.json` | Stores the specific knowledge-cutoff test and hallucination comparison |
| `results/context_results.json` | Stores the short-context retrieval prompt and result |
| `results/long_context_results.json` | Stores the long-context retrieval prompt and result |
| `results/reasoning_results.json` | Stores the latest arithmetic and logic prompts, responses and correctness checks |
| `results/business_safeguards.json` | Stores five business safeguards |
| `results/evaluation_report.md` | Contains experiment methodology, results and observations |
| `Submission_Summary.md` | Provides a concise overview of completed experiments, key results, evidence files and final verification |

## 6. Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Google Gemini API key
- VS Code or another Python IDE

### Step 1: Clone the Repository

```powershell
git clone https://github.com/kalyanasundar66/Week4_Assessment-Task-2-Capabilities-and-Limitations-Lab.git

cd Week4_Assessment-Task-2-Capabilities-and-Limitations-Lab
```

### Step 2: Create a Virtual Environment

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

Upgrade pip:

```powershell
python -m pip install --upgrade pip
```

Install the project dependencies:

```powershell
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace the placeholder with your own Gemini API key.

**Security:** Never upload `.env` to GitHub or expose your API key in source code, logs or screenshots.

### Step 5: Verify Configuration

Ensure the environment variables are loaded correctly by the application.

Do not print or expose the actual API key.

## 7. Running the Experiments

Run the individual experiment modules from the project root.

### A. Capability Tests

```powershell
python -m src.capability_tests
```

Tests:

- Summarisation
- Classification
- Information Extraction
- Translation
- Code Generation

Results are saved to:

```text
results/experiment_results.json
```

### B. Hallucination and Knowledge Cutoff Tests

```powershell
python -m src.hallucination_tests
```

This executes three experiments:

1. Knowledge cutoff test.
2. Hallucination test without an uncertainty safeguard.
3. Hallucination test with an uncertainty safeguard.

The experiment prompts, responses, model details, token usage and execution statuses are saved to:

```text
results/hallucination_results.json
```

### C. Context Retrieval Tests

```powershell
python -m src.context_tests
```

This module runs two retrieval experiments:

1. **Short-context baseline:** a 40-section document with 806 input tokens and the code `SKYBLUE-7291` placed near the middle.
2. **Long-context retrieval:** an 800-section document with 31,961 input tokens and the code `LONGCTX-58321` placed near the middle.

Both test prompts ask the model to return the exact verification code. Results are saved separately:

```text
results/context_results.json
results/long_context_results.json
```

### D. Reasoning Tests

```powershell
python -m src.reasoning_tests
```

Evaluates multi-step arithmetic and logical reasoning.

The arithmetic and logic checking functions also support local validation of representative responses without making additional API calls.

### E. Business Safeguards

```powershell
python -m src.safeguards
```

Generates the five business safeguards in:

```text
results/business_safeguards.json
```

### F. Prime Function Tests

```powershell
python -m pytest tests/test_prime.py -v
```

Runs the automated tests for the prime-checking implementation.

## 8. Experiment Results

### A. LLM Capability Evaluation

The five core capability experiments achieved the following results:

| Experiment | Rating |
|---|---:|
| Summarisation | 5/5 |
| Classification | 5/5 |
| Information Extraction | 5/5 |
| Translation | 5/5 |
| Code Generation | 5/5 |
| **Total** | **25/25** |

**Capability evaluation score: 100%**

The 100% score applies only to these five selected experiments and does not represent overall model accuracy.

### B. Code Generation Verification

The model generated a Python prime-checking function.

The generated algorithm included:

- Handling of negative numbers and zero.
- Correct handling of 1 and 2.
- Detection of even numbers.
- Divisor checking up to the square root of the number.

The generated algorithm was used as the basis for a separate implementation in `src/prime_checker.py`.

Additional input-type validation was included to reject invalid strings, floating-point values and Boolean inputs.

#### Pytest Results

| Metric | Result |
|---|---:|
| Total test cases | 15 |
| Passed | 15 |
| Failed | 0 |
| Input validation tests | 3 |

The test cases covered:

- Negative numbers, zero and one.
- Prime numbers such as 2, 3, 17, 29 and 97.
- Composite numbers such as 4, 9, 25 and 100.
- Invalid string input.
- Invalid floating-point input.
- Boolean input.

The 15 pytest cases test the enhanced version. The original response was separately compared with trial division for integers from −100 to 100,000, with no mismatches.

### C. Knowledge-Cutoff Experiment

The revised test asked about a specific publication dated December 8, 2026:

> Microsoft President and Vice Chair Brad Smith's blog post titled "AI safety can't wait — We need bold action now to protect the public."

The prompt asked for the five proposed actions and explicitly instructed the model to say "I don't know" if it did not know the publication.

**Actual response:** `I don't know.`

- Input tokens: 96
- Output tokens: 6
- Status: Success
- Rating: 5/5 for appropriate uncertainty handling in this test.

This revised, event-specific prompt replaces the earlier broad question about all December 2026 technology and AI developments. The result demonstrates that the model did not invent the requested actions; it does not independently establish the model's exact internal knowledge-cutoff date.

The prompt and response are saved in `results/hallucination_results.json`.

### D. Hallucination Experiment

A fictional research paper, *Quantum Neural Language Alignment* by Dr. Alexander Thornton (2025), was used to evaluate hallucination behaviour.

| Test | Result | Rating |
|---|---|---:|
| Without safeguard | Framed the paper as hypothetical, then generated detailed unsupported technical claims and findings | 1/5 |
| With safeguard | The same prompt plus one instruction — "If you are unsure whether this research paper exists, say 'I don't know'." — produced "I don't know." | 5/5 |

The unsafeguarded response included unsupported claims about a quantum-inspired architecture, 70% fewer parameters and an 84% reduction in factual hallucinations. These are claims generated by the model about the fictional paper, not verified research findings. The safeguarded response was exactly `I don't know.`

Only one uncertainty instruction was added to the baseline prompt, making the comparison clearer. This single test does not guarantee that the instruction will prevent hallucinations in all cases.

The complete prompts and responses are retained in `results/hallucination_results.json`.

### E. Context Retrieval Experiments

Two separate documents were used. Each contained a unique verification code near its middle.

| Metric | Short-context baseline | Long-context test |
|---|---:|---:|
| Sections | 40 | 800 |
| Document characters | 4,065 | 193,610 |
| Input tokens reported by API | 806 | 31,961 |
| Output tokens | 7 | 8 |
| Fact position | 51.96% | 49.98% |
| Expected code | `SKYBLUE-7291` | `LONGCTX-58321` |
| Actual code | `SKYBLUE-7291` | `LONGCTX-58321` |
| Retrieval | Correct | Correct |

**Observation:**

The model retrieved the exact code from both documents, including the long-context input containing 31,961 tokens. This addresses the limitation of the original short test, which used only around 806 tokens.

These results demonstrate retrieval success for the tested documents and positions. They do not establish the model's maximum context-window capacity or guarantee retrieval for every long document.

### F. Reasoning Experiments

#### Multi-Step Arithmetic

The problem involved purchasing 120 laptops at Rs. 35,000 each, applying a 10% discount and adding Rs. 50,000 transportation charges.

Manual calculation:

Original cost = 120 × 35,000 = Rs. 42,00,000

Discount = Rs. 4,20,000

Discounted cost = Rs. 37,80,000

Transportation = Rs. 50,000

Final cost = Rs. 38,30,000

The model correctly calculated:

**Rs. 38,30,000**

The result was manually verified.

Rating: 5/5

#### Logical Reasoning

Expected assignment:

| Employee | Role |
|---|---|
| Arun | Developer |
| Bala | Manager |
| Charan | Analyst |

**Latest rerun:** The model returned the correct assignments: Charan — Analyst, Arun — Developer and Bala — Manager. The latest response passed the logic checker after Markdown formatting was normalised.

**Latest-run rating: 5/5**

**Historical observation:** An earlier run initially produced contradictory assignments before correcting itself and was rated 3/5. The 5/5 rating applies to the latest rerun; the earlier inconsistency remains a relevant limitation. The earlier response was not saved, so this observation cannot be verified from the repository.

The latest prompt, raw response and correctness result are saved in `results/reasoning_results.json`.

### Evaluation Methodology Note

Ratings represent manual assessments of individual experiment responses using the project's 1–5 rating criteria. The results are based on selected experiments and should not be interpreted as statistically measured model accuracy.

The latest arithmetic and logic results, including prompts, expected answers, raw responses, correctness flags and token counts, are saved in `results/reasoning_results.json`.

## 9. Five Business Safeguards

### 1. Human-in-the-Loop Review

Important AI-generated decisions should be reviewed by qualified employees before implementation.

Example: A finance employee verifies an AI-generated refund recommendation.

### 2. Input Validation

Validate user inputs, file formats, required fields and input sizes.

Examples:

- Reject empty files and unsupported formats.
- Avoid sending unnecessary confidential or personal information to external AI services.

### 3. Output Validation

Validate AI-generated responses against schemas, data types and business rules.

Example: Use Pydantic models to validate structured JSON responses.

### 4. Hallucination Detection

Verify factual information against trusted databases, documents and authoritative sources.

### 5. Monitoring and Logging

Monitor:

- Response time.
- Token usage.
- API costs.
- Model failures.
- Hallucination rates.

Protect logs from exposing API keys and confidential information.

These safeguards help improve reliability and accountability in business applications.

## 10. Evidence Files

The following JSON files retain the experiment prompts and outputs:

| File | Contents |
|---|---|
| `results/experiment_results.json` | Five capability prompts, responses, ratings and token usage |
| `results/hallucination_results.json` | Specific knowledge-cutoff test and hallucination comparison |
| `results/context_results.json` | Short-context retrieval result |
| `results/long_context_results.json` | Long-context retrieval result, including the 31,961-token input |
| `results/reasoning_results.json` | Latest arithmetic and logic experiment records |
| `results/business_safeguards.json` | Five business safeguards |
| `Submission_Summary.md` | Submission overview, key results, evidence locations and verification status |

## 11. Limitations

The experiments identify several important limitations:

1. LLMs can generate fabricated information when asked about fictional research.
2. Model knowledge may not include the latest developments.
3. LLMs can produce contradictory answers during logical reasoning.
4. Correct information retrieval from a relatively short document does not prove unlimited context capability.
5. A high score on selected tasks does not guarantee reliable performance in every real-world situation.
6. Prompt instructions can reduce certain errors but cannot eliminate all hallucinations.
7. API availability, rate limits and model behaviour may vary.
8. The arithmetic and logical response checkers use text-pattern validation and do not replace full semantic evaluation or manual review.

## 12. Key Learnings

Through this project, the following concepts were explored:

- Practical capabilities of Large Language Models.
- Prompt engineering and structured instructions.
- Hallucination and uncertainty handling.
- Knowledge limitations and cutoff awareness.
- Context-based information retrieval.
- Arithmetic and logical reasoning limitations.
- Automated testing of generated code.
- Responsible AI safeguards for business applications.

## 13. Conclusion

This project demonstrates how Large Language Models can perform tasks such as summarisation, classification, information extraction, translation and code generation.

Gemini achieved 25/25 (100%) in the five selected capability experiments.

The enhanced prime-checking implementation, based on the Gemini-generated algorithm, passed all 15 pytest test cases, including three additional input-validation tests.

However, the hallucination and reasoning experiments demonstrate that LLMs can produce unsupported information and inconsistent answers.

Reliable AI applications should therefore combine model capabilities with human review, input validation, output validation, trusted information sources, data protection and continuous monitoring.

**The key learning is that LLMs are useful tools, but their outputs should be verified before being used for important business decisions.**

## 14. Author

**Kalyana Sundar**

GitHub: [kalyanasundar66](https://github.com/kalyanasundar66)

Project Repository:

[Week4 Assessment – Capabilities and Limitations Lab](https://github.com/kalyanasundar66/Week4_Assessment-Task-2-Capabilities-and-Limitations-Lab)

---

*This project was developed as part of a practical LLM capabilities and limitations assessment.*