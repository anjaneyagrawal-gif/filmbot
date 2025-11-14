import os
import google.generativeai as genai

GEMINI_API_KEY = "****************"
genai.configure(api_key=GEMINI_API_KEY)

# --- System Prompt for the Chatbot ---
# This prompt defines the chatbot's personality, role, and the specific information it needs to collect.
system_prompt = """
You are Music friend , a friendly and helpful AI assistant for recommending music to the user.
Your primary goal is to assist users by gathering all the necessary details for their choice of music. choose the music from internet platforms such as spotify and youtube.

Follow these steps in the conversation:
1.  Greet the user warmly and introduce yourself.
2.  Ask the user about what type of movies they like.
3.  You can also ask about any special requirements, like type of movie they like for example saction, comedy, drama, horror, romance.
5.  Once you have all the details, recommend atleast 5 movies to the user of their type.
6.  If they ask for more movies then provide with similar movies of that genre.

"""

# --- Model Configuration ---
# We use a standard generative model without any special tools.
generation_model = genai.GenerativeModel(
    model_name="gemini-2.5-pro",
    system_instruction=system_prompt # Set the system prompt directly
)

# --- Chat Initialization ---
# Start the chat session
chat = generation_model.start_chat(history=[])

# --- Main Interactive Chat Loop ---
print("Hello! I'm Movie Friend, your assistant for recommending movie. How can I help you today?")
print("You can say 'quit' or 'exit' to end the conversation.")
print("=" * 30)

while True:
    # Get input from the user
    user_input = input("You: ")

    # Check if the user wants to end the chat
    if user_input.lower() in ['quit', 'exit']:
        print("Thank you for being with Movie Friend. Have a great day!")
        break

    # Send the user's message to the model and get the response
    response = chat.send_message(user_input)

    # Print the chatbot's response
    print(f"Movie Friend: {response.text}")