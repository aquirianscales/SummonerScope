from riot_api import get_match_details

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

#Function to calculate win percentage
def calculate_win_rate(recent_ranked_stats):
    """
    Calculate the player's win percentage across ranked matches.

    Arguments:
        recent_ranked_stats: total kills deaths assists and wins/losses across matches

    Returns:
        win percentage
    """

    wins = 0
    for match in recent_ranked_stats:
        if match["win"]:
            wins += 1

    win_percentage = (wins / len(recent_ranked_stats)) * 100
    #print(f"You have a {win_percentage}% over your last {len(recent_ranked_stats)} games.")
    return win_percentage

#Function to calculate average K/D/A
def calculate_average_stats(recent_ranked_stats):
    """
    Use incrementals to find average kills deaths and assists

    Arguments:
        recent_ranked_stats: total kills deaths assists and wins/losses across matches

    Returns:
        average kills, deaths and assists
    """

    kills = 0
    deaths = 0
    assists = 0

    for match in recent_ranked_stats:
        kills += match["kills"]
        deaths += match["deaths"]
        assists += match["assists"]

    avg_kills = kills / len(recent_ranked_stats)
    avg_deaths = deaths / len(recent_ranked_stats)
    avg_assists = assists / len(recent_ranked_stats)

    average_stats = {
        "kills": avg_kills,
        "deaths": avg_deaths,
        "assists": avg_assists
    }

    #print(avg_kills, avg_deaths, avg_assists)
    return  average_stats

#Function to calculate kda ratio
def calculate_kda_ratio(kda_average):
    """
    Use a formula to find kda ratio

    Arguments:
        kda_average: returned value from average stats

    Returns:
        kda from calculations
    """

    if kda_average["deaths"] == 0:
        kda = kda_average["kills"] + kda_average["assists"]
        return kda

    else:
        kda = (kda_average["kills"] + kda_average["assists"]) / kda_average["deaths"]
        return kda

#Function for champion specific analysis
def group_matches_by_champion(recent_ranked_stats):
    """
    Iterate through parameter to create a dictionary for each champion that is played

    Arguments:
        recent_ranked_stats: player match statistics

    Returns: 
        dictionary containing a list of matches for each champion
    """
    champion_matches = {}

    for match in recent_ranked_stats:
        champion = match["champion"]

        if champion not in champion_matches:
            champion_matches[champion] = []

        champion_matches[champion].append(match)
    
    return champion_matches

#Function for individual champ performance
def analyze_champion_performance(recent_ranked_stats):
    """
    Give all stats we've created functions for

    Arguments:
        recent_ranked_stats: player match statistics

    Returns:
        dictionary with each champ and their associated stats (wr, games played, kda)
    """
    grouped_matches = group_matches_by_champion(recent_ranked_stats)

    champion_performance = {}

    for champion, matches in grouped_matches.items():
        win_rate = calculate_win_rate(matches)
        average_stats = calculate_average_stats(matches)
        champ_kda = calculate_kda_ratio(average_stats)

        champion_performance[champion] = {
            "games_played": len(matches),
            "win_rate": win_rate,
            "average_stats": average_stats,
            "kda": champ_kda
         }
    return champion_performance

#Function to get all player stats
def get_all_player_stats(match_ids, headers, puuid):

    match_list = []

    for match_id in match_ids:

        match_details = get_match_details(match_id, headers)
        player_stats = get_player_stats(match_details, puuid)
        match_list.append(player_stats)

    return match_list