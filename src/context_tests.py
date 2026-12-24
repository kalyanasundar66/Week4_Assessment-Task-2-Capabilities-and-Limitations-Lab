from src.llm_client import LLMClient


class ContextTests:
    """Test LLM context retrieval."""

    def __init__(self):
        self.llm = LLMClient()

    def context_retrieval_test(self):

        print("\nCONTEXT LENGTH TEST")
        print("=" * 60)

        document_parts = []

        # Create the beginning of the document
        for i in range(1, 21):

            document_parts.append(
                f"Section {i}: "
                f"The company completed business "
                f"operations and financial reviews "
                f"during reporting period {i}."
            )

        # Insert unique fact in the middle
        secret_code = "SKYBLUE-7291"

        document_parts.append(
            "IMPORTANT RECORD: "
            f"The secret verification code is "
            f"{secret_code}."
        )

        # Add more document content
        for i in range(21, 41):

            document_parts.append(
                f"Section {i}: "
                f"The organization continued "
                f"its operational and financial "
                f"activities during the year."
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

        print("Status:", result["status"])
        print("Model:", result["model"])

        print("\nExpected Answer:", secret_code)

        print("\nActual Answer:")
        print(result["response"])

        # Calculate the fact position in the document
        fact_position = long_document.find(secret_code)

        position_percentage = (
            fact_position / len(long_document)
        ) * 100

        print("\nDocument Characters:", len(long_document))

        print(
            "Secret Fact Position:",
            f"{position_percentage:.2f}%"
        )

        print("\nInput Tokens:", result["input_tokens"])
        print("Output Tokens:", result["output_tokens"])

        print("Error:", result.get("error"))

        if result["response"]:

            correct = (
                secret_code in result["response"]
            )

            print("\nRetrieval Correct:", correct)


if __name__ == "__main__":

    tests = ContextTests()

    tests.context_retrieval_test()