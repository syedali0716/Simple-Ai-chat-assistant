# Simple AI Chat Assistant

## Project Description

Simple AI Chat Assistant is a Python-based chatbot that uses the OpenAI API to interact with users. The chatbot accepts user input, generates AI-powered responses, maintains conversation history, and continues chatting until the user exits.

---

## Features

- Interactive command-line chatbot
- Uses OpenAI Large Language Model (LLM)
- Maintains conversation history
- Handles empty user input
- Handles API and runtime errors gracefully
- Secure API key management using a .env file

---

## Installation

1. Clone the repository:

bash
git clone https://github.com/YOUR_USERNAME/Simple-AI-Chat-Assistant.git


2. Navigate to the project folder:

bash
cd Simple-AI-Chat-Assistant


3. Install the required packages:

bash
pip install -r requirements.txt


4. Create a .env file and add your OpenAI API key:

env
OPENAI_API_KEY=your_api_key_here


---

## Dependencies

- Python 3.13 or later
- openai
- python-dotenv

---

## How to Run

Run the following command:

bash
python app.py


The chatbot will start, and you can begin chatting.

Type:


exit


to end the conversation.

---

## Project Structure


Simple-AI-Chat-Assistant/
│
├── app.py
├── chatbot.py
├── .env
├── .gitignore
├── requirements.txt
├── README.md


---

## Screenshot

Example:


AI Chat Assistant Started
Type exit to stop

You: What is Artificial Intelligence?

AI: Artificial Intelligence (AI) is the simulation of human intelligence by machines.

You: exit

Goodbye!


---

## Author

Syed Ali
