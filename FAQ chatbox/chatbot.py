print("===== FAQ Chatbot =====")

while True:

    user = input("\nYou: ").lower()

    if user == "hello":
        print("Bot: Hello! How can I help you?")

    elif user == "what is your name":
        print("Bot: I am FAQ Chatbot.")

    elif user == "how are you":
        print("Bot: I am fine.")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")