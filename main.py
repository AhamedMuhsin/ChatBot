import os
import dotenv
from openai import OpenAI

dotenv.load_dotenv()

llm = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

messages = [{"role": "system", "content": "your name is Jarvis. always introduce yourself as Jarvis. You are a helpful assistant genrator response in short funny vity way."}]

total_tokens = 0

def bot(message):
    global total_tokens
    messages.append({"role": "user", "content": message})
    response = llm.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )

    response_text = response.choices[0].message.content
    messages.append({"role": "assistant", "content": response_text})

    total_tokens += response.usage.total_tokens

    return response_text


def chat():
    while True:
        message = input("Ask Anything: (enter 'q' to quit): ").strip().lower()
        if message == 'q':
            print("Exiting...")
            break

        answer = bot(message)
        print(answer)


def main():
    chat()
    print(f"Total tokens used: {total_tokens}")


if __name__ == "__main__":
    main()
