from retrieval import retrieve


while True:

    question = input("\nQuestion: ")

    if question.lower() == "exit":
        break

    results = retrieve(question)

    if not results:
        print("No relevant information found.")
        continue

    for score, chunk in results:

        print(f"\nScore: {score}")
        print("-" * 40)
        print(chunk[:300])