def get_chatbot_response(user_input):
    # Convert input to lowercase to handle inputs like "Hello" or "HELLO"
    user_input = user_input.lower().strip()
    
    # Rule-based logic using if-elif-else
    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "I'm sorry, I don't understand that. Try saying 'hello', 'how are you', or 'bye'."

def start_chatbot():
    print("Chatbot: Hello! Type 'bye' to exit the chat.")
    
    # Continuous loop for user input/output
    while True:
        user_message = input("You: ")
        
        # Get response from the function
        response = get_chatbot_response(user_message)
        
        print(f"Chatbot: {response}")
        
        # Break the loop if the user wants to leave
        if user_message.lower().strip() == "bye":
            break

# Start the chatbot application
start_chatbot()