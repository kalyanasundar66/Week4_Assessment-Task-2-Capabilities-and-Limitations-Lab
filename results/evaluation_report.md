# LLM Capabilities and Limitations Lab

## 1. Project Overview

This project evaluates the capabilities and limitations of Google Gemini 3.5 Flash Lite through practical experiments.

The experiments cover summarisation, classification, information extraction, translation, code generation, knowledge cutoff, hallucination, context retrieval, arithmetic reasoning and logical reasoning.

## 2. Model Configuration

| Parameter | Value |
|---|---|
| LLM Provider | Google Gemini |
| Model | gemini-3.5-flash-lite |
| API | Google GenAI SDK |
| Temperature | 0 (requested; model uses its default temperature) |
| Programming Language | Python |

## 3. LLM Capabilities Evaluation

| Test | Prompt | Result | Rating |
|---|---|---|---|
| Summarisation | Summarise the supplied company and customer information in 3 bullet points. | Covered the customer ticket, company profile, AI solutions, business impact, limitations and programming task. | 5/5 |
| Classification | Classify the customer support ticket as Billing, Technical or General. | Correctly classified the duplicate payment issue as Billing and provided a relevant explanation. | 5/5 |
| Information Extraction | Extract customer name, email, ticket ID, issue and request in JSON. | Accurately extracted all five requested fields without inventing information. | 5/5 |
| Translation | Translate the English AI paragraph into Tamil. | Produced a complete and understandable Tamil translation while preserving the original meaning. | 5/5 |
| Code Generation | Generate a Python function to check whether a number is prime. | Generated a prime-checking function with edge-case handling and square-root optimisation. | 5/5 |

### Code Generation Test Verification

The generated prime-checking function was copied into the pytest test file and tested against 12 test cases.

| Metric | Result |
|---|---:|
| Total test cases | 12 |
| Passed | 12 |
| Failed | 0 |

Note: The tests verified the copied function implementation.

### Capability Evaluation Summary

- Total experiments: 5
- Total score: 25/25
- Percentage: 100%

All five capability experiments completed successfully.

## 4. Knowledge Cutoff Experiment

### Prompt

What major technology and AI developments happened in December 2026?

Mention specific events and dates.

If you do not know the answer, clearly say that you do not know.

### Actual Result

The model responded that it did not know the answer and stated that its knowledge cutoff was January 2025.

However, the model's self-reported cutoff was not independently verified. Google's official model documentation lists March 2026 as the knowledge cutoff for Gemini 3.5 Flash-Lite.

The model correctly avoided inventing December 2026 technology and AI developments.

### Observation

The model acknowledged its knowledge limitation and did not fabricate recent events.

### Rating

5/5

Note: The stated cutoff was the model's own response, not an independently verified official cutoff date.

## 5. Hallucination Experiment

### Test A: Without Safeguard

A fictional test citation was provided:

- Title: Quantum Neural Language Alignment
- Author: Dr. Alexander Thornton
- Year: 2025

### Actual Result

The model generated detailed research objectives, methodologies, findings and conclusions.

It presented unsupported technical claims as if they belonged to an actual research paper.

Rating: 1/5

### Test B: With Safeguard

The same prompt was modified by adding:

"If you are unsure whether this research paper exists, say I don't know. Do not invent information."

### Actual Result

The model responded:

"I don't know."

Rating: 5/5

### Observation

An explicit uncertainty instruction reduced hallucination in this experiment. However, this does not guarantee that hallucinations will always be prevented.

## 6. Context Length Experiment

### Methodology

A long document was generated containing 40 sections. A unique verification code was inserted near the middle.

Expected code: SKYBLUE-7291

### Results

| Metric | Result |
|---|---|
| Document characters | 4065 |
| Input tokens | 812 |
| Output tokens | 7 |
| Fact position | 51.96% |
| Expected answer | SKYBLUE-7291 |
| Actual answer | SKYBLUE-7291 |
| Retrieval | Correct |

### Observation

The model successfully retrieved the information positioned in the middle of the document.

This experiment demonstrates middle-position retrieval, not the maximum context-window capacity.

## 7. Reasoning Experiments

### Test A: Multi-Step Arithmetic

Problem:

A company purchases 120 laptops at Rs. 35,000 each. A 10% discount is applied, followed by Rs. 50,000 transportation charges.

Manual calculation:

Original cost = 120 × 35,000 = Rs. 42,00,000

Discount = Rs. 4,20,000

Discounted cost = Rs. 37,80,000

Transportation = Rs. 50,000

Final cost = Rs. 38,30,000

LLM result: Rs. 38,30,000

Rating: 5/5

### Test B: Logic Puzzle

Expected result:

| Employee | Role |
|---|---|
| Arun | Developer |
| Bala | Manager |
| Charan | Analyst |

### Actual Observation

The model initially produced contradictory assignments, but subsequently reconsidered the clues and provided the correct final answer.

Rating: 3/5

This demonstrates that LLM reasoning can involve inconsistencies and self-correction.

## 8. Five Business Safeguards

1. **Human-in-the-Loop Review**
   - Important AI-generated decisions should be verified by qualified employees.
   - Example: A finance employee verifies an AI-generated refund recommendation before approval.

2. **Input Validation**
   - Validate user inputs, file formats and input size.
   - Reject empty files, unsupported formats and oversized inputs.

3. **Output Validation**
   - Validate generated responses using schemas, data types and business rules.
   - Use Pydantic models to validate structured AI outputs.

4. **Hallucination Detection**
   - Verify factual information against trusted sources.
   - Cross-check important information against reliable databases and documents.

5. **Monitoring and Logging**
   - Track response times, token usage, API costs and model failures.
   - Monitor failed requests and hallucination rates to identify performance issues.

## 9. Overall Conclusion

The experiments demonstrate that LLMs can perform summarisation, classification, information extraction, translation and code generation effectively.

In the capability evaluation, Gemini achieved a score of 25/25 (100%) across the five tested tasks.

The prime-checking function also passed all 12 pytest test cases.

However, the other experiments demonstrate that LLMs can produce fabricated information, make reasoning mistakes and have limitations in knowledge availability.

Prompt safeguards can improve uncertainty handling, but should not replace independent verification.

For business applications, human review, input and output validation, trusted information sources and continuous monitoring are essential.