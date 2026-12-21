

def bot(message):
    answer = "Hello, I am a jarvis. How can I help you?"
    return answer

def main():
    message = input("You: ")
    answer = bot(message)
    print("Jarvis: " + answer)

if __name__ == "__main__":
    main()