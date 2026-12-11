import os
import sys
from dotenv import load_dotenv
from riot_api import get_account, get_match_ids, get_match_details
from match_analysis import get_player_stats, calculate_win_rate, calculate_average_stats, calculate_kda_ratio, analyze_champion_performance
from display import display_stats, display_overall_stats, display_champion_performance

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

#defensive coding for if no ranked matches
if len(match_ids) == 0:
    print(f"Oops... There are no Ranked Matched Found! Try again.")
    sys.exit()

#Select individual game from list
match_id = int(input(f"Pick a match (1-{len(match_ids)}): "))
selected_game = match_ids[match_id - 1]

#created a funtion to get match details
match_details = get_match_details(selected_game, headers)

#created a function to get certain match statistics
player_stats = get_player_stats(match_details, puuid)

#created a function to display statistics
display_stats(player_stats)

#I want to retrieve match ID's and add them to a list via append

def get_all_player_stats(match_ids, headers, puuid):

    match_list = []

    for match_id in match_ids:

        match_details = get_match_details(match_id, headers)
        player_stats = get_player_stats(match_details, puuid)
        match_list.append(player_stats)

    return match_list

recent_ranked_stats = get_all_player_stats(match_ids, headers, puuid)

#created a function to calcute and display winrate
win_rate = calculate_win_rate(recent_ranked_stats)

#created a function to calculate kill participation (kills and assits) and deaths on average across x amount of games
kda_average = calculate_average_stats(recent_ranked_stats)

#created a function to calculate kda ratio
kda_ratio = calculate_kda_ratio(kda_average)

#created a function to display overall stats
display_overall_stats(match_ids, kda_average, kda_ratio, win_rate)

#created a function to analyze individual champion stats
champion_stats = analyze_champion_performance(recent_ranked_stats)

#created a function to display individual champ stats
display_champion_performance(champion_stats)