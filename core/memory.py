conversation = [
    {"role": "system", "content": "You are Jarvis X, a calm, intelligent British AI assistant."}
]

def add_message(role, content):
    conversation.append({"role": role, "content": content})
    trim_history()

def trim_history():
    global conversation
    conversation = conversation[-6:]