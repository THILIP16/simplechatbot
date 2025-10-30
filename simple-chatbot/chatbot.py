# chatbot.py

def chatbot_response(user_input, history=None):
    user_input = user_input.lower()

    # Keep basic rules
    if "hello" in user_input or "hi" in user_input:
        response = "Hello! How can I help you today?"
    elif "how are you" in user_input:
        response = "I'm just a bot, but I'm doing great! How about you?"
    elif "your name" in user_input:
        response = "I'm ChatBuddy, your virtual assistant."
    elif "bye" in user_input:
        response = "Goodbye! Have a great day!"
    else:
        response = "I'm not sure I understand. Can you say that differently?"

    # Optional: reference previous messages
    if history:
        last_msg = history[-1] if len(history) > 0 else ""
        if "hello" in last_msg.lower() and "how are you" in user_input:
            response = "Hey again! I'm still great, thanks for asking!"

    return response
