import re
import random

def get_response(user_input):
    """
    Generate a response based on user input using simple pattern matching.
    """
    
    # Define rules as a dictionary of patterns (regex) and responses
    rules = {
        r'hello|hi|hey': ["Hello!", "Hi there!", "Hey!"],
        r'how are you': ["I'm doing well, thank you!", "I'm a bot, but I'm functioning perfectly."],
        r'what is your name': ["I am a simple chatbot.", "You can call me Chatbot."],
        r'bye|exit|quit': ["Goodbye!", "See you later!", "Bye!"],
        r'help': ["I can respond to basic greetings and questions. Try asking 'how are you'."],
        r'.*': ["I'm sorry, I don't understand that.", "Can you please rephrase?", "I'm still learning."]
    }

    user_input = user_input.lower()
    
    for pattern, responses in rules.items():
        if re.search(pattern, user_input):
            return random.choice(responses)
            
    return "I'm not sure what you mean."

def main():
    print("Welcome to the Simple Chatbot! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print(f"Bot: {response}")
        
        if re.search(r'bye|exit|quit', user_input.lower()):
            break

if __name__ == "__main__":
    main()
