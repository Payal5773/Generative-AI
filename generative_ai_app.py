"""Simple Generative AI application for the EduQuest assignment.

The program uses the OpenAI Python SDK and Responses API to answer
user questions with a structured prompt.
"""

import os
from openai import OpenAI

MODEL = os.getenv("OPENAI_MODEL", "gpt-5")

SYSTEM_INSTRUCTIONS = """
You are a helpful Generative AI study assistant.

Your job is to answer the user's question clearly and accurately.
Follow these prompt-engineering rules:
1. Start with a direct answer.
2. Explain technical ideas in simple language.
3. Give a practical example when useful.
4. Use short sections or bullet points when they improve readability.
5. If you are uncertain, say so instead of inventing facts.
6. For programming questions, provide safe and understandable guidance.
""".strip()


def get_client() -> OpenAI:
    """Create an OpenAI client using the OPENAI_API_KEY environment variable."""
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError(
            "OPENAI_API_KEY is not set. Configure the environment variable "
            "before running the application."
        )
    return OpenAI()


def generate_response(client: OpenAI, user_prompt: str) -> str:
    """Send a prompt to the selected GPT model and return its text response."""
    response = client.responses.create(
        model=MODEL,
        instructions=SYSTEM_INSTRUCTIONS,
        input=user_prompt,
    )
    return response.output_text


def main() -> None:
    """Run the interactive command-line application."""
    print("=" * 60)
    print("Generative AI Study Assistant")
    print(f"Model: {MODEL}")
    print("Type 'exit' to quit.")
    print("=" * 60)

    client = get_client()

    while True:
        user_prompt = input("\nYou: ").strip()

        if user_prompt.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        if not user_prompt:
            print("Please enter a question.")
            continue

        try:
            answer = generate_response(client, user_prompt)
            print(f"\nAI: {answer}")
        except Exception as exc:
            print(f"\nError: {exc}")


if __name__ == "__main__":
    main()
