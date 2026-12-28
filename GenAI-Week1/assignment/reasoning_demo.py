
"""
WriteGenius AI
Assignment 4: LLM Problem-Solving Demonstration

Demonstrates an LLM giving a clear, verifiable explanation.
"""

import os
from google import genai
from google.genai import types

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.1-flash")


def solve_problem(problem):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "Please configure your GEMINI_API_KEY first."
        )

    client = genai.Client(api_key=api_key)

    prompt = f"""
    You are a mathematical problem-solving assistant.

    Solve the following problem and provide a clear explanation.

    Structure your answer using these sections:

    1. Understand the Problem
    2. Important Information
    3. Formula or Method
    4. Step-by-Step Calculation
    5. Final Answer
    6. Verification

    Show useful, verifiable steps.
    Do not reveal private internal reasoning.

    Problem:
    {problem}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2,
            max_output_tokens=1200
        )
    )

    return response.text or "No response received."


if __name__ == "__main__":

    sample_problem = """
    A notebook costs Rs. 80.
    The shopkeeper gives a discount of 15%.
    Calculate the final selling price.
    """

    print("=" * 60)
    print("       LLM PROBLEM SOLVING DEMONSTRATION")
    print("=" * 60)

    print("\nProblem:", sample_problem)

    try:
        answer = solve_problem(sample_problem)

        print("\nAI GENERATED EXPLANATION")
        print("-" * 50)
        print(answer)

    except Exception as error:
        print("\nError:", error)
