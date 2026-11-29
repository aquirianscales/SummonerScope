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