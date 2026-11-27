import os
from dotenv import load_dotenv

#load the environement variables from the .env file
load_dotenv()

api_key = os.getenv("RIOT_API_KEY")

if api_key:
    print("API key loaded successfully")
else:
    print("APit key not found")