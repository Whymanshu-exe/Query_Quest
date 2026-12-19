from backend.llm import get_response


def main():
    print("QUERY QUEST AI")


    while True:
        question = input("\nYou:")

        if question.lower() in ["exit","quit"]:
            print("Goodbye!!")
            break

        answer = get_response(question)
        print("\nQuery Quest:",answer)



if __name__ == "__main__":
    main()
