import re

from src.llm_client import LLMClient


class ReasoningTests:
    """Test LLM arithmetic and logical reasoning."""

    def __init__(self):
        self.llm = LLMClient()

    @staticmethod
    def check_arithmetic_answer(response, expected_answer):
        """
        Check the last numerical amount on a final-answer-related line.

        Supports formats such as:
        - Final cost: 3830000
        - Final answer: 3,830,000
        - Total cost: Rs. 38,30,000

        Rejects incorrect final amounts even if the expected amount
        appears earlier in the explanation.
        """

        if not response:
            return False

        keywords = (
            "final",
            "answer",
            "therefore",
            "hence",
            "grand total",
            "total cost",
            "total amount"
        )

        answer_amounts = []

        for line in response.splitlines():

            normalized_line = line.lower()

            if any(keyword in normalized_line for keyword in keywords):

                amounts = re.findall(
                    r"(?<!\d)\d[\d,]*(?!\d)",
                    line
                )

                if amounts:
                    answer_amounts.extend(amounts)

        if not answer_amounts:
            return False

        try:
            final_amount = int(
                answer_amounts[-1].replace(",", "")
            )

            return final_amount == expected_answer

        except ValueError:
            return False

    @staticmethod
    def check_logic_assignments(response, expected_answer):
        """
        Check explicit employee-role assignments.

        Supported formats:
        - Arun is Developer
        - Arun: Developer
        - Arun | Developer
        - Arun Developer
        - Developer: Arun

        Rejects missing and contradictory assignments.
        """

        if not response:
            return False

        assignments = set()

        for employee in expected_answer:

            for role in expected_answer.values():

                employee_pattern = re.escape(employee)
                role_pattern = re.escape(role)

                # Employee followed by role.
                employee_first = re.search(
                    rf"\b{employee_pattern}\b\s*"
                    rf"(?:is\s+(?:the\s+)?|[:|]\s*|-+\s*|\s+)"
                    rf"\b{role_pattern}\b",
                    response,
                    re.IGNORECASE
                )

                # Role followed by employee.
                role_first = re.search(
                    rf"\b{role_pattern}\b\s*:\s*"
                    rf"\b{employee_pattern}\b",
                    response,
                    re.IGNORECASE
                )

                if employee_first or role_first:
                    assignments.add((employee, role))

        expected_assignments = {
            (employee, role)
            for employee, role in expected_answer.items()
        }

        return assignments == expected_assignments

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

        print("Status:", result.get("status"))
        print("Model:", result.get("model"))

        response = result.get("response") or ""

        print("\nLLM Response:")
        print(response)

        print("\nInput tokens:", result.get("input_tokens"))
        print("Output tokens:", result.get("output_tokens"))

        # Manual calculation.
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
        print("Manually Calculated Final Cost:", final_cost)

        manual_correct = final_cost == expected_answer

        response_correct = self.check_arithmetic_answer(
            response,
            expected_answer
        )

        correct = (
            result.get("status") == "success"
            and manual_correct
            and response_correct
        )

        print("\nManual Calculation Correct:", manual_correct)
        print("LLM Arithmetic Correct:", correct)

        return {
            "test": "Arithmetic",
            "expected_answer": expected_answer,
            "actual_response": response,
            "manual_answer": final_cost,
            "manual_correct": manual_correct,
            "correct": correct,
            "status": result.get("status")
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

        print("Status:", result.get("status"))
        print("Model:", result.get("model"))

        response = result.get("response") or ""

        print("\nLLM Response:")
        print(response)

        print("\nExpected Answer:")

        for employee, role in expected_answer.items():
            print(f"{employee}: {role}")

        correct = (
            result.get("status") == "success"
            and self.check_logic_assignments(
                response,
                expected_answer
            )
        )

        print("\nLogic Correct:", correct)

        return {
            "test": "Logic Puzzle",
            "expected_answer": expected_answer,
            "actual_response": response,
            "correct": correct,
            "status": result.get("status")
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