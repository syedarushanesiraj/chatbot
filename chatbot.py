

print("Welcome to SimpleChat! Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "bye":
        print("Chatbot: Goodbye! Have a great day!")
        break

    elif "hello" in user_input or "hi" in user_input:
        print("Chatbot: Hello! How can I help you today?")

    elif "how are you" in user_input:
        print("Chatbot: I'm just a program, but I'm doing great!")

    elif "your name" in user_input:
        print("Chatbot: I am SimpleChat, your rule-based assistant.")

    elif "python" in user_input:
        print("Chatbot: Python is a powerful programming language used for AI, ML, web apps, and more.")

    elif "help" in user_input:
        print("Chatbot: Sure! You can ask me about Python, greetings, or general questions.")

    else:
        print("Chatbot: Sorry, I don't understand that. Try asking something else.")
