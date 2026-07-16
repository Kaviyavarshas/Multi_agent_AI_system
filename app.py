from graph import graph

question = input("Enter your question: ")

result = graph.invoke(
    {
        "question": question
    }
)

print("\nFinal Answer\n")
print(result["answer"])