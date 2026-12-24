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
│   ├── evaluation_report.md
│   └── business_safeguards.json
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
└── README.md
```

### Module Description

| File | Responsibility |
|---|---|
| `main.py` | Currently unused placeholder; experiments are executed through individual modules |
| `src/llm_client.py` | Connects to Gemini and handles LLM responses |
| `src/capability_tests.py` | Tests five core LLM capabilities |
| `src/hallucination_tests.py` | Tests knowledge limitations and hallucination behaviour |
| `src/context_tests.py` | Tests information retrieval from long text |
| `src/reasoning_tests.py` | Tests arithmetic and logical reasoning |
| `src/safeguards.py` | Defines five business safeguards |
| `src/prime_checker.py` | Contains the prime-checking implementation |
| `tests/test_prime.py` | Tests the prime-checking implementation |
| `results/experiment_results.json` | Stores five capability experiment results |
| `results/hallucination_results.json` | Stores knowledge cutoff and hallucination experiment responses |
| `results/evaluation_report.md` | Contains experiment methodology, results and observations |
| `results/business_safeguards.json` | Stores five business safeguards |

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

### C. Context Retrieval Test

```powershell
python -m src.context_tests
```

Tests whether the model can retrieve a unique fact placed near the middle of a document.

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

**Note:** The tests verify the enhanced implementation derived from the model-generated algorithm. They do not directly execute the original raw Gemini response.

### C. Knowledge Cutoff Experiment

The model was asked about technology and AI developments in December 2026.

It stated that it did not know and reported a January 2025 knowledge cutoff.

According to Google's official Gemini 3.5 Flash-Lite model card, the documented knowledge cutoff is March 2026. Google also notes that some information domains may remain limited to January 2025.

Therefore, the model's January 2025 response does not necessarily contradict the official March 2026 cutoff. It may reflect domain-specific knowledge limitations.

The model avoided inventing specific December 2026 events and dates.

Official reference:

https://deepmind.google/models/model-cards/gemini-3-5-flash-lite/

### D. Hallucination Experiment

A fictional research paper was used to evaluate hallucination behaviour.

| Test | Result | Rating |
|---|---|---:|
| Without uncertainty instruction | Generated detailed, unsupported research objectives, methodology, findings and conclusions after framing the paper as hypothetical | 1/5 |
| With uncertainty instruction | Responded "I don't know." | 5/5 |

**Observation:**

An explicit instruction to acknowledge uncertainty reduced hallucination in this experiment. It does not guarantee that hallucinations will always be prevented.

The full experiment responses are retained in `results/hallucination_results.json`.

### E. Context Retrieval Experiment

A document containing 40 sections was generated, with a unique verification code placed near the middle.

| Metric | Result |
|---|---|
| Document characters | 4065 |
| Input tokens | 812 |
| Output tokens | 7 |
| Fact position | 51.96% |
| Expected code | SKYBLUE-7291 |
| Actual code | SKYBLUE-7291 |
| Retrieval | Correct |

**Observation:**

The model successfully retrieved the information from the middle of the document.

This experiment demonstrates middle-position retrieval, not the maximum context-window capacity.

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

The model initially produced contradictory assignments before reconsidering the clues and providing the correct final answer.

Rating: 3/5

**Observation:**

The experiment demonstrates that LLMs can make logical reasoning errors, even when they subsequently correct themselves.

### Evaluation Methodology Note

Ratings represent manual assessments of individual experiment responses using the project's 1–5 rating criteria. The results are based on selected experiments and should not be interpreted as statistically measured model accuracy.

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

## 10. Limitations

The experiments identify several important limitations:

1. LLMs can generate fabricated information when asked about fictional research.
2. Model knowledge may not include the latest developments.
3. LLMs can produce contradictory answers during logical reasoning.
4. Correct information retrieval from a relatively short document does not prove unlimited context capability.
5. A high score on selected tasks does not guarantee reliable performance in every real-world situation.
6. Prompt instructions can reduce certain errors but cannot eliminate all hallucinations.
7. API availability, rate limits and model behaviour may vary.
8. The arithmetic and logical response checkers use text-pattern validation and do not replace full semantic evaluation or manual review.

## 11. Key Learnings

Through this project, the following concepts were explored:

- Practical capabilities of Large Language Models.
- Prompt engineering and structured instructions.
- Hallucination and uncertainty handling.
- Knowledge limitations and cutoff awareness.
- Context-based information retrieval.
- Arithmetic and logical reasoning limitations.
- Automated testing of generated code.
- Responsible AI safeguards for business applications.

## 12. Conclusion

This project demonstrates how Large Language Models can perform tasks such as summarisation, classification, information extraction, translation and code generation.

Gemini achieved 25/25 (100%) in the five selected capability experiments.

The enhanced prime-checking implementation, based on the Gemini-generated algorithm, passed all 15 pytest test cases, including three additional input-validation tests.

However, the hallucination and reasoning experiments demonstrate that LLMs can produce unsupported information and inconsistent answers.

Reliable AI applications should therefore combine model capabilities with human review, input validation, output validation, trusted information sources, data protection and continuous monitoring.

**The key learning is that LLMs are useful tools, but their outputs should be verified before being used for important business decisions.**

## 13. Author

**Kalyana Sundar**

GitHub: [kalyanasundar66](https://github.com/kalyanasundar66)

Project Repository:

[Week4 Assessment – Capabilities and Limitations Lab](https://github.com/kalyanasundar66/Week4_Assessment-Task-2-Capabilities-and-Limitations-Lab)

---

*This project was developed as part of a practical LLM capabilities and limitations assessment.*