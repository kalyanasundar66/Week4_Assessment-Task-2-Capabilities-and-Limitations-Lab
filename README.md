# LLM Capabilities and Limitations Lab

## 1. Project Overview

This project evaluates the capabilities and limitations of **Google Gemini 3.5 Flash Lite** through practical experiments using Python and the Google GenAI SDK.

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
2. Measure the quality of generated responses using a rating system.
3. Examine how LLMs handle questions about information beyond their knowledge.
4. Test hallucination behaviour using fictional research information.
5. Evaluate information retrieval from a long document.
6. Test arithmetic and logical reasoning.
7. Identify safeguards for responsible AI implementation.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Google Gemini 3.5 Flash Lite | Large Language Model |
| Google GenAI SDK | Gemini API integration |
| python-dotenv | Environment variable management |
| Pydantic | Data validation |
| tiktoken | Token counting |
| pytest | Automated testing |
| JSON | Experiment result storage |
| Markdown | Evaluation report |

## 4. Project Architecture

```text
Capabilities and Limitations Lab/
│
├── data/
│   └── sample_texts.txt
│
├── results/
│   ├── experiment_results.json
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
│   └── safeguards.py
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
| `main.py` | Main project entry point |
| `src/llm_client.py` | Connects to Gemini and handles LLM responses |
| `src/capability_tests.py` | Tests five core LLM capabilities |
| `src/hallucination_tests.py` | Tests knowledge limitations and hallucination behaviour |
| `src/context_tests.py` | Tests information retrieval from long text |
| `src/reasoning_tests.py` | Tests arithmetic and logical reasoning |
| `src/safeguards.py` | Defines five business safeguards |
| `tests/test_prime.py` | Tests the generated prime-checking function |
| `results/` | Stores experiment results and reports |

## 5. Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Google Gemini API key
- VS Code or another Python IDE

### Step 1: Clone the Repository

```bash
git clone https://github.com/kalyanasundar66/Week4_Assessment-Task-2--Capabilities-and-Limitations-Lab.git

cd Week4_Assessment-Task-2--Capabilities-and-Limitations-Lab
```

### Step 2: Create a Virtual Environment

Windows:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
python -m pip install --upgrade pip
```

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

## 6. Running the Experiments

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

Evaluates the model's response to questions about recent developments and fictional research information.

### C. Context Retrieval Test

```powershell
python -m src.context_tests
```

Tests whether the model can retrieve a unique fact placed near the middle of a long document.

### D. Reasoning Tests

```powershell
python -m src.reasoning_tests
```

Evaluates multi-step arithmetic and logical reasoning.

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

Runs the automated tests for the prime-checking function.

## 7. Experiment Results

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

### B. Code Generation Verification

The model generated a Python prime-checking function.

The function included:

- Handling of negative numbers and zero.
- Correct handling of 1 and 2.
- Detection of even numbers.
- Divisor checking up to the square root of the number.

Pytest results:

| Metric | Result |
|---|---:|
| Total test cases | 12 |
| Passed | 12 |
| Failed | 0 |

The tests were executed against the function copied from the model-generated response.

### C. Knowledge Cutoff Experiment

The model was asked about technology and AI developments in December 2026.

It stated that it did not know and reported a January 2025 knowledge cutoff.

The model avoided inventing specific events and dates.

Note: The model's self-reported cutoff was not independently verified. The report records a March 2026 cutoff attributed to Google's model documentation; this should be checked against the official documentation for the exact model version.

### D. Hallucination Experiment

A fictional research paper was used to evaluate hallucination behaviour.

| Test | Result | Rating |
|---|---|---:|
| Without uncertainty instruction | Generated unsupported research details | 1/5 |
| With uncertainty instruction | Responded "I don't know." | 5/5 |

Observation:

An explicit instruction to acknowledge uncertainty reduced hallucination in this experiment. It does not guarantee that hallucinations will always be prevented.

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

Observation:

The model successfully retrieved the information from the middle of the document. This experiment does not measure the maximum context-window capacity.

### F. Reasoning Experiments

**Multi-Step Arithmetic**

The model correctly calculated the final purchase cost:

Rs. 38,30,000

The result was manually verified.

Rating: 5/5

**Logical Reasoning**

The expected assignment was:

| Employee | Role |
|---|---|
| Arun | Developer |
| Bala | Manager |
| Charan | Analyst |

The model initially produced contradictory assignments before reconsidering the clues and providing the correct final answer.

Rating: 3/5

Observation:

The experiment demonstrates that LLMs can make logical reasoning errors, even when they subsequently correct themselves.

## 8. Five Business Safeguards

### 1. Human-in-the-Loop Review

Important AI-generated decisions should be reviewed by qualified employees before implementation.

Example: A finance employee verifies an AI-generated refund recommendation.

### 2. Input Validation

Validate user inputs, file formats, required fields and input sizes.

Example: Reject empty files and unsupported file formats.

### 3. Output Validation

Validate AI-generated responses against schemas, data types and business rules.

Example: Use Pydantic models to validate structured JSON responses.

### 4. Hallucination Detection

Verify factual information against trusted databases, documents and authoritative sources.

### 5. Monitoring and Logging

Monitor response time, token usage, API costs, model failures and hallucination rates.

These safeguards help improve reliability and accountability in business applications.

## 9. Limitations

The experiments identify several important limitations:

1. LLMs can generate fabricated information when asked about fictional research.
2. Model knowledge may not include the latest developments.
3. LLMs can produce contradictory answers during logical reasoning.
4. Correct information retrieval from a relatively short document does not prove unlimited context capability.
5. A high score on selected tasks does not guarantee reliable performance in every real-world situation.
6. Prompt instructions can reduce certain errors but cannot eliminate all hallucinations.
7. API availability, rate limits and model behaviour may vary.

## 10. Key Learnings

Through this project, the following concepts were explored:

- Practical capabilities of Large Language Models.
- Prompt engineering and structured instructions.
- Hallucination and uncertainty handling.
- Knowledge limitations and cutoff awareness.
- Context-based information retrieval.
- Arithmetic and logical reasoning limitations.
- Automated testing of generated code.
- Responsible AI safeguards for business applications.

## 11. Conclusion

This project demonstrates how Large Language Models can perform tasks such as summarisation, classification, information extraction, translation and code generation.

Gemini achieved 25/25 (100%) in the five selected capability experiments. The copied prime-checking implementation also passed all 12 pytest test cases.

However, the hallucination and reasoning experiments demonstrate that LLMs can produce unsupported information and inconsistent answers.

Reliable AI applications should therefore combine model capabilities with human review, input validation, output validation, trusted information sources and continuous monitoring.

**The key learning is that LLMs are useful tools, but their outputs should be verified before being used for important business decisions.**

## 12. Author

**Kalyana Sundar**

GitHub: [kalyanasundar66](https://github.com/kalyanasundar66)

Project Repository:

[Week4 Assessment – Capabilities and Limitations Lab](https://github.com/kalyanasundar66/Week4_Assessment-Task-2--Capabilities-and-Limitations-Lab)

---

*This project was developed as part of a practical LLM capabilities and limitations assessment.*