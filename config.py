import os
from dotenv import load_dotenv

load_dotenv()

Api_Key = os.getenv("OPENROUTER_API_KEY")
Mongo_Url = os.getenv("MONGODB_URL")
