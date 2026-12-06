#Function to display player stats
def display_stats(player_stats):
    """
    Display a players stats from specified game
    
    Arguments:
        player_stats: specified statistics from game

    Return:
        None
    """

    print(f"""
Champion: {player_stats['champion']}
Kills: {player_stats['kills']}
Deaths: {player_stats['deaths']}
Assists: {player_stats['assists']}
    """)

    is_victory = player_stats["win"]

    if is_victory:
        print("Victory!")
    else:
        print("Defeat.")

#Function to display overall stats
def display_overall_stats(match_ids, kda_average, kda_ratio, win_rate):

    """
    Display overall match statistics

    Arguments:
        match_ids: list of matches
        kda_average: calculated average stats
        kda_ratio: ratio of kills and assists to deaths
        win_rate: percentage of wins to total games played

    Returns:
        Prints display of specified parameters
    """
    print("===========================================")
    print(" OVERALL RANKED PERFORMANCE")
    print("===========================================")
    print(
        f"Games Played: {len(match_ids)}\n"
        f"Win Rate: {win_rate:.2f}%\n"
        "\n"
        f"Average Kills: {kda_average["kills"]:.2f}\n"
        f"Average Deaths: {kda_average["deaths"]:.2f}\n"
        f"Average Assists: {kda_average["assists"]:.2f}\n"
        "\n"
        f"KDA Ratio: {kda_ratio:.2f}"
    )
    print("===========================================")