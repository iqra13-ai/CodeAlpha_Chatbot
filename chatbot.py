def get_response(message):
    msg = message.lower().strip()

    if "hello" in msg or msg == "hi":
        return "Hi!"
    elif "how are you" in msg:
        return "I'm fine, thanks!"
    elif "bye" in msg:
        return "Goodbye!"
    elif "your name" in msg:
        return "I'm a simple Python chatbot."
    elif "python" in msg:
        return "Python is a programming language."
    else:
        return "Sorry, I didn't understand that."


def chat():
    print("Chatbot: Hello! Type 'bye' to exit.")
    while True:
        user = input("You: ")
        reply = get_response(user)
        print("Chatbot:", reply)
        if "bye" in user.lower():
            break


chat()