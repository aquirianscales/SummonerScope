import os
from dotenv import load_dotenv
from riot_api import get_account
from riot_api import get_match_ids
from riot_api import get_match_details
from match_analysis import get_player_stats
from display import display_stats

load_dotenv()

#define/load the api key into the file

api_key=os.getenv("RIOT_API_KEY")

#ask for player name and tag
game_name = input("What is your Game tag? ")
tag_line = input("What is your tagline? ")

headers = {
    "X-RIOT-Token": api_key
}

#created a function to retrieve account info
account_data = get_account(game_name, tag_line, headers)
puuid = account_data["puuid"]

#created a fuction to get match ids
match_ids = get_match_ids(puuid, headers)

#Select individual game from list
match_id = int(input(f"Pick a match (1-{len(match_ids)}): "))
selected_game = match_ids[match_id - 1]

#created a funtion to get match details
match_details = get_match_details(selected_game, headers)

#created a function to get certain match statistics
player_stats = get_player_stats(match_details, puuid)

#createad a function to display statistics
stats = display_stats(player_stats)