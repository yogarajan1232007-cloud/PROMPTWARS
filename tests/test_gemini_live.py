from rag.generator import GeminiGenerator


def main():

    generator = GeminiGenerator()

    documents = [
        {
            "source": "fullstack_learning.txt",
            "text": """
            React is a JavaScript library for building
            component-based user interfaces.

            Important concepts include components,
            JSX, props, state, hooks and API integration.
            """
        }
    ]

    print("\nConnecting to Gemini...")

    response = generator.generate(
        question="Explain React components to a beginner.",
        retrieved_documents=documents,
        learner_context={
            "skill": "React",
            "target_career": "Full Stack Developer",
            "experience_level": "Beginner"
        }
    )

    print("\n========== GEMINI RESPONSE ==========\n")
    print(response)
    print("\n=====================================")


if __name__ == "__main__":
    main()