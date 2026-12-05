from src.rag import answer_question


def main():
    print("University AI Student Assistant")
    print("Type 'exit' to stop.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        result = answer_question(question)

        print("\nAssistant:")
        print(result["answer"])

        print("\nSources:")
        for source in result["sources"]:
            print("-", source)

        print()


if __name__ == "__main__":
    main()