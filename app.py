import streamlit as st
import os
from dotenv import load_dotenv
from riot_api import get_account, get_match_ids
from match_analysis import get_all_player_stats, calculate_win_rate, calculate_average_stats, calculate_kda_ratio, analyze_champion_performance

load_dotenv()

#define/load the api key into the file
api_key=os.getenv("RIOT_API_KEY")

headers = {
    "X-RIOT-Token": api_key
}

@st.cache_data(ttl=300)
def retrieve_player_data(game_name, tag_line, headers):
    account_data = get_account(game_name, tag_line, headers)
    puuid = account_data["puuid"]

    match_ids = get_match_ids(puuid, headers)

    recent_ranked_stats = get_all_player_stats(match_ids, headers, puuid)

    return match_ids, recent_ranked_stats

st.title("SummonerScope")
st.header("Overall Ranked Performance")

#want to create a way for a single line entry for ID
riot_id = st.text_input("Enter your Riot ID", placeholder="GameName#TagLine")

#verify if it is valid input
if riot_id.count("#") == 1:
    game_name, tag_line = riot_id.split("#")

    match_ids, recent_ranked_stats = retrieve_player_data(game_name, tag_line, headers)

    if len(match_ids) == 0:
        st.error("Oops... There are no Ranked Matched Found! Try again.")
        st.stop()

    win_rate = calculate_win_rate(recent_ranked_stats)
    kda_average = calculate_average_stats(recent_ranked_stats)
    kda_ratio = calculate_kda_ratio(kda_average)

    champion_stats = analyze_champion_performance(recent_ranked_stats)

    column_formats = {
        "KDA Ratio": st.column_config.NumberColumn("KDA Ratio", format="%.2f"),
        "Win Rate": st.column_config.NumberColumn("Win Rate", format="%.2f%%"),
        "Average Kills": st.column_config.NumberColumn("Average Kills", format="%.2f"),
        "Average Deaths": st.column_config.NumberColumn("Average Deaths", format="%.2f"),
        "Average Assists": st.column_config.NumberColumn("Average Assists", format="%.2f")
    }

    stats = {
            "Games Played": len(match_ids),
            "Win Rate": win_rate,
            "KDA Ratio": kda_ratio,
            "Average Kills": kda_average["kills"],
            "Average Deaths": kda_average["deaths"],
            "Average Assists": kda_average["assists"]
    }

    st.dataframe([stats], column_config=column_formats)

    champion_rows = []

    for champion, performance in champion_stats.items():
        row = {
            "Champion": champion,
            "Games Played": performance["games_played"],
            "Win Rate": performance["win_rate"],
            "KDA Ratio": performance["kda"],
            "Average Kills": performance["average_stats"]["kills"],
            "Average Deaths": performance["average_stats"]["deaths"],
            "Average Assists": performance["average_stats"]["assists"]
        }

        champion_rows.append(row)

    st.header("Champion Performance")
    st.dataframe(champion_rows, column_config=column_formats)

    st.header("Individual Match Performance")
    selected_match = st.selectbox("Select a match", range(1, len(recent_ranked_stats) + 1))
    selected_match = recent_ranked_stats[selected_match - 1]

    st.subheader(selected_match["champion"])

    if selected_match["win"] == True:
        st.success("Victory")
    else:
        st.error("Defeat")

    col1, col2, col3 = st.columns(3)

    col1.metric(label="Kills", value=selected_match["kills"])
    col2.metric(label="Deaths", value=selected_match["deaths"])
    col3.metric(label="Assists", value=selected_match["assists"])