from src.config.settings import MODEL_NAME
from src.services.ollama_client import OllamaClient
from src.version import __version__


def main():
    print("=" * 50)
    print("Ollama RAG Learning")
    print("Version: ", __version__)
    print("-" * 50)
    print("\t\t\tLocal AI Chat Ollama")
    print("-" * 50)
    print("Type:")
    print("\texit    -> Quit")
    print("\tclear   -> Clear memory")
    print("\thistory -> Show history")
    print("\tstats   -> Show history statistics")
    print("=" * 50)

    client = OllamaClient(MODEL_NAME)

    if not client.connect():
        return

    if client.health_check():
        print("✅ Ollama available")
    else:
        print("❌ Ollama unavailable")

    while True:
        try:
            question = input("You: ").strip()
            if not question:
                print("🟡 Please enter a question.")
                continue

            if question.lower() in ["exit", "quit", "q", "e"]:
                print("AI:👋Goodbye!")
                break

            if question.lower() in ["clear", "clear memory"]:
                client.clear_history()
                print("✅ Chat memory cleared")
                continue

            if question.lower() in ["history", "show history"]:
                client.show_history()
                continue

            if question.lower() in ["stats", "show history statistics"]:
                print(client.history_stats())
                continue

            print("AI:")
            for token in client.stream_with_history(question):
                print(token, end="", flush=True)
            print("\n")
        except KeyboardInterrupt:
            print("\n\n👋 Program terminated by user.")
            break
        except Exception as e:
            print(f"\n❌ Error generating response: {e}")


if __name__ == "__main__":
    main()

# Questions to Try
# Ask:
# Explain SQL JOINs simply.
# What is MongoDB?
# Write a Python function to find duplicates.
# Create a PostgreSQL table for customers.
# What is LangChain?
# =============================================
# What You Learn in Project 1
# ✅ Virtual environments
# ✅ .env files
# ✅ Configuration management
# ✅ LangChain basics
# ✅ Ollama integration
# ✅ Interactive chat loop
# ✅ Local LLMs
# ✅ Add error handling for Ollama connection failures
# ✅ Add streaming output to the chat loop