# AI Chatbot Using Python

A simple AI-powered chatbot built using Python. It uses OpenRouter API to generate responses and MongoDB Atlas to store chat history.

## Features
- AI-generated responses to user queries
- Chat history storage using MongoDB Atlas
- View previous conversations
- Export chat history to JSON
- Clear terminal screen
- Exit command

## Technologies Used
- Python
- OpenRouter API
- MongoDB Atlas
- PyMongo
- Requests

## Installation

1. Clone this repository.
2. Install the required libraries:

   `pip install -r requirements.txt`

3. Create a `.env` file using the format provided in `.env.example`.
4. Add your OpenRouter API key and MongoDB connection URL to the `.env` file.
5. Run the chatbot:

   `python main.py`

## Commands
- `History` – View chat history
- `Export` – Export chats to JSON
- `Clear` – Clear the terminal screen
- `Exit` – Exit the chatbot