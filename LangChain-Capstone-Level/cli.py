"""Run with: python cli.py"""
from rag import BankAssistant, new_memory


def main():
    print("Loading banking assistant...")
    assistant = BankAssistant()
    memory = new_memory()
    print("Ready. Type exit to quit or reset to clear memory.")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() == "exit":
            break
        if question.lower() == "reset":
            memory.clear()
            print("Memory cleared.")
            continue
        if not question:
            continue
        try:
            answer, sources, query = assistant.ask(question, memory)
            print("Assistant:", answer)
            print("Search query:", query)
            print("Retrieved FAQs:", ", ".join(id for id, doc in sources))
        except Exception as error:
            print("Request failed:", type(error).__name__)


if __name__ == "__main__":
    main()
