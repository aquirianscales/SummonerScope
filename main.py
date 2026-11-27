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

#print(account_data)

puuid = account_data["puuid"]

#print(puuid)

"""
11/20 I started working on SummonerScope, so far i've learned about .env files and how to load them
this main.py I am loading the .env file and using input to define the variables and use them in the api_url
i use print statements to verify getting the information and that was successful
"""

"""
11/27 - Objectives
Retrive Match History using player's PUUID to retrieve
20~ most recent ranked match IDs.

PUUID
Send Match v-5 request (API)
List of match IDs
"""
match_url = f"https://americas.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids"

match_params = {
    "type": "ranked",
    "start": 0,
    "count": 20
}

match_response = requests.get(match_url, headers=headers, params=match_params)

#print(match_response.status_code)

match_data = match_response.json()
print(match_data)

"""
Goal for today completed, researched how to pass parameters in urls, which was much easier than I thought and I was able to successfully retrieve 20 games from my account and see their match IDS
"""