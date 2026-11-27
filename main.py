import requests
import os
from dotenv import load_dotenv

load_dotenv()

#define/load the api key into the file

api_key=os.getenv("RIOT_API_KEY")

#ask for player name and tag
game_name = input("What is your Game tag? ")
tag_line = input("What is your tagline? ")

#assign api url using my varibles request the info
api_url = f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{game_name}/{tag_line}"

headers = {
    "X-RIOT-Token": api_key
}

response = requests.get(api_url, headers=headers)

#print(response.status_code)

account_data = response.json()

print(account_data)

puuid = account_data["puuid"]

print(puuid)

"""
11/20 I started working on SummonerScope, so far i've learned about .env files and how to load them
this main.py I am loading the .env file and using input to define the variables and use them in the api_url
i use print statements to verify getting the information and that was successful


"""