from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

def main():
    model = ChatOllama(
        model="gemma3:4b",
        stream=True  
    )

    print("Welcome! I'm your AI assistant. Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        print("Assistant: ", end="")

        # Stream the response
        for chunk in model.stream([HumanMessage(content=user_input)]):
            if chunk.content:
                print(chunk.content, end="")

        print("\n")

if __name__ == "__main__":
    main()
