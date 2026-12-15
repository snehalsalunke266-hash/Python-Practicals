import re

rules = {
    r'\b(hi|hello)\b': 'Hello!',
    r'how are you': 'I am fine!',
    r'your name': 'I am an AI chatbot.',
    r'\bhelp\b': 'How can I help you?'
}

while True:
    msg = input("You: ").lower()

    if msg == "bye":
        print("Bot: Goodbye!")
        break

    for pattern,response in rules.items():
        if re.search(pattern,msg):
            print("Bot:",response)
            break
    else:
        print("Bot: Sorry, I don't understand.")
