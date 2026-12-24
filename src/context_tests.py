
from src.llm_client import LLMClient
from src.save import save


class ContextTests:
    """Test LLM context retrieval at different context lengths."""

    def __init__(self):
        self.llm = LLMClient()

    def context_retrieval_test(self):
        """Original short-context baseline test."""

        print("\nSHORT CONTEXT RETRIEVAL TEST")
        print("=" * 60)

        document_parts = []

        for i in range(1, 21):
            document_parts.append(
                f"Section {i}: The company completed business "
                f"operations and financial reviews during "
                f"reporting period {i}."
            )

        secret_code = "SKYBLUE-7291"

        document_parts.append(
            "IMPORTANT RECORD: The secret verification code is "
            f"{secret_code}."
        )

        for i in range(21, 41):
            document_parts.append(
                f"Section {i}: The organization continued "
                f"its operational and financial activities "
                f"during the year."
            )

        long_document = "\n".join(document_parts)

        prompt = f"""
Read the following document carefully.

Find the secret verification code.

Return only the exact verification code.

DOCUMENT:

{long_document}
"""

        result = self.llm.generate_response(
            prompt=prompt,
            temperature=0
        )

        response = result.get("response") or ""

        fact_position = long_document.find(secret_code)

        position_percentage = (
            fact_position / len(long_document)
        ) * 100

        correct = (
            result.get("status") == "success"
            and secret_code in response
        )

        context_result = {
            "test": "Short Context Retrieval",
            "prompt": prompt,
            "expected": secret_code,
            "actual_response": response,
            "correct": correct,
            "status": result.get("status"),
            "model": result.get("model"),
            "document_characters": len(long_document),
            "fact_position_percentage": round(
                position_percentage, 2
            ),
            "input_tokens": result.get("input_tokens"),
            "output_tokens": result.get("output_tokens"),
            "error": result.get("error")
        }

        print("Status:", context_result["status"])
        print("Expected:", secret_code)
        print("Actual:", response)
        print("Input Tokens:", context_result["input_tokens"])
        print("Retrieval Correct:", correct)

        save("context_results.json", context_result)

        print("\nSaved: results/context_results.json")

        return context_result

    def long_context_retrieval_test(self):
        """Test retrieval from an approximately 32,000-token document."""

        print("\nLONG CONTEXT RETRIEVAL TEST")
        print("=" * 60)

        document_parts = []

        # Create 400 sections before the target fact.
        for i in range(1, 401):
            document_parts.append(
                f"Section {i}: During the quarterly operational "
                f"review, the regional team examined inventory "
                f"movements, supplier performance, customer "
                f"service response times, compliance documentation, "
                f"and monthly financial indicators for the "
                f"reporting period."
            )

        # Insert the unique fact near the middle.
        secret_code = "LONGCTX-58321"

        document_parts.append(
            "CONFIDENTIAL VERIFICATION RECORD: "
            f"The unique verification code is {secret_code}. "
            "This value must be retrieved exactly."
        )

        # Create 400 sections after the target fact.
        for i in range(401, 801):
            document_parts.append(
                f"Section {i}: During the quarterly operational "
                f"review, the regional team examined inventory "
                f"movements, supplier performance, customer "
                f"service response times, compliance documentation, "
                f"and monthly financial indicators for the "
                f"reporting period."
            )

        long_document = "\n".join(document_parts)

        prompt = f"""
Read the entire document carefully.

Find the unique verification code recorded near the middle.

Return only the exact verification code.
Do not provide an explanation or additional text.

DOCUMENT:

{long_document}
"""

        result = self.llm.generate_response(
            prompt=prompt,
            temperature=0
        )

        response = result.get("response") or ""

        fact_position = long_document.find(secret_code)

        position_percentage = (
            fact_position / len(long_document)
        ) * 100

        correct = (
            result.get("status") == "success"
            and secret_code in response
        )

        context_result = {
            "test": "Long Context Retrieval",
            "prompt": prompt,
            "expected": secret_code,
            "actual_response": response,
            "correct": correct,
            "status": result.get("status"),
            "model": result.get("model"),
            "document_characters": len(long_document),
            "document_sections": 800,
            "fact_position_percentage": round(
                position_percentage, 2
            ),
            "input_tokens": result.get("input_tokens"),
            "output_tokens": result.get("output_tokens"),
            "error": result.get("error")
        }

        print("Status:", context_result["status"])
        print("Model:", context_result["model"])
        print("Expected:", secret_code)
        print("Actual:", response)
        print("Document Characters:", len(long_document))
        print("Document Sections:", 800)
        print(
            "Fact Position:",
            f"{position_percentage:.2f}%"
        )
        print("Input Tokens:", context_result["input_tokens"])
        print("Output Tokens:", context_result["output_tokens"])
        print("Retrieval Correct:", correct)

        save("long_context_results.json", context_result)

        print("\nSaved: results/long_context_results.json")

        return context_result


if __name__ == "__main__":

    tests = ContextTests()

    tests.context_retrieval_test()
    tests.long_context_retrieval_test()
