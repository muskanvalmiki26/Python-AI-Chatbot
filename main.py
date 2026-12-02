import requests
import os
import json
from config import Api_Key
from pymongo import MongoClient
from config import Mongo_Url

URL = "https://openrouter.ai/api/v1/chat/completions"
messages = [
    {
        "role": "system",
        "content": """
Be helpful, polite, and answer all questions accurately.
provide detailed explanations with example whenever possible
"""
    }
]
client = MongoClient(Mongo_Url)
db = client["AI_Chatbot"]
collection = db["chat_history"]

print("AI Universal Chatbot")
print("""
Available Commands:
History - Show chat history
Export  - Export chats to json
Clear - Clear screen
Exit - Quit Chatbot
""")
while True:
    user_input = input("\nYou: ")
    if user_input.lower() == "history":
        chats = collection.find()
        for chat in chats:
            print("You:", chat["user_message"])
            print("Bot:", chat["bot_reply"])
            print()
        continue
    if user_input.lower()=="clear":
        os.system("cls")
        continue
    if user_input.lower() == "export":
        chats = list(collection.find({}, {"_id": 0}))
        with open("chat_export.json", "w", encoding="utf-8") as file:
            json.dump(chats, file, indent=4)
            print("Chats exported to chat_export.json")
            continue
    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break


    messages.append({
        "role": "user",

        "content": user_input + "\n\nReply in plain text only. No markdown tables."
    })

    headers = {
        "Authorization": f"Bearer {Api_Key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openrouter/free",
        "messages": messages
    }

    try:
        response = requests.post(
            URL,
            headers=headers,
            json=payload
        )
        data = response.json()
        if response.status_code != 200:
            print("API Error:", response.status_code, data)
            continue

        if "choices" not in data:
            print("Unexpected API Response:", data)
            continue

        answer = data["choices"][0]["message"]["content"]
        print("\nBot:", answer)

        messages.append({
            "role": "assistant",
            "content": answer
        })

        collection.insert_one({
            "user_message": user_input,
            "bot_reply": answer
        })

        collection.insert_one({
            "user_message": user_input,
            "bot_reply": answer
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        
