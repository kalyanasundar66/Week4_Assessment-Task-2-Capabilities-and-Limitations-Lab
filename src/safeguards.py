
class BusinessSafeguards:
    """Five safeguards for reliable business LLM applications."""

    def __init__(self):

        self.safeguards = [

            {
                "id": 1,
                "name": "Human-in-the-Loop Review",
                "description": (
                    "Important AI-generated decisions must "
                    "be reviewed by qualified human employees "
                    "before approval or execution."
                ),
                "example": (
                    "A finance employee verifies an AI-generated "
                    "refund recommendation before processing."
                )
            },

            {
                "id": 2,
                "name": "Input Validation",
                "description": (
                    "Validate user inputs, file formats, "
                    "input lengths and required fields before "
                    "sending information to the LLM."
                ),
                "example": (
                    "Reject empty resumes, unsupported files "
                    "and excessively large inputs."
                )
            },

            {
                "id": 3,
                "name": "Output Validation",
                "description": (
                    "Validate LLM-generated responses using "
                    "predefined schemas, data types and "
                    "business rules."
                ),
                "example": (
                    "Use Pydantic to validate extracted "
                    "customer information and JSON responses."
                )
            },

            {
                "id": 4,
                "name": "Hallucination Detection",
                "description": (
                    "Verify factual AI-generated information "
                    "against trusted databases, documents "
                    "and authoritative sources."
                ),
                "example": (
                    "Verify research references and financial "
                    "information before displaying them to users."
                )
            },

            {
                "id": 5,
                "name": "Monitoring and Logging",
                "description": (
                    "Monitor model performance, response time, "
                    "token usage, API costs and failure rates."
                ),
                "example": (
                    "Record failed API requests and track "
                    "hallucination rates during evaluation."
                )
            }
        ]

    def display_safeguards(self):

        print("\n")
        print("=" * 65)
        print("FIVE BUSINESS SAFEGUARDS FOR LLM APPLICATIONS")
        print("=" * 65)

        for safeguard in self.safeguards:

            print(
                f"\n{ safeguard['id'] }. "
                f"{ safeguard['name'] }"
            )

            print(
                "Description:",
                safeguard["description"]
            )

            print(
                "Example:",
                safeguard["example"]
            )

            print("-" * 65)

    def save_safeguards(self):

        import json
        from pathlib import Path

        output_dir = (
            Path(__file__).resolve().parent.parent
            / "results"
        )

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        output_file = (
            output_dir / "business_safeguards.json"
        )

        with output_file.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.safeguards,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("\nSafeguards saved:", output_file)


if __name__ == "__main__":

    safeguards = BusinessSafeguards()

    safeguards.display_safeguards()

    safeguards.save_safeguards()
