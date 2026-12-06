import streamlit as st

st.title("SummonerScope")
st.header("Overall Ranked Performance")

match_ids = list(range(1, 21))

kda_average = {
    "kills": 8.25,
    "deaths": 4.50,
    "assists": 6.75
}

kda_ratio = 3.333333
win_rate = 65.0

column_formats = {
    "KDA Ratio": st.column_config.NumberColumn("KDA Ratio", format="%.2f")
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
