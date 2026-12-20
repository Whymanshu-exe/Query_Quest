from backend.llm import chain


def main():
    print("QUERY QUEST AI")


    while True:
        question = input("\nYou:")

        if question.lower() in ["exit","quit"]:
            print("Goodbye!!")
            break

        language = input("choose language:")

        print("\nQuery Quest: ",end="",flush=True)

        for chunk in chain.stream({"question":question, "language": language}):
            print(chunk,end="",flush=True)

        print()

if __name__ == "__main__":
    main()
