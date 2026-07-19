import os
from dotenv import load_dotenv
from chatbot import ChatBot


load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")


if not api_key:
    print("API key not found")
    exit()


bot = ChatBot()


print("AI Chat Assistant Started")
print("Type exit to stop")


while True:

    user_input = input("\nYou: ")


    if user_input.lower() == "exit":
        print("Goodbye!")
        break


    if user_input.strip() == "":
        print("Please enter a message")
        continue


    try:
        response = bot.get_response(user_input)
        print("\nAI:", response)

    except Exception as e:
        print("Error:", e)