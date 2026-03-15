def chatbot():
    print("=================================")
    print("        Python Chatbot")
    print("Type 'bye' to exit the chat")
    print("=================================")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hello! How can I help you today?")

        elif user == "how are you":
            print("Bot: I am doing great! Thanks for asking.")

        elif user == "what is your name":
            print("Bot: I am a Python rule-based chatbot.")

        elif user == "who created you":
            print("Bot: I was created as part of a Python internship project.")

        elif user == "what can you do":
            print("Bot: I can chat with you and answer simple questions.")

        elif user == "help":
            print("Bot: You can ask things like:")
            print("- hello")
            print("- how are you")
            print("- what is your name")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I didn't understand that.")

chatbot()