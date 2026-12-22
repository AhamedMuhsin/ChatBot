import os
import dotenv
from openai import OpenAI

dotenv.load_dotenv()


class ChatBot:
    def __init__(self):
        self.llm = OpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1",
        )

        self.messages = [
            {"role": "system", "content": "your name is Jarvis. always introduce yourself as Jarvis. You are a helpful assistant genrator response in short funny vity way."}]

        self.total_tokens = 0

    def bot(self, message):
        self.messages.append({"role": "user", "content": message})
        response = self.llm.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=self.messages
        )

        response_text = response.choices[0].message.content
        self.messages.append({"role": "assistant", "content": response_text})

        self.total_tokens += response.usage.total_tokens

        return response_text

    def chat(self):
        while True:
            message = input(
                "Ask Anything: (enter 'q' to quit): ").strip().lower()
            if message == 'q':
                print("Exiting...")
                break

            answer = self.bot(message)
            print(answer)

    def report(self):
        for message in self.messages:
            print(message)

        print(f"Total tokens used: {self.total_tokens}")


def main():
    bot = ChatBot()
    bot.chat()
    bot.report()


if __name__ == "__main__":
    main()
