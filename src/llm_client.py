
import os
import time

from dotenv import load_dotenv
from google import genai


# Load environment variables from .env
load_dotenv(override=True)


class LLMClient:
    """Common Gemini API client for all experiments."""

    def __init__(self):

        self.api_key = os.getenv("GEMINI_API_KEY")
        self.model = os.getenv("GEMINI_MODEL")

        # Validate API key
        if not self.api_key:
            raise ValueError(
                "GEMINI_API_KEY is missing from .env"
            )

        if self.api_key == "your_gemini_api_key_here":
            raise ValueError(
                "Replace the placeholder with your actual API key."
            )

        # Validate model
        if not self.model:
            raise ValueError(
                "GEMINI_MODEL is missing from .env"
            )

        # Remove accidental prefix if present
        self.model = self.model.replace(
            "GEMINI_MODEL=", ""
        ).strip()

        # Remove models/ prefix if supplied
        self.model = self.model.removeprefix("models/")

        # Initialize Gemini client
        self.client = genai.Client(
            api_key=self.api_key
        )

    def generate_response(
        self,
        prompt,
        temperature=0
    ):
        """Generate an LLM response and capture usage."""

        try:

            start_time = time.time()

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config={
                    "temperature": temperature
                }
            )

            end_time = time.time()

            # Capture token usage
            usage = getattr(
                response,
                "usage_metadata",
                None
            )

            input_tokens = None
            output_tokens = None

            if usage:

                input_tokens = getattr(
                    usage,
                    "prompt_token_count",
                    None
                )

                output_tokens = getattr(
                    usage,
                    "candidates_token_count",
                    None
                )

            return {
                "model": self.model,
                "prompt": prompt,
                "response": response.text or "",
                "response_time_seconds": round(
                    end_time - start_time,
                    3
                ),
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "status": "success",
                "error": None
            }

        except Exception as error:

            return {
                "model": self.model,
                "prompt": prompt,
                "response": None,
                "response_time_seconds": None,
                "input_tokens": None,
                "output_tokens": None,
                "status": "failed",
                "error": str(error)
            }


# Test Gemini API connection
if __name__ == "__main__":

    try:

        llm = LLMClient()

        prompt = (
            "Explain what a Large Language Model is "
            "in 3 sentences."
        )

        result = llm.generate_response(
            prompt=prompt,
            temperature=0
        )

        print("\nLLM CLIENT TEST")
        print("=" * 50)

        print("Status:", result["status"])
        print("Model:", result["model"])

        print("\nResponse:")
        print(result["response"])

        print("\nInput tokens:", result["input_tokens"])
        print("Output tokens:", result["output_tokens"])

        print(
            "Response time:",
            result["response_time_seconds"]
        )

        # Display actual API error
        print("Error:", result.get("error"))

        print("=" * 50)

    except Exception as error:

        print("\nLLM CLIENT INITIALIZATION FAILED")
        print("=" * 50)
        print("Error:", str(error))
        print("=" * 50)
