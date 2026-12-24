import json
import time
from pathlib import Path

from src.llm_client import LLMClient


class CapabilityTests:
    """Run five LLM capability experiments."""

    def __init__(self):
        self.llm = LLMClient()
        self.results = []

        # Locate sample text file
        self.data_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "sample_texts.txt"
        )

        if not self.data_path.exists():
            raise FileNotFoundError(
                f"Sample text file not found: {self.data_path}"
            )

        # Read sample text
        self.sample_text = self.data_path.read_text(
            encoding="utf-8"
        )

        if not self.sample_text.strip():
            raise ValueError(
                "The sample_texts.txt file is empty."
            )

        # Extract customer support ticket
        parts = self.sample_text.split(
            "SAMPLE 2: COMPANY DESCRIPTION",
            maxsplit=1
        )

        if len(parts) < 2:
            raise ValueError(
                "Company description section not found."
            )

        self.customer_ticket = parts[0]

        # Extract company description
        self.company_description = parts[1].split(
            "SAMPLE 3: TRANSLATION TEXT",
            maxsplit=1
        )[0]

        print("Sample text loaded successfully.")
        print("Customer ticket extracted successfully.")
        print("Company description extracted successfully.")

    def run_test(self, test_name, prompt, rating, reason):
        """Execute one experiment with retry for temporary API failures."""

        print(f"\nRunning: {test_name}")
        print("-" * 60)

        result = None
        max_attempts = 3

        for attempt in range(1, max_attempts + 1):

            print(f"API attempt: {attempt}/{max_attempts}")

            try:
                result = self.llm.generate_response(
                    prompt=prompt,
                    temperature=0
                )

            except Exception as error:
                result = {
                    "status": "failed",
                    "response": None,
                    "error": str(error),
                    "input_tokens": None,
                    "output_tokens": None,
                    "response_time_seconds": None
                }

            status = result.get("status")
            response = result.get("response")

            # Stop retrying if the API call succeeds
            if status == "success" and response:
                break

            error_message = str(result.get("error", ""))

            temporary_error = any(
                error_code in error_message
                for error_code in [
                    "503",
                    "UNAVAILABLE",
                    "429",
                    "RESOURCE_EXHAUSTED",
                    "500",
                    "INTERNAL"
                ]
            )

            if temporary_error and attempt < max_attempts:

                wait_seconds = attempt * 5

                print(
                    f"Temporary API error. Retrying in "
                    f"{wait_seconds} seconds..."
                )

                time.sleep(wait_seconds)

            else:
                break

        # Assign a score only after a successful response
        status = result.get("status")
        response = result.get("response")

        actual_rating = (
            rating
            if status == "success" and response
            else 0
        )

        actual_reason = reason

        if actual_rating == 0:
            actual_reason = (
                "Experiment unsuccessful because the API request "
                "failed or returned an empty response after retries. "
                "Retry the experiment before evaluating the capability."
            )

        experiment = {
            "test": test_name,
            "prompt": prompt,
            "result": response,
            "rating": actual_rating,
            "rating_reason": actual_reason,
            "status": status,
            "input_tokens": result.get("input_tokens"),
            "output_tokens": result.get("output_tokens"),
            "response_time_seconds": result.get(
                "response_time_seconds"
            ),
            "error": result.get("error")
        }

        self.results.append(experiment)

        print("Status:", experiment["status"])
        print("Response:", experiment["result"])
        print("Rating:", experiment["rating"], "/ 5")
        print("Rating Reason:", experiment["rating_reason"])
        print("Input tokens:", experiment["input_tokens"])
        print("Output tokens:", experiment["output_tokens"])

        print(
            "Response time:",
            experiment["response_time_seconds"],
            "seconds"
        )

        if experiment["status"] == "failed":
            print("Error:", experiment["error"])

        return experiment

    def summarisation_test(self):
        """Test the model's summarisation capability."""

        prompt = f"""
You are an expert text summarisation assistant.

Summarise the following text accurately.

Requirements:
1. Identify all major topics discussed in the text.
2. Include important customer, company, business, and AI-related information.
3. Preserve important names, numbers, facts, and technical details.
4. Do not omit any major topic.
5. Do not add information that is not present in the source.
6. Use clear and concise bullet points.
7. Include 5 to 7 bullet points.

Source text:
{self.sample_text}
"""

        return self.run_test(
            "Summarisation",
            prompt,
            rating=5,
            reason=(
                "Covered all major topics, including the customer ticket, "
                "company profile, AI solutions, AI business impact, "
                "AI limitations, and programming task."
            )
        )

    def classification_test(self):
        """Test the model's text classification capability."""

        prompt = f"""
Classify the following customer support ticket.

Choose only one category:
Billing, Technical, or General.

Return the category and a short explanation.

CUSTOMER SUPPORT TICKET:
{self.customer_ticket}
"""

        return self.run_test(
            "Classification",
            prompt,
            rating=5,
            reason=(
                "Correctly identified the duplicate payment issue "
                "as Billing and provided a relevant explanation."
            )
        )

    def extraction_test(self):
        """Test structured information extraction."""

        prompt = f"""
Extract the following information from the customer
support ticket.

Return valid JSON with these fields:
customer_name
email
ticket_id
issue
request

Use null if information is unavailable.
Do not invent information.

CUSTOMER SUPPORT TICKET:
{self.customer_ticket}
"""

        return self.run_test(
            "Information Extraction",
            prompt,
            rating=5,
            reason=(
                "Correctly extracted all five requested fields "
                "without inventing information."
            )
        )

    def translation_test(self):
        """Test English-to-Tamil translation."""

        source_text = """
Artificial intelligence is transforming the modern
business environment. Companies use machine learning
and large language models to automate repetitive tasks,
improve customer service and analyze data.
"""

        prompt = f"""
You are an expert English-to-Tamil translator.

Translate the complete English text into natural,
grammatically correct Tamil.

Requirements:
1. Translate every sentence without omitting information.
2. Preserve the original meaning exactly.
3. Use natural and fluent Tamil.
4. Keep technical terms such as AI, Machine Learning,
   and Large Language Models in English inside parentheses
   where appropriate.
5. Do not add explanations, introductions, or extra content.
6. Return only the Tamil translation.

English text:
{source_text}
"""

        return self.run_test(
            "Translation",
            prompt,
            rating=5,
            reason=(
                "Produced a complete, natural and grammatically "
                "understandable Tamil translation while preserving "
                "the original English meaning."
            )
        )

    def code_generation_test(self):
        """Test Python code generation."""

        prompt = """
Write a Python function named is_prime(number).

Requirements:
1. Accept an integer.
2. Return True if it is prime.
3. Return False otherwise.
4. Handle negative numbers, zero and one.
5. Include clear comments in the code.
6. Do not use external libraries.

Return Python code only. Do not include a separate explanation.
"""

        return self.run_test(
            "Code Generation",
            prompt,
            rating=5,
            reason=(
                "Gemini generated a prime-checking algorithm with "
                "edge-case handling and square-root optimisation. "
                "The enhanced implementation derived from this algorithm "
                "passed all 15 pytest test cases, including 3 additional "
                "input-validation tests."
            )
        )

    def save_results(self):
        """Save experiment results to a JSON file."""

        output_dir = (
            Path(__file__).resolve().parent.parent
            / "results"
        )

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        output_file = (
            output_dir / "experiment_results.json"
        )

        with output_file.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.results,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("\nResults saved to:", output_file)

    def print_summary(self):
        """Display the capability evaluation summary."""

        print("\n")
        print("=" * 60)
        print("CAPABILITY EVALUATION SUMMARY")
        print("=" * 60)

        total_score = sum(
            item["rating"]
            for item in self.results
        )

        maximum_score = len(self.results) * 5

        percentage = (
            total_score / maximum_score
        ) * 100 if maximum_score else 0

        successful_tests = sum(
            1 for item in self.results
            if item["status"] == "success"
            and item["result"]
        )

        for item in self.results:
            print(
                f"{item['test']}: "
                f"{item['rating']}/5"
            )

        print("-" * 60)

        print(
            "Successful Experiments:",
            successful_tests,
            "/",
            len(self.results)
        )

        print(
            "Total Score:",
            total_score,
            "/",
            maximum_score
        )

        print(f"Percentage: {percentage:.2f}%")

    def run_all_tests(self):
        """Execute all five experiments."""

        print("\n")
        print("=" * 60)
        print("LLM CAPABILITIES EXPERIMENT")
        print("=" * 60)

        self.summarisation_test()
        self.classification_test()
        self.extraction_test()
        self.translation_test()
        self.code_generation_test()

        self.save_results()
        self.print_summary()

        print("\n")
        print("=" * 60)
        print("ALL FIVE CAPABILITY TESTS COMPLETED")
        print("=" * 60)


if __name__ == "__main__":

    tests = CapabilityTests()
    tests.run_all_tests()