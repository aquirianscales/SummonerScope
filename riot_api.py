import requests

#Function for riot account retrieval
def get_account(game_name, tag_line, headers):
    """
    Retrieve a players account information from riot's api

    Arguments:
        game_name: players in-game name
        tag_line: players tag that appears after # in name
        headers: Authentication headers for the api request

    Returns:
        dictionary containing the player's account information
    """

    api_url = f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{game_name}/{tag_line}"

    response = requests.get(api_url, headers = headers)
    account_data = response.json()
    return account_data

#Function for retrieving players last 20 games
def get_match_ids(puuid, headers):
    """
    Retrieve a players ranked games from riot's api

    Arguments:
        puuid: a players unqiue identifier
        headers: Authentication headers for the api request

    Returns:
        a list of match_ids(strings)
    """
    match_url = f"https://americas.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids"

    match_params = {
        "type": "ranked",
        "start": 0,
        "count": 20
    }

    match_response = requests.get(match_url, headers=headers, params=match_params)
    match_ids = match_response.json()
    return match_ids

#Function for retrieving individual match details
def get_match_details(selected_game, headers):
    """
    Retrieve a specific match and details

    Arguements:
        selected_game: specific game ID
        headers: Authetications headers for the api request

    Returns:
        dictionary of in game statistics
    """
    match_details_url = f"https://americas.api.riotgames.com/lol/match/v5/matches/{selected_game}"
    
    match_details_response = requests.get(match_details_url, headers=headers)
    match_details = match_details_response.json()
    return match_details