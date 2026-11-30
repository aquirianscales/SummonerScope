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