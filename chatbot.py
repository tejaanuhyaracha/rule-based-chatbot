import re

def get_bot_response(user_input):
    # Convert input to lowercase to make matching case-insensitive
    user_input = user_input.lower()
    
    # Define rules as a list of tuples: (compiled regex pattern, list of possible responses)
    # We use lists of responses so you can easily expand them later
    rules = [
        (re.compile(r'\b(hi|hello|hey|greetings)\b'), 
         "Hello! How can I help you today?"),
        
        (re.compile(r'\b(your name|who are you)\b'), 
         "I am a simple rule-based AI chatbot built for this internship task."),
        
        (re.compile(r'\b(how are you|how is it going|how\'s it going)\b'), 
         "I am functioning perfectly! Thank you for asking."),
        
        (re.compile(r'\b(help|what can you do)\b'), 
         "I can answer simple questions. Try asking about my name or how I am doing!"),
        
        (re.compile(r'\b(bye|goodbye|exit|quit)\b'), 
         "Goodbye! Good luck with your AI internship!")
    ]
    
    # Iterate through rules and find the first matching pattern
    for pattern, response in rules:
        if pattern.search(user_input):
            return response
            
    # Default fallback response if no rules match
    return "I'm sorry, I didn't quite understand that. Could you try phrasing it differently?"

def main():
    print("🤖 Chatbot: Hello! Type 'bye' or 'exit' to leave the conversation.\n")
    
    while True:
        # Take input from the human user
        user_input = input("You: ")
        
        # Check for exit condition to break the loop
        if any(word in user_input.lower() for word in ['bye', 'goodbye', 'exit', 'quit']):
            print(f"🤖 Chatbot: {get_bot_response(user_input)}")
            break
            
        # Get and print the bot's response
        response = get_bot_response(user_input)
        print(f"🤖 Chatbot: {response}\n")

if __name__ == "__main__":
    main()