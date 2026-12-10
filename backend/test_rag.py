
from rag import ask_question

while True:

    question = input("\nAsk a question (type exit to quit): ")

    if question.lower() == "exit":
        break

    try:
        result = ask_question(question)

        print("\nAI Answer:")
        print(result["answer"])

        print("\nSources:")

        for source in result["sources"]:
            print(source["filename"])

    except Exception as e:
        print("Error:", str(e))
