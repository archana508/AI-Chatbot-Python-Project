import random

print("========== AI Customer Support Chatbot ==========")
print("Type 'bye' to exit.\n")

# Chatbot responses
responses = {
    "hello": [
        "Hi there!",
        "Hello!",
        "Hey! How can I help you?"
    ],

    "hi": [
        "Hello!",
        "Hi!",
        "Welcome!"
    ],

    "how are you": [
        "I'm fine!",
        "Doing great!",
        "I am good, thank you!"
    ],

    "how r u": [
        "I'm doing great!",
        "I am fine!"
    ],

    "who are you": [
        "I am an AI Customer Support Chatbot.",
        "I am a virtual assistant created using Python."
    ],

    "what is your name": [
        "My name is SupportBot.",
        "You can call me AI Chatbot."
    ],

    "are you human": [
        "No, I am an AI chatbot.",
        "I am a virtual assistant."
    ],

    "i like you": [
        "Thank you so much!",
        "That's very kind of you!"
    ],

    "services": [
        "We provide customer support services.",
        "We help customers with their queries."
    ],

    "help": [
        "Sure! Please tell me your issue.",
        "I'm here to help you."
    ],

    "thank you": [
        "You're welcome!",
        "Happy to help!"
    ],

    "bye": [
        "Goodbye!",
        "Have a nice day!",
        "See you again!"
    ]
}

# Chat loop
while True:
    user_input = input("You: ").lower()

    if user_input == "bye":
        print("Bot:", random.choice(responses["bye"]))
        break

    found = False

    for key in responses:
        if key in user_input:
            print("Bot:", random.choice(responses[key]))
            found = True
            break

    if not found:
        print("Bot: Sorry, I didn't understand that.")