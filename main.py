from agent import ITSupportAgent


def main():

    agent = ITSupportAgent()

    print("=" * 50)
    print("Contoso IT Support RAG Agent")
    print("Type 'exit' to quit.")
    print("=" * 50)

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        print("\n[Agent is thinking...]")

        answer = agent.chat(question)

        print(f"\nAgent: {answer}")


if __name__ == "__main__":
    main()