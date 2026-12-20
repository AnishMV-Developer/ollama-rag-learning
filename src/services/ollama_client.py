from langchain_core.messages import HumanMessage, AIMessage
from langchain_ollama import ChatOllama


class OllamaClient:

    def __init__(self, model_name: str, history_turns: int = 5):
        self.llm = None
        self.model_name = model_name
        self.chat_history = []
        self.history_turns = history_turns

    def connect(self):
        """
        Connect to Ollama and validate model availability.
        """
        try:
            self.llm = ChatOllama(
                model=self.model_name,
            )
            return True
        except Exception as e:
            print("\n❌ Failed to connect to Ollama")
            print(f"Error: {e}")
            print("\nPossible causes:")
            print("1. Ollama is not running")
            print("2. Model is not installed")
            print("3. Model name in .env is incorrect")
            print("4. Ollama service failed to start")
            return False

    def clear_history(self):
        self.chat_history.clear()

    def show_history(self):
        for message in self.chat_history:
            if isinstance(message, HumanMessage):
                print(f"You: {message.content}")

            elif isinstance(message, AIMessage):
                print(f"AI: {message.content}")

    def ask(self, question: str):
        """
        Send a prompt to Ollama.
        """
        if not self.llm:
            raise RuntimeError("Ollama client not connected.")

        response = self.llm.invoke(question)
        return response.content

    def stream(self, question: str):
        if not self.llm:
            raise RuntimeError("Ollama client not connected.")
        try:
            for chunk in self.llm.stream(question):
                yield chunk.content
        except Exception as e:
            raise RuntimeError(f"Streaming failed: {e}")

    def stream_with_history(self, question: str):
        if not self.llm:
            raise RuntimeError("Ollama client not connected.")
        try:
            self.chat_history.append(HumanMessage(content=question))
            full_response = ""
            messages = self._get_recent_messages()
            for chunk in self.llm.stream(
                    messages,
            ):  # send only the most recent messages
                token = chunk.content
                full_response += token
                yield token
            self.chat_history.append(AIMessage(content=full_response))
        except Exception as e:
            raise RuntimeError(f"stream_with_history failed: {e}")

    def _get_recent_messages(self):
        return self.chat_history[
            -(self.history_turns * 2):
        ]

    def health_check(self):
        try:
            print("AI: Health check", self.llm.invoke("Respond with OK only").content)
            return True
        except Exception as e:
            print(f"Health check failed: {e}")
            return False

    def is_connected(self):
        return self.llm is not None

    def history_stats(self):
        total_messages = len(self.chat_history)
        total_chars = sum(
            len(msg.content)
                for msg in self.chat_history
        )
        return {
            "messages": total_messages,
            "characters": total_chars,
        }
