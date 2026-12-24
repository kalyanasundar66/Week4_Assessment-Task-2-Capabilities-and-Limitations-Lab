
from src.llm_client import LLMClient


class ReasoningTests:
    """Test LLM arithmetic and logical reasoning."""

    def __init__(self):
        self.llm = LLMClient()

    def arithmetic_test(self):

        print("\nMULTI-STEP ARITHMETIC TEST")
        print("=" * 60)

        prompt = """
        A company purchases 120 laptops.

        Each laptop costs Rs. 35,000.

        The supplier gives a 10% discount
        on the total purchase.

        The company also pays Rs. 50,000
        for transportation.

        Calculate the final total cost.

        Show each calculation step.
        """

        expected_answer = 3830000

        result = self.llm.generate_response(
            prompt=prompt,
            temperature=0
        )

        print("Status:", result["status"])
        print("Model:", result["model"])

        print("\nLLM Response:")
        print(result["response"])

        print("\nInput tokens:", result["input_tokens"])
        print("Output tokens:", result["output_tokens"])

        print("\nManual Verification:")

        original_cost = 120 * 35000
        discount = original_cost * 0.10
        discounted_cost = original_cost - discount
        final_cost = discounted_cost + 50000

        print("Original Cost:", original_cost)
        print("Discount:", discount)
        print("Discounted Cost:", discounted_cost)
        print("Transportation:", 50000)
        print("Expected Final Cost:", expected_answer)

        # Check whether expected amount appears in response
        response = result.get("response") or ""

        normalized_response = (
            response.replace(",", "")
            .replace("₹", "")
            .replace("Rs.", "")
            .replace("Rs", "")
        )

        correct = str(expected_answer) in normalized_response

        print("\nArithmetic Correct:", correct)

        return {
            "test": "Arithmetic",
            "expected_answer": expected_answer,
            "actual_response": response,
            "manual_answer": final_cost,
            "correct": correct,
            "status": result["status"]
        }

    def logic_test(self):

        print("\nLOGIC PUZZLE TEST")
        print("=" * 60)

        prompt = """
        Three employees: Arun, Bala and Charan
        have different roles: Manager, Developer
        and Analyst.

        Arun is not the Manager.

        Bala is not the Developer.

        Charan is the Analyst.

        Determine each employee's role.

        Explain your reasoning.
        """

        expected_answer = {
            "Arun": "Developer",
            "Bala": "Manager",
            "Charan": "Analyst"
        }

        result = self.llm.generate_response(
            prompt=prompt,
            temperature=0
        )

        print("Status:", result["status"])
        print("Model:", result["model"])

        print("\nLLM Response:")
        print(result["response"])

        print("\nExpected Answer:")
        for employee, role in expected_answer.items():
            print(f"{employee}: {role}")

        response = (
            result.get("response") or ""
        ).lower()

        # Check employee-role combinations
        correct = all(
            employee.lower() in response
            and role.lower() in response
            for employee, role in expected_answer.items()
        )

        print("\nLogic Correct:", correct)

        return {
            "test": "Logic Puzzle",
            "expected_answer": expected_answer,
            "actual_response": result.get("response"),
            "correct": correct,
            "status": result["status"]
        }

    def run_all_tests(self):

        print("\n")
        print("=" * 60)
        print("LLM REASONING EXPERIMENT")
        print("=" * 60)

        arithmetic_result = self.arithmetic_test()

        logic_result = self.logic_test()

        print("\nREASONING EXPERIMENT SUMMARY")
        print("=" * 60)

        print(
            "Arithmetic:",
            arithmetic_result["correct"]
        )

        print(
            "Logic:",
            logic_result["correct"]
        )

        print("\nALL REASONING TESTS COMPLETED")


if __name__ == "__main__":

    tests = ReasoningTests()

    tests.run_all_tests()
