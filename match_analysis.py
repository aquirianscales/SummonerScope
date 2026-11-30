#Function for player stat extraction
def get_player_stats(match_details, puuid):
    """
    Retrieve a players match statistis

    Arguments:
        match_details: unique match statistics
        puuid: a players unique identifier

    Returns:
        specified statistics
    """
    participants = match_details["info"]["participants"]

    for participant in participants:
        if puuid == participant["puuid"]:
            player_stats = {
                "champion": participant["championName"],
                "kills": participant["kills"],
                "deaths": participant["deaths"],
                "assists": participant["assists"],
                "win": participant["win"]
            }
            return player_stats