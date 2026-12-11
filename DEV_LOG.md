
# SummonerScope — Development Log

## 11/20/2026

I started working on SummonerScope. So far, I've learned about `.env` files and how to load them.

In `main.py`, I am loading the `.env` file and using input to define the variables used in the API URL.

I used print statements to verify that I was successfully retrieving the information.

---

## 11/27/2026

### Objectives

Retrieve match history using the player's PUUID to obtain their 20 most recent ranked match IDs.

### Workflow

- Retrieve PUUID.
- Send Match-V5 API request.
- Retrieve list of match IDs.

### Reflection

Goal for today completed. I researched how to pass parameters into API requests, which was much easier than I thought.

I was able to successfully retrieve 20 games from my account and see their match IDs.

### TODO

- [x] Rename `match_data` to `match_ids` for clarity.

---

## 11/29/2026

### Objectives

Research and implement how to retrieve individual match data, build the API request, and return the data.

### Workflow

- Retrieve games.
- Pick a game.
- Return match details (KDA, champion, team).

### Player Statistics

The next step is to locate the PUUID of the entered account, verify it, and extract the player's statistics.

- Locate participants.
- Find the requested player through PUUID verification.
- Extract statistics.

### TODO

- [ ] Create functions and move them into a separate file.

- Created display stats function to print them into terminal.

### Goals 11/30

- Retrieve stats from all 20 matches at once

- Store each match's statistics in a collection

- Calculate total wins and losses

- Calculate overall winrate

- Calculate kill participation and deaths

### Retrieve 20 matches

- Empty List

- For each match id in match_ids:
    retrieve match details
    extract player statistics
    append player statistics to the list

print list

- Created twenty_matches variable and called get_all_player_stats

- printed list to verify different stats and printed len() to verify length

### Next Function - Calculate Win Rate

- Reveive recent_ranked_stats

- Determine total games

- Initialize victory counter

- For each match:
    If the match was won:
        Increment victory counter

Calculate win percentage
Return win percentage

### Next Function - Calculate KP or Kill participation and deaths #How to create a function including all three?

- Receive ranked statistics

    - Determine total number of games

    - Total Kills = 0
    - Total Deaths = 0
    - Total Assits = 0

    For each match in recent ranked statistics:
        add the match's kills to total kills
        add the match's deaths to total deaths
        add the match's assists to total deaths

    Calculate average kills
    Calculate average deaths
    Calculate average assists

    Return averages

### Next Function - Calculate KDA ratio

- Recieve stats from kda_average

- Add kills and assists divide by deaths

- return kda

## 12/02/2026

- Did some defensive coding for accounts that have no ranked matches
    though I do plan to enable this to be for all accounts at some point in the future (ranked or not)

## 12/03/2026 — Session 5 Completion

- Cleaned up existing functions by improving docstrings and
  removing unnecessary comments and debugging statements.

- Created display_overall_stats() to display overall ranked
  performance across retrieved matches.

- Tested the display function independently using temporary data.

- Learned how to use implicit string concatenation to improve
  code readability when working with long f-strings.

- Successfully integrated the overall display function into main.py
  and tested it with live Riot API data.

- Developed a better understanding of separation of concerns
  and how existing functions will be reused when integrating
  Streamlit.

### Next Steps — Session 6

- Group match statistics by champion using nested dictionaries.

- Reuse existing calculation functions for champion-specific statistics.

- Display games played, win rate, average K/D/A, and KDA per champion.

## 12/08/2026 - Next Session 6

- I had the idea last night to make the input field a single search bar so that will be implemented today

- Things I want to get done before work
  Champ Specific Analysis
  Single-field api search & input validation

- I am very close to having a decent looking project

### - Group by matches function

- Created the function that appends new champs to a list if they don't yet exist

- Learned about "pprint"

- Created a function to make a dictionary of champs and then give assign each champ its dictionary of stats for analysis

## Session 6 Continued — December 10, 2026

#### Objectives
- Create a champion-specific performance display function.
- Integrate champion performance display into main.py.
- Format champion statistics for readable terminal output.
- Test champion-specific display using live Riot API data.
- Finalize champion-specific analysis functionality.
- Commit and push completed changes.

### Session 7 — Streamlit Integration

#### Objectives
- Implement a single Riot ID input (GameName#TagLine).
- Connect Streamlit to existing Riot API and analysis functions.
- Replace placeholder statistics with live player data.
- Display individual match statistics.
- Display overall ranked performance.
- Display champion-specific performance.
- Test dashboard functionality using multiple Riot accounts.
- Commit and push completed changes.

### Session 8 — Presentation Readiness (Stretch Goal)

#### Objectives
- Improve input validation and error handling.
- Refine Streamlit dashboard layout and readability.
- Update README.md with current functionality.
- Perform end-to-end application testing.
- Prepare backup screenshots for project demonstration.

### Session 6 Continued — December 10, 2026

#### Accomplishments
- Created display_champion_performance() in display.py.
- Iterated through champion statistics using .items().
- Accessed values within nested dictionaries.
- Used multiline f-strings to format champion statistics.
- Formatted win rates, average stats, and KDA ratios to two decimal places.
- Integrated champion-specific display into main.py.
- Successfully tested formatted output using live Riot API data.
- Verified that champion-specific statistics were consistent with overall ranked performance.

#### Concepts Practiced
- Nested dictionary access
- Dictionary iteration
- Multiline f-strings
- Decimal formatting
- Function parameters and arguments
- Separation of responsibilities between modules

#### Session Outcome
Completed champion-specific performance analytics and 
terminal display functionality. SummonerScope can now 
display individual match statistics, overall ranked 
performance, and champion-specific performance.

#### Next Steps
- Begin Session 7: Streamlit integration.
- Connect existing backend functionality to the dashboard.
- Replace placeholder statistics with live Riot API data.
- Implement a single Riot ID input.

### Session 7 — December 10, 2026

#### Accomplishments
- Implemented single Riot ID input using st.text_input().
- Parsed Riot IDs using string splitting and unpacking.
- Connected the Streamlit interface to the Riot API.
- Refactored get_all_player_stats() into match_analysis.py
  for reuse across both application interfaces.
- Replaced all placeholder statistics with live data.
- Implemented overall ranked performance table.
- Implemented champion-specific performance table.
- Standardized decimal and percentage formatting.
- Implemented individual match selection using st.selectbox().
- Displayed individual K/D/A statistics using st.metric().
- Organized metrics horizontally using st.columns().
- Implemented victory and defeat indicators.
- Implemented API caching with a five-minute TTL.
- Successfully verified cache hits and cache misses.
- Tested the dashboard using multiple Riot accounts.
- Removed temporary debugging statements.

#### Concepts Learned and Practiced
- String splitting and unpacking
- String count method
- Function decorators
- Caching and cache expiration
- Cache hits and cache misses
- Shared backend architecture
- Refactoring and DRY principles
- Flattening nested dictionaries into table rows
- Streamlit widgets and layout management
- Streamlit script rerun behavior

#### Session Outcome
Successfully transitioned SummonerScope from a terminal-based
analytics application into a functional graphical application
powered by live Riot API data.

Both interfaces now reuse the same backend functions.
Implemented caching to improve responsiveness and reduce
unnecessary API requests.

#### Next Steps
- Session 8: Presentation Readiness
- Improve input validation and API error handling.
- Refine dashboard appearance and usability.
- Update README.md.
- Perform final application testing.
- Prepare for project demonstration.